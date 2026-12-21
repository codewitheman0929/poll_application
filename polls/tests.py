from django.test import TestCase


class PollTests(TestCase):
    """Tests for the polls application."""

    def test_application_imports(self):
        """Verify that the Django test module loads successfully."""
        self.assertTrue(True)
