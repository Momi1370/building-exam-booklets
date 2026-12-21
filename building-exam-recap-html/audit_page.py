#!/usr/bin/env python3
"""Structural audit for exam study pages (reference, recap, or answer-layer).

Stdlib only. Re-run it after EVERY edit to a page, on every topic file and on the
merged file. A careful read misses these bugs; a script does not.

    python3 audit_page.py page.html [more.html ...]
    python3 audit_page.py page.html --source booklet_sections.txt
    python3 audit_page.py page.html --no-dashes --forbid Disco,KNIME

Exit code is 0 when every file passes, 1 otherwise, so it can sit in a build script.

Checks (FAIL = fails the run, WARN = reported but does not fail):
  1  tag balance    FAIL  real open/close stack, reports the first mismatch with its line
  2  details depth  FAIL  never negative, returns to 0, never deeper than --max-depth
                          (default: 1 for a plain page, 2 once a "long version" wrapper exists)
  3  ids + links    FAIL  every href="#x" resolves; no id is defined twice
  4  numbering      FAIL  top-level badges 0..N and "3.1, 3.2 ..." headings in sequence, no gaps
  5  source diff    FAIL  with --source: every section number in the booklet text appears in the page
                          (labels keep their prefix, DMi3.6 != DW3.6; --ignore-prefix collapses them)
  6  bands          FAIL  answer-layer pages: bands == long versions, no band doubled
  6b band width     info  longest line in a band; WARN only if you pass --max-line N
  7  column width   WARN  widest max-width in the CSS is below 1100px (thin strip on a laptop)
  8  dashes         FAIL  only with --no-dashes: em or en dashes in visible prose
  9  forbidden      WARN  only with --forbid: whole-word match, so "Disco" does not hit "discovery"
Heading numbering is heuristic: pass --no-seq to skip check 4 on pages that number
headings for another reason.
"""
import argparse
import html as H
import os
import re
import sys
from html.parser import HTMLParser

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link",
        "meta", "param", "source", "track", "wbr"}
# tags the HTML spec lets authors leave unclosed; we do not police them
LAX = {"p", "li", "dt", "dd", "tr", "td", "th", "thead", "tbody", "tfoot",
       "option", "html", "head", "body"}
# but a stray </p> or </li> with nothing open is still a bug we want to hear about
CHECK_STRAY = {"p", "li"}


class Scan(HTMLParser):
    """One pass: tag stack, details depth, ids, hrefs, headings, band text."""

    def __init__(self, band_class):
        super().__init__(convert_charrefs=True)
        self.stack = []            # (tag, line)
        self.problems = []         # tag-balance problems, first few kept
        self.depth = 0
        self.max_depth = 0
        self.depth_negative = False
        self.ids = []
        self.hrefs = []
        self.headings = []         # (level, text, line, [span texts])
        self.long_count = 0
        self.band_count = 0
        self.band_texts = []       # one string per band, newlines preserved
        self.band_class = band_class
        self.visible = []          # visible text, scripts and styles removed
        self._skip = 0
        self._head = None          # heading being collected
        self._span_open = 0        # spans currently open inside that heading
        self._band_stack = []      # stack depth at which a band opened

    # --- helpers
    def _line(self):
        return self.getpos()[0]

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a and a["id"]:
            self.ids.append(a["id"])
        if tag == "a" and a.get("href", "").startswith("#") and len(a["href"]) > 1:
            self.hrefs.append((a["href"][1:], self._line()))
        for k in ("data-target", "aria-controls"):
            if a.get(k):
                self.hrefs.append((a[k], self._line()))
        if tag in VOID:
            return
        classes = (a.get("class") or "").split()
        if tag in ("script", "style"):
            self._skip += 1
        if tag == "details":
            self.depth += 1
            self.max_depth = max(self.max_depth, self.depth)
            if "long" in classes:
                self.long_count += 1
        if self.band_class in classes:
            self.band_count += 1
            self.band_texts.append("")
            self._band_stack.append(len(self.stack))
        if re.fullmatch(r"h[1-6]", tag):
            self._head = [int(tag[1]), "", self._line(), []]
        if self._head is not None and tag == "span":
            self._head[3].append("")
            self._span_open += 1
        self.stack.append((tag, self._line()))

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        if tag in ("script", "style") and self._skip:
            self._skip -= 1
        if tag == "span" and self._head is not None and self._span_open:
            self._span_open -= 1
        if tag == "details":
            self.depth -= 1
            if self.depth < 0:
                self.depth_negative = True
        # find the matching open tag
        idx = None
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                idx = i
                break
        if idx is None:
            if tag not in LAX or tag in CHECK_STRAY:
                self._note("stray </%s> at line %d with no matching open tag" % (tag, self._line()))
            return
        # everything above idx was left open
        for t, ln in self.stack[idx + 1:]:
            if t not in LAX:
                self._note("<%s> opened at line %d is not closed before </%s> at line %d"
                           % (t, ln, tag, self._line()))
        del self.stack[idx:]
        while self._band_stack and self._band_stack[-1] >= len(self.stack):
            self._band_stack.pop()
        if self._head is not None and re.fullmatch(r"h[1-6]", tag):
            self.headings.append(tuple(self._head))
            self._head = None
            self._span_open = 0

    def handle_data(self, data):
        if self._skip:
            return
        self.visible.append(data)
        if self._head is not None:
            self._head[1] += data
            if self._span_open:
                self._head[3][-1] += data
        if self._band_stack:
            self.band_texts[-1] += data

    def _note(self, msg):
        if len(self.problems) < 8:
            self.problems.append(msg)

    def finish(self):
        for t, ln in self.stack:
            if t not in LAX:
                self._note("<%s> opened at line %d is never closed" % (t, ln))


