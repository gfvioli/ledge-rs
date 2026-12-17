"""Tests for the clean-room wall. Run: python3 -m unittest discover tools/clean-room"""

import json
import subprocess
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import wall  # noqa: E402

WALL = str(Path(__file__).parent / "wall.py")

MUST_BLOCK = [
    "git clone https://github.com/treeverse/lakeFS.git",
    "git clone git@github.com:treeverse/lakeFS",
    "cd /tmp && git fetch https://github.com/treeverse/lakefs main",
    "gh repo clone treeverse/lakeFS",
    "gh search code 'Graveler' --repo treeverse/lakeFS",
    "gh search code merge --owner treeverse",
    "gh api repos/treeverse/lakeFS/contents/pkg/graveler",
    "gh api repos/treeverse/lakeFS/tarball/v1.80.0",
    "gh api repos/treeverse/lakeFS/pulls/10536/files",
    "curl https://api.github.com/repos/treeverse/lakeFS/git/trees/master",
    "curl -L https://github.com/treeverse/lakeFS/archive/refs/tags/v1.86.0.tar.gz",
    "https://github.com/treeverse/lakeFS/blob/master/pkg/graveler/graveler.go",
    "https://github.com/treeverse/lakeFS/tree/v1.86.0/pkg",
    "https://github.com/treeverse/lakeFS/blob/master/api/swagger.yml",
    "https://github.com/treeverse/lakeFS/pull/10536/files",
    "https://github.com/treeverse/lakeFS/commit/abc123",
    "https://raw.githubusercontent.com/treeverse/lakeFS/master/pkg/kv/store.go",
    "https://codeload.github.com/treeverse/lakeFS/zip/master",
    "go get github.com/treeverse/lakefs@v1.86.0",
    "go mod download github.com/treeverse/lakefs",
    "/home/u/go/pkg/mod/github.com/treeverse/lake!f!s@v1.86.0/pkg/graveler",
    "https://pkg.go.dev/github.com/treeverse/lakefs/pkg/graveler",
    "https://deepwiki.com/treeverse/lakeFS",
    "https://sourcegraph.com/github.com/treeverse/lakeFS",
    "https://github1s.com/treeverse/lakeFS",
    "pip download lakefs-sdk==1.86.0",
    "uv pip install lakefs",
    "uv run --with lakefs python x.py",
    "npm pack @treeverse/lakefs-client",
    ".venv/lib/python3.12/site-packages/lakefs_sdk/api/branches_api.py",
    'import "github.com/treeverse/lakefs/pkg/graveler"',
    "Licensor: Treeverse, Inc.",
]

MUST_ALLOW = [
    "https://docs.lakefs.io/concepts/architecture/",
    "https://docs.lakefs.io/reference/api.html",
    "https://lakefs.io/blog/",
    "https://github.com/treeverse/lakeFS",
    "https://github.com/treeverse/lakeFS/pull/10536",
    "https://github.com/treeverse/lakeFS/blob/master/LICENSE",
    "https://github.com/treeverse/lakeFS/blob/master/README.md",
    "https://raw.githubusercontent.com/treeverse/lakeFS/master/LICENSE",
    "gh api repos/treeverse/lakeFS/releases/latest",
    "gh api repos/treeverse/lakeFS/readme",
    "docker run --rm -p 8000:8000 treeverse/lakefs:1.86.0 run --quickstart",
    "uv pip install lakefs-spec",
    "cargo add deltalake-lakefs",
    "git clone https://github.com/delta-io/delta-rs",
    "ledge is lakeFS-compatible",
    "pip install lakefsx",
]


class WallRules(unittest.TestCase):
    def test_blocks(self):
        for text in MUST_BLOCK:
            with self.subTest(text=text):
                self.assertTrue(wall.find(text), f"should block: {text}")

    def test_allows(self):
        for text in MUST_ALLOW:
            with self.subTest(text=text):
                self.assertEqual(wall.find(text), [], f"should allow: {text}")


def run(cmd, payload):
    data = payload if isinstance(payload, str) else json.dumps(payload)
    return subprocess.run([sys.executable, WALL, cmd], input=data, capture_output=True, text=True)


class WallAdapters(unittest.TestCase):
    def test_check_tool_nested_input(self):
        p = run("check-tool", {"tool": "bash", "input": {"command": "git clone https://github.com/treeverse/lakeFS"}})
        self.assertEqual(p.returncode, 2)
        self.assertIn("git-clone", p.stderr)

    def test_check_tool_allows(self):
        p = run("check-tool", {"tool": "bash", "input": {"command": "cargo test"}})
        self.assertEqual(p.returncode, 0, p.stderr)

    def test_check_text_ignores_access_only(self):
        # Mentioning a docs page in output is fine; only source text is redacted.
        self.assertEqual(run("check-text", "see https://docs.lakefs.io").returncode, 0)
        self.assertEqual(run("check-text", 'import "github.com/treeverse/lakefs/pkg/kv"').returncode, 2)

    def test_claude_hook_events(self):
        pre = {"hook_event_name": "PreToolUse", "tool_name": "WebFetch",
               "tool_input": {"url": "https://github.com/treeverse/lakeFS/tree/master/pkg"}}
        self.assertEqual(run("claude-hook", pre).returncode, 2)
        prompt = {"hook_event_name": "UserPromptSubmit", "prompt": "Licensed Work: lakeFS ..."}
        self.assertEqual(run("claude-hook", prompt).returncode, 2)
        ok = {"hook_event_name": "PreToolUse", "tool_name": "Bash", "tool_input": {"command": "ls"}}
        self.assertEqual(run("claude-hook", ok).returncode, 0)

    def test_bad_input_fails_closed(self):
        self.assertEqual(run("check-tool", "not json").returncode, 1)


if __name__ == "__main__":
    unittest.main()
