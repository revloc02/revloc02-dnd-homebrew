#!/usr/bin/env python3
"""Checks that keep private or broken material out of this public repo.

  python harness/check.py install      turn the git hooks on (once per clone)
  python harness/check.py links        check links in the working files
  python harness/check.py links --web  also try every web link
  python harness/check.py all          check every file, every commit, every link
  python harness/check.py text FILE    check text meant for GitHub ("-" = stdin)

The hooks call the pre-commit, commit-msg and pre-push commands.

Private settings live in .git/private/, which git can never commit or push:
  words.txt   one private name or phrase per line; "#" starts a comment.
              Capitals are ignored unless the line starts with "=", so
              "=Will" catches the name but not the verb.
  texts/      optional .txt or .md files (books, private notes). New text that
              repeats 12 words in a row from one of them is blocked.

Needs Python 3.8 or later and git. No packages.
"""
import re
import subprocess
import sys
from pathlib import Path

RUN = 12  # this many words in a row counts as copied
EMAIL = re.compile(r"[\w.%+-]+@[\w-]+(?:\.[\w-]+)*\.[A-Za-z]{2,}")
EMAIL_OK = re.compile(
    r"@users\.noreply\.github\.com$|^noreply@(?:anthropic|github)\.com$|@example\.(?:com|org)$",
    re.I)
WORD = re.compile(r"[^\W_]+(?:'[^\W_]+)*")


class Setup(Exception):
    """The harness can't run its checks, so nothing should pass."""


