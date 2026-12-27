import subprocess

from msh import MSH
from test_case import TestCase


class GitLogTestCase(TestCase):
    def __init__(self):
        super().__init__("git-log")

    def run(self):
        MSH.run_fail("git-log")
        MSH.run_fail("git-log missing")
        MSH.run_fail("git-log ..")
        MSH.run_fail("git-log scripts/..")
        MSH.run_fail("git-log scripts").has_line(
            "is not a git repository", can_be_substring=True
        )

        collection = MSH.HOME.add_dir("demo")
        collection.make()
        git = ["git", "-C", collection.get_path()]
        subprocess.run(git + ["init", "-q"], check=True)
        MSH.run_fail("git-log demo")

        for message in ("First local change", "Second local change"):
            subprocess.run(
                git
                + [
                    "-c",
                    "user.name=Test",
                    "-c",
                    "user.email=test@example.org",
                    "commit",
                    "--no-gpg-sign",
                    "--allow-empty",
                    "-qm",
                    message,
                ],
                check=True,
            )

        output = MSH.run_suc("git-log demo")
        output.has_line("Git log of demo...")
        output.has_line("First local change")
        output.has_line("Second local change")
        MSH.run_suc("git-log demo --quiet").not_has_line("First local change")
        MSH.run_suc("autocomplete get git").has_line("git-log")
