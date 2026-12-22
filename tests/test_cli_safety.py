import unittest
from types import SimpleNamespace

from spdw_purge.cli import confirm_destructive


class DestructiveConfirmationTests(unittest.TestCase):
    def test_safe_categories_do_not_prompt(self):
        categories = [SimpleNamespace(key="apt_cache")]
        self.assertTrue(confirm_destructive(
            categories, input_fn=lambda _prompt: self.fail("unexpected prompt")
        ))

    def test_destructive_category_requires_exact_category_phrase(self):
        categories = [SimpleNamespace(key="cache_user")]
        self.assertFalse(confirm_destructive(
            categories, input_fn=lambda _prompt: "YES"
        ))
        self.assertTrue(confirm_destructive(
            categories, input_fn=lambda prompt: prompt.split("type ", 1)[1].split(" to proceed", 1)[0]
        ))

    def test_dry_run_never_prompts(self):
        categories = [SimpleNamespace(key="kernels")]
        self.assertTrue(confirm_destructive(
            categories, dry_run=True,
            input_fn=lambda _prompt: self.fail("dry-run must not prompt")
        ))

    def test_multiple_destructive_categories_have_stable_order(self):
        categories = [
            SimpleNamespace(key="privacy"),
            SimpleNamespace(key="kernels"),
        ]
        seen = []
        def answer(prompt):
            seen.append(prompt)
            return "DELETE kernels,privacy"
        self.assertTrue(confirm_destructive(categories, input_fn=answer))
        self.assertEqual(len(seen), 1)
        self.assertIn("DELETE kernels,privacy", seen[0])


if __name__ == "__main__":
    unittest.main()