def git(*args):
    done = subprocess.run(["git", "-c", "core.quotepath=off", *args],
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if done.returncode:
        raise Setup("git %s failed: %s" % (args[0], done.stderr.decode("utf-8", "replace").strip()))
    return done.stdout.decode("utf-8", "replace")


def split0(text):
    return [part for part in text.split("\0") if part]


# --- private material ------------------------------------------------------

class Private:
    def __init__(self):
        self.folder = Path(git("rev-parse", "--git-common-dir").strip()).resolve() / "private"
        path = self.folder / "words.txt"
        if not path.is_file():
            raise Setup("No private word list. Run: python harness/check.py install")
        self.words = []
        for number, line in enumerate(path.read_text("utf-8-sig").splitlines(), 1):
            entry = line.split("#")[0].strip()
            exact = entry.startswith("=")
            entry = entry.lstrip("=").strip()
            if entry:
                body = r"[\s_-]+".join(re.escape(part) for part in entry.split())
                self.words.append((number, re.compile(
                    r"(?<![^\W_])%s(?![^\W_])" % body, 0 if exact else re.I)))
        if not self.words:
            raise Setup("The private word list is empty. Forest needs to add names to %s" % path)
        self.texts = [p for p in sorted((self.folder / "texts").rglob("*"))
                      if p.is_file() and p.suffix.lower() in (".txt", ".md")]

    def check(self, items):
        """items: (place, line number, text). Returns problems.

        Messages never repeat the private word, because they may be pasted
        somewhere public.
        """
        items = list(items)
        problems = []
        for place, number, text in items:
            where = "%s:%s" % (place, number) if number else place
            for hit in EMAIL.findall(text):
                if not EMAIL_OK.search(hit):
                    problems.append("%s: email address" % where)
            for entry, pattern in self.words:
                if pattern.search(text):
                    problems.append("%s: private word (line %d of words.txt)" % (where, entry))
        return problems + self.copied(items)

    def copied(self, items):
        runs, tokens, last = {}, [], None
        for place, number, text in items:
            if last != (place, number - 1):
                tokens = []
            last = (place, number)
            for word in plain_words(text):
                tokens = (tokens + [(word, place, number)])[-RUN:]
                if len(tokens) == RUN:
                    runs.setdefault(tuple(t[0] for t in tokens), tokens[0][1:])
        hits = set()
        if runs:
            for path in self.texts:
                window = plain_words(path.read_text("utf-8-sig", "replace"))
                for i in range(len(window) - RUN + 1):
                    hit = runs.get(tuple(window[i:i + RUN]))
                    if hit:
                        hits.add(hit)
        return ["%s:%s: repeats %d or more words in a row from a private reference text"
                % (place, number, RUN) for place, number in sorted(hits)]


def plain_words(text):
    return WORD.findall(text.replace("\u2019", "'").lower())


def added_lines(diff_args, prefix=""):
    """Every added line, plus the path of every file touched."""
    base = [*diff_args, "--no-renames", "--no-color", "--no-ext-diff"]
    for path in dict.fromkeys(split0(git(*base, "--name-only", "-z", "--diff-filter=d"))):
        yield prefix + "file name " + path, 0, path
        number, inside = 0, False
        for line in git(*base, "-p", "-U0", "--", ":(top,literal)" + path).split("\n"):
            hunk = re.match(r"@@ -\S+ \+(\d+)", line)
            if hunk:
                number, inside = int(hunk.group(1)), True
            elif line.startswith("diff --git "):
                inside = False
            elif inside and line.startswith("+"):
                yield prefix + path, number, line[1:]
                number += 1
            elif line.startswith("Binary files "):
                print("note: %s%s is not text, so nothing inside it was checked" % (prefix, path))


def commit_items(commit):
    short = commit[:7] + " "
    for address in git("show", "-s", "--format=%ae%n%ce", commit).split():
        yield short + "author or committer", 0, address
    for number, line in enumerate(git("show", "-s", "--format=%B", commit).splitlines(), 1):
        yield short + "message", number, line
    yield from added_lines(["diff-tree", "--root", "-m", "-r", "--no-commit-id", commit], short)


# --- links -----------------------------------------------------------------

LINK = re.compile(r"""\]\(\s*<?((?:[^\s()<>]|\([^\s()]*\))+)>?"""   # [text](target "title")
                  r"""|^\s{0,3}\[[^\]]+\]:\s*<?([^\s>]+)"""         # [name]: target
                  r"""|\b(?:href|src)\s*=\s*["']([^"']+)["']""")    # HTML
HEADING = re.compile(r"^\s{0,3}(#{1,6})\s+(.*?)\s*#*\s*$")
QUOTED_HEADING = re.compile(r"^\s{0,3}>\s*(#{1,6})\s+(.*?)\s*#*\s*$")


def prose(text, inline_code=False):
    """Lines with their numbers, leaving out code."""
    fence = None
    for number, line in enumerate(text.splitlines(), 1):
        mark = re.match(r"\s*(```+|~~~+)", line)
        if mark and (fence is None or mark.group(1).startswith(fence)):
            fence = mark.group(1) if fence is None else None
        elif fence is None:
            yield number, line if inline_code else re.sub(r"(`+).+?\1", "", line)


def heading_text(raw):
    return re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", raw)


def anchors(path, text):
    found = set(re.findall(r"""\b(?:id|name)\s*=\s*["']([^"']+)["']""", text))
    if path.endswith("-gmb.md"):
        # GMBinder joins the headings above a heading into its anchor:
        # "# Dying" then "## Medicine and Healer" is #dying-medicine-and-healer.
        # When a heading follows a deeper one, GMBinder keeps the first
        # (level - 1) headings above it, whatever their levels. So "# Hit Dice",
        # "> #### Summary", "### Long Rest" is #hit-dice-summary-long-rest.
        # Headings in summary boxes count like any others. This matched every
        # heading of the house rules in GMBinder in December 2026.
        above, last = [], 0
        for _, line in prose(text, inline_code=True):
            match = HEADING.match(line) or QUOTED_HEADING.match(line)
            if match:
                level = len(match.group(1))
                slug = re.sub(r"[\W_]+", "-", re.sub("['\u2019&]", "", heading_text(match.group(2)).lower())).strip("-")
                if level == last:
                    above.pop()
                elif level < last:
                    del above[level - 1:]
                above.append(slug)
                last = level
                found.add("-".join(above))
    else:
        seen = {}
        for _, line in prose(text, inline_code=True):
            match = HEADING.match(line)
            if match:
                slug = re.sub(r"[^\w\- ]", "", heading_text(match.group(2)).lower()).replace(" ", "-")
                count = seen.get(slug, 0)
                seen[slug] = count + 1
                found.add("%s-%d" % (slug, count) if count else slug)
    return found


def read_files(staged):
    names = split0(git("ls-files", "-z", *([] if staged else ["-co", "--exclude-standard"])))
    texts = {}
    for name in names:
        if name.endswith(".md"):
            if staged:
                texts[name] = git("show", ":" + name)
            elif Path(name).is_file():
                texts[name] = Path(name).read_text("utf-8-sig", "replace")
    if not staged:
        names = [n for n in names if Path(n).exists()]
    return names, texts


def check_links(names, texts):
    from posixpath import dirname, join, normpath
    from urllib.parse import unquote
    known = set(names)
    for name in names:
        while dirname(name):
            name = dirname(name)
            known.add(name)
    problems, web = [], {}
    for path, text in texts.items():
        for number, line in prose(text):
            for match in LINK.finditer(line):
                target = next(g for g in match.groups() if g)
                where = "%s:%d" % (path, number)
                if re.match(r"(https?:)?//", target, re.I):
                    web.setdefault(target, where)
                    continue
                if re.match(r"[a-z][a-z0-9+.-]*:", target, re.I):
                    continue
                file, _, anchor = target.partition("#")
                file = unquote(file.split("?")[0])
                goal = path
                if file:
                    goal = normpath(file.lstrip("/") if file.startswith("/") else join(dirname(path), file))
                    if goal != "." and goal not in known:
                        problems.append("%s: no such file: %s" % (where, target))
                        continue
                if anchor and goal in texts and unquote(anchor) not in anchors(goal, texts[goal]):
                    problems.append("%s: no such heading: %s" % (where, target))
    return problems, web


def check_web(web):
    from urllib.error import HTTPError
    from urllib.request import Request, urlopen
    problems = []
    for url, where in web.items():
        try:
            address = "https:" + url if url.startswith("//") else url
            urlopen(Request(address, headers={"User-Agent": "Mozilla/5.0"}), timeout=20).close()
        except HTTPError as error:
            if error.code in (404, 410):
                problems.append("%s: page is gone (%d): %s" % (where, error.code, url))
            else:
                print("note: %s: the site answered %d, check it by hand: %s" % (where, error.code, url))
        except Exception as error:
            print("note: %s: could not reach %s (%s)" % (where, url, error))
    return problems


def summary_notes(texts):
    """The house rules print each summary box twice. Say so when they differ."""
    notes = []
    for path, text in texts.items():
        first, title, box, start = {}, None, [], 0
        for number, line in enumerate(text.splitlines() + [""], 1):
            head = re.match(r">\s*####\s+(.*?):?\s*$", line)
            if title and (head or not line.startswith(">")):
                body = [b for b in box if b]
                if title in first and first[title][1] != body:
                    notes.append("%s: the two \"%s\" boxes differ (lines %d and %d)"
                                 % (path, title, first[title][0], start))
                first.setdefault(title, (start, body))
                title = None
            if head:
                title, box, start = head.group(1), [], number
            elif title:
                box.append(re.sub(r"\s+", " ", line.lstrip("> ")).strip())
    return notes


# --- commands --------------------------------------------------------------

def install():
    folder = Path(git("rev-parse", "--git-common-dir").strip()).resolve() / "private"
    (folder / "texts").mkdir(parents=True, exist_ok=True)
    words = folder / "words.txt"
    if not words.exists():
        words.write_text("# One private name or phrase per line. Start a line with = to match capitals exactly.\n",
                         "utf-8")
    git("config", "core.hooksPath", "harness/hooks")
    print("Hooks are on. Private word list: %s" % words)
    try:
        Private()
    except Setup as error:
        print("Commits are blocked until it has at least one entry. (%s)" % error)
    return []


def links(staged, web=False):
    names, texts = read_files(staged)
    problems, pages = check_links(names, texts)
    for note in summary_notes(texts):
        print("note: " + note)
    return problems + (check_web(pages) if web else [])


def pre_commit():
    private = Private()
    branch = subprocess.run(["git", "symbolic-ref", "--short", "-q", "HEAD"],
                            stdout=subprocess.PIPE).stdout.decode("utf-8", "replace").strip()
    items = [("branch name", 0, branch)]
    for who in ("GIT_AUTHOR_IDENT", "GIT_COMMITTER_IDENT"):
        items.append((who, 0, " ".join(re.findall(r"<(.*?)>", git("var", who)))))
    items += added_lines(["diff", "--cached"])
    if not private.texts:
        print("note: no reference texts in .git/private/texts, so copied text was not checked")
    return private.check(items) + links(staged=True)


def commit_msg(path):
    lines = Path(path).read_text("utf-8", "replace").split("# ------------------------ >8")[0].splitlines()
    return Private().check(("commit message", n, line) for n, line in enumerate(lines, 1)
                           if not line.startswith("#"))


def pre_push(remote):
    private, problems = Private(), []
    for line in sys.stdin.read().splitlines():
        _, local, name, _ = line.split()
        if set(local) == {"0"}:
            continue  # deleting a branch
        problems += private.check([("branch name", 0, name)])
        for commit in git("rev-list", local, "--not", "--remotes=" + remote).split():
            problems += private.check(commit_items(commit))
    return problems


def check_all():
    private = Private()
    problems = []
    for commit in git("rev-list", "--all").split():
        problems += private.check(commit_items(commit))
    names, texts = read_files(staged=False)
    for name in names:
        problems += private.check([("file name " + name, 0, name)])
        text = texts.get(name)
        if text is None:
            text = Path(name).read_bytes().decode("utf-8", "replace")
        problems += private.check((name, n, line) for n, line in enumerate(text.splitlines(), 1))
    return problems + links(staged=False)


def check_text(path):
    text = sys.stdin.read() if path == "-" else Path(path).read_text("utf-8", "replace")
    return Private().check(("text", n, line) for n, line in enumerate(text.splitlines(), 1))


def main(args):
    for stream in (sys.stdin, sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="replace")
    command, rest = (args[0], args[1:]) if args else ("", [])
    try:
        if command == "text" and rest:
            problems = check_text(rest[0])
        elif command == "commit-msg" and rest:
            problems = commit_msg(rest[0])
        else:
            import os
            os.chdir(git("rev-parse", "--show-toplevel").strip())
            if command == "install":
                problems = install()
            elif command == "links":
                problems = links(staged=False, web="--web" in rest)
            elif command == "all":
                problems = check_all()
            elif command == "pre-commit":
                problems = pre_commit()
            elif command == "pre-push":
                problems = pre_push(rest[0] if rest else "origin")
            else:
                print(__doc__)
                return 2
    except Setup as error:
        print("BLOCKED: %s" % error)
        return 2
    for problem in dict.fromkeys(problems):
        print("PROBLEM: " + problem)
    if not problems and command != "install":
        print("harness %s: no problems" % command)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
