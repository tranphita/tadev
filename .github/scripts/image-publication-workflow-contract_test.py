#!/usr/bin/env python3
"""Protect image publication credentials, input data, and promotion ordering."""

from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[2]
CI = (ROOT / ".github/workflows/ci-base-image.yml").read_text()


class ImagePublicationContractTest(unittest.TestCase):
    # @covers AC-CI-ACTIONS-SECURITY-002.2
    def test_image_source_checkouts_never_persist_credentials(self):
        self.assertEqual(CI.count("uses: actions/checkout@"), 1)
        self.assertIn("persist-credentials: false", CI)

    # @covers AC-CI-ACTIONS-SECURITY-002.4
    def test_publication_keeps_existing_event_and_size_gates(self):
        self.assertIn("github.event_name == 'workflow_dispatch'", CI)
        self.assertIn("github.event_name == 'push' && github.ref == 'refs/heads/main'", CI)
        self.assertIn("push: ${{ github.event_name == 'workflow_dispatch' ||", CI)
        lint = (ROOT / ".github/workflows/lint-action-pinning.yml").read_text()
        self.assertIn("python3 .github/scripts/image-publication-workflow-contract_test.py", lint)


if __name__ == "__main__":
    unittest.main()