def numbering(headings):
    """Return (top_badges, subsections). Both heuristic, both only read headings."""
    badges, subs = [], []
    for level, text, line, spans in headings:
        t = " ".join(text.split())
        for s in spans:
            s = s.strip()
            if re.fullmatch(r"\d+", s) and level == 2:
                badges.append((int(s), line))
        m = re.match(r"^\(?(\d+)\.(\d+)\)?\b", t)
        if not m:
            for s in spans:
                m2 = re.fullmatch(r"\s*(\d+)\.(\d+)\s*", s)
                if m2:
                    m = m2
                    break
        if m:
            subs.append((int(m.group(1)), int(m.group(2)), line))
    return badges, subs


def sequence_problems(badges, subs):
    out = []
    nums = [b[0] for b in badges]
    if nums:
        start = nums[0]
        for a, b in zip(nums, nums[1:]):
            if b != a + 1:
                out.append("section badge %d is followed by %d" % (a, b))
        if start not in (0, 1):
            out.append("section badges start at %d (expected 0 or 1)" % start)
    seen = set()
    prev = None
    for major, minor, line in subs:
        if (major, minor) in seen:
            out.append("heading %d.%d appears twice (line %d)" % (major, minor, line))
        seen.add((major, minor))
        if prev is not None:
            pm, pn = prev
            if major == pm and minor != pn + 1:
                out.append("%d.%d is followed by %d.%d (line %d)" % (pm, pn, major, minor, line))
            elif major != pm and minor != 1:
                out.append("%d.%d starts a new group at %d.%d, not .1 (line %d)"
                           % (pm, pn, major, minor, line))
        prev = (major, minor)
    return out[:8]


def visible_text(raw):
    t = re.sub(r"<script.*?</script>|<style.*?</style>", " ", raw, flags=re.S | re.I)
    t = re.sub(r"data:image/[^\"')]+", " ", t)
    return H.unescape(re.sub(r"<[^>]+>", " ", t))


def source_sections(path):
    """Section numbers a source (booklet mirror, outline, study guide) says exist."""
    found = set()
    for line in open(path, encoding="utf-8", errors="replace"):
        # "3.6 Title", "## 3.6 Title", "(3.6) Title", "@H3 DMi3.6  Title": a number at the
        # start of a heading-ish line, optionally after a marker and a short letter prefix
        m = re.match(r"^\s*(?:#{1,6}|@H\d)?\s*\(?([A-Za-z]{0,5}\d+\.\d+)\)?(?=[\s.:)\-]|$)", line)
        if m:
            found.add(m.group(1))
    return found


