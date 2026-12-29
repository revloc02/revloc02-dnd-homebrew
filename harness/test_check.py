"""Run with: python harness/test_check.py

Each test works in a throwaway repo with made-up names.
"""
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
ENV = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
ADDRESS = "someone" + "@" + "mail.test"  # split so this file passes its own check
BOOK = "the old lantern swung twice above the flooded stair while nobody at all was watching it"


class HarnessTest(unittest.TestCase):
    def setUp(self):
        self.top = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.top, ignore_errors=True)
        self.repo = self.top / "repo"
        self.repo.mkdir()
        self.git("init", "-q", "-b", "main")
        self.git("config", "user.name", "Tester")
        self.git("config", "user.email", "1+tester@users.noreply.github.com")
        shutil.copytree(HERE, self.repo / "harness", ignore=shutil.ignore_patterns("__pycache__"))
        for hook in (self.repo / "harness/hooks").iterdir():
            hook.chmod(0o755)
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "Start")
        self.check("install")
        self.words = self.repo / ".git/private/words.txt"
        self.words.write_text("Zebulina\n=Will\nIron Harbor # a place\n", "utf-8")

    def run_it(self, *args, **kw):
        done = subprocess.run(args, cwd=self.repo, env=ENV, stdout=subprocess.PIPE,
                              stderr=subprocess.STDOUT, **kw)
        return done.returncode, done.stdout.decode("utf-8", "replace")

    def git(self, *args):
        return self.run_it("git", *args)

    def check(self, *args, **kw):
        return self.run_it(sys.executable, "harness/check.py", *args, **kw)

    def commit(self, name, text, message="Add a file", *flags):
        path = self.repo / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, "utf-8")
        self.git("add", "-A")
        return self.git("commit", "-m", message, *flags)

    def blocked(self, result, words):
        self.assertNotEqual(result[0], 0, result[1])
        self.assertIn(words, result[1])

    def passes(self, result):
        self.assertEqual(result[0], 0, result[1])

    def test_clean_commit_passes(self):
        self.passes(self.commit("a.md", "# Hello\n\nThe party will rest.\n"))

    def test_private_words(self):
        for text in ("ZEBULINA's tower", "Ask Will first", "the iron-harbor docks", "see zebulina_notes"):
            with self.subTest(text):
                result = self.commit("a.md", "fine\n%s\n" % text)
                self.blocked(result, "a.md:2: private word")
                self.assertNotIn("zebulina", result[1].lower().replace("words.txt", ""))

    def test_word_inside_another_word_passes(self):
        self.passes(self.commit("a.md", "Willow and Goodwill\n"))

    def test_private_word_in_file_name(self):
        self.blocked(self.commit("npc/zebulina.md", "hi\n"), "private word")

    def test_private_word_in_message(self):
        self.blocked(self.commit("a.md", "hi\n", "Notes for Zebulina"), "commit message:1: private word")

    def test_private_word_in_branch_name(self):
        self.git("checkout", "-q", "-b", "zebulina-arc")
        self.blocked(self.commit("a.md", "hi\n"), "branch name: private word")

    def test_email(self):
        self.blocked(self.commit("a.md", ADDRESS + "\n"), "a.md:1: email address")
        self.git("config", "user.email", ADDRESS)
        self.blocked(self.commit("a.md", "hi\n"), "GIT_AUTHOR_IDENT: email address")

    def test_line_that_looks_like_a_diff_header(self):
        self.blocked(self.commit("a.md", "++ Zebulina\n"), "private word")

    def test_copied_text(self):
        (self.repo / ".git/private/texts/book.txt").write_text(BOOK, "utf-8")
        words = BOOK.split()
        self.blocked(self.commit("a.md", "x\n%s\n%s\n" % (" ".join(words[:7]), " ".join(words[7:]))),
                     "a.md:2: repeats")
        self.passes(self.commit("a.md", " ".join(words[:11]) + "\n"))

    def test_no_word_list_blocks(self):
        self.words.write_text("# nothing\n", "utf-8")
        self.blocked(self.commit("a.md", "hi\n"), "word list is empty")
        self.words.unlink()
        self.blocked(self.commit("a.md", "hi\n"), "No private word list")

    def test_push_catches_commits_that_skipped_the_hook(self):
        remote = self.top / "remote.git"
        self.git("init", "-q", "--bare", str(remote))
        self.git("remote", "add", "origin", str(remote))
        self.passes(self.git("push", "--no-verify", "origin", "main"))
        self.passes(self.commit("a.md", "hi\n"))
        self.passes(self.git("push", "origin", "main"))
        self.passes(self.commit("a.md", "Zebulina\n", "Oops", "--no-verify"))
        self.passes(self.commit("a.md", "hi\n", "Remove it"))
        self.blocked(self.git("push", "origin", "main"), "private word")

    def test_text_for_github(self):
        self.blocked(self.check("text", "-", input=b"Ask Zebulina"), "text:1: private word")
        self.passes(self.check("text", "-", input=b"Ask the DM"))

    def test_github_links(self):
        self.passes(self.commit("a.md", "# Top\n"))
        self.passes(self.commit("docs/b.md", "# Two `Words`!\n\n[up](../a.md#top) [own](#two-words)\n"
                                             "`[code](nope.md)`\n"))
        self.blocked(self.commit("a.md", "# Top\n[x](docs/B.md)\n"), "a.md:2: no such file")
        self.blocked(self.commit("a.md", "# Top\n[x](docs/b.md#three)\n"), "a.md:2: no such heading")

    def test_renaming_a_heading_breaks_links_to_it(self):
        self.passes(self.commit("a-gmb.md", "[x](#dying-medicine)\n# Dying\n## Medicine\n"))
        self.blocked(self.commit("a-gmb.md", "[x](#dying-medicine)\n# Dying\n## Healing\n"), "no such heading")

    def test_gmbinder_counts_a_summary_box_above_a_heading(self):
        text = "[x](#%s)\n# Hit Dice\n> #### Summary\n\n### Long Rest\n### Spending\n"
        self.passes(self.commit("a-gmb.md", text % "hit-dice-summary-long-rest"))
        self.passes(self.commit("a-gmb.md", text % "hit-dice-summary-spending"))
        self.blocked(self.commit("a-gmb.md", text % "hit-dice-long-rest"), "no such heading")

    def test_gmbinder_needs_the_long_anchor(self):
        self.blocked(self.commit("a-gmb.md", "[x](#medicine)\n# Dying\n## Medicine\n"), "no such heading")

    def test_summary_boxes_that_differ_are_only_noted(self):
        text = "> #### Dying Summary\n> - DC %d\n\n"
        result = self.commit("a-gmb.md", text % 10 + text % 15)
        self.passes(result)
        self.assertIn('the two "Dying Summary" boxes differ (lines 1 and 4)', result[1])


if __name__ == "__main__":
    unittest.main()