def audit(path, a):
    raw = open(path, encoding="utf-8").read()
    name = os.path.basename(path)
    words = len(visible_text(raw).split())
    print("=" * 70)
    print("%s   %d KB, %d words" % (name, len(raw) // 1024, words))
    fails = 0

    def line(label, status, msg):
        print("  %-15s %-5s %s" % (label, status, msg))

    sc = Scan(a.band_class)
    sc.feed(raw)
    sc.close()
    sc.finish()

    # 1 tag balance
    if sc.problems:
        fails += 1
        line("tag balance", "FAIL", sc.problems[0])
        for p in sc.problems[1:]:
            print("%s%s" % (" " * 27, p))
    else:
        line("tag balance", "ok", "every open tag closes in order")

    # 2 details depth
    limit = a.max_depth if a.max_depth else (2 if sc.long_count else 1)
    bad = sc.depth_negative or sc.depth != 0 or sc.max_depth > limit
    fails += bad
    line("details depth", "FAIL" if bad else "ok",
         "max %d (limit %d), ends at %d" % (sc.max_depth, limit, sc.depth))

    # 3 ids and links
    idset = set(sc.ids)
    dup = sorted({i for i in sc.ids if sc.ids.count(i) > 1})
    broken = sorted({(h, ln) for h, ln in sc.hrefs if h not in idset})
    fails += bool(dup) + bool(broken)
    line("links", "FAIL" if broken else "ok",
         "%d checked, broken: %s" % (len(sc.hrefs),
                                     "none" if not broken else ", ".join("#%s (line %d)" % b for b in broken[:6])))
    line("ids", "FAIL" if dup else "ok",
         "%d ids, duplicated: %s" % (len(idset), "none" if not dup else ", ".join(dup[:6])))

    # 4 numbering
    badges, subs = numbering(sc.headings)
    if a.no_seq:
        line("numbering", "skip", "--no-seq")
    else:
        probs = sequence_problems(badges, subs)
        fails += bool(probs)
        span = ""
        if subs:
            span = "  %d.%d .. %d.%d" % (subs[0][0], subs[0][1], subs[-1][0], subs[-1][1])
        line("numbering", "FAIL" if probs else "ok",
             "%d top-level, %d numbered headings%s" % (len(badges), len(subs), span))
        for p in probs:
            print("%s%s" % (" " * 27, p))

    # 5 source diff
    if a.source:
        src = source_sections(a.source)
        if a.ignore_prefix:   # "DMi3.6" and "DW3.6" both become "3.6"
            src = {re.sub(r"^[A-Za-z]+", "", k) for k in src}
        text = visible_text(raw)
        def key(k):
            return [int(x) if x.isdigit() else x for x in re.split(r"(\d+)", k) if x]
        missing = sorted((k for k in src
                          if not re.search(r"(?<![\w.])%s(?!\d)" % re.escape(k), text)), key=key)
        extra = sorted({"%d.%d" % (m, n) for m, n, _ in subs} - src, key=key)
        fails += bool(missing)
        line("source diff", "FAIL" if missing else "ok",
             "%d in source, %d missing from page%s" % (
                 len(src), len(missing), (": " + ", ".join(missing[:15])) if missing else ""))
        if extra:
            print("%sheadings not in source (check, not a failure): %s" % (" " * 27, ", ".join(extra[:10])))

    # 6 bands (answer-layer pages only)
    if sc.band_count or sc.long_count:
        eq = sc.band_count == sc.long_count
        fails += not eq
        line("bands", "ok" if eq else "FAIL",
             "%d bands / %d long versions" % (sc.band_count, sc.long_count))
        doubled = 0
        # a doubled band is two band openers with no long-version opener between them
        chunks = re.split(r'<details[^>]*class="[^"]*\blong\b', raw)
        for ch in chunks:
            if len(re.findall(r'class="[^"]*\b%s\b' % re.escape(a.band_class), ch)) > 1:
                doubled += 1
        fails += bool(doubled)
        line("band dupes", "FAIL" if doubled else "ok",
             "none" if not doubled else "%d question(s) carry more than one band (script ran twice?)" % doubled)
        longest = 0
        for bt in sc.band_texts:
            for ln in bt.split("\n"):
                longest = max(longest, len(ln.rstrip()))
        over = bool(a.max_line and longest > a.max_line)
        line("band width", "WARN" if over else "info",
             "longest source line %d chars%s" % (longest, "" if not a.max_line else " (limit %d)" % a.max_line)
             + ("" if over or a.max_line else "; with white-space:pre-wrap long lines just wrap"))

    # 7 column width
    widths = [int(w) for w in re.findall(r"max-width\s*:\s*(\d+)px", raw)]
    if widths:
        w = max(widths)
        line("column width", "WARN" if w < 1100 else "ok",
             "widest max-width %dpx%s" % (w, "  (try ~1240px; it is a ceiling, phones are unaffected)" if w < 1100 else ""))
    else:
        line("column width", "ok", "no px max-width found")

    # 8 dashes
    if a.no_dashes:
        p = visible_text(raw)
        em, en = p.count("\u2014"), p.count("\u2013")
        fails += bool(em or en)
        line("dashes", "FAIL" if em or en else "ok", "%d em / %d en" % (em, en))

    # 9 forbidden words
    if a.forbid:
        p = visible_text(raw)
        hits = []
        for w in a.forbid.split(","):
            w = w.strip()
            n = len(re.findall(r"\b%s\b" % re.escape(w), p, re.I)) if w else 0
            if n:
                hits.append("%s x%d" % (w, n))
        line("forbidden", "WARN" if hits else "ok", ", ".join(hits) if hits else "none")

    # extras
    imgs = len(re.findall(r"data:image/", raw)) + len(re.findall(r"<img\b", raw, re.I))
    line("info", "", "%d images, %d inline svg, %d details blocks"
         % (imgs, len(re.findall(r"<svg\b", raw)), len(re.findall(r"<details\b", raw))))
    print("  VERDICT: %s" % ("PASS" if not fails else "NEEDS WORK (%d failing check%s)" % (fails, "" if fails == 1 else "s")))
    return not fails


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="+")
    ap.add_argument("--source", help="text file listing the source's section numbers (booklet mirror, outline)")
    ap.add_argument("--ignore-prefix", action="store_true",
                    help="with --source: treat DMi1.3 as 1.3 (the page drops the lecture prefix)")
    ap.add_argument("--max-depth", type=int, default=0, help="override the <details> nesting limit")
    ap.add_argument("--band-class", default="fastbox", help="class name of a compact answer band")
    ap.add_argument("--max-line", type=int, default=0, help="warn when a band line is longer (e.g. 68 for a monospace band)")
    ap.add_argument("--no-seq", action="store_true", help="skip the heading numbering check")
    ap.add_argument("--no-dashes", action="store_true", help="fail on em or en dashes in prose")
    ap.add_argument("--forbid", help="comma list of words that should not appear (whole-word match)")
    a = ap.parse_args()
    ok = True
    for f in a.files:
        ok &= audit(f, a)
    print("=" * 70)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
