from pathlib import Path
import subprocess
import sys
from textwrap import dedent
import unittest


WORKSHOP_DESK = Path(__file__).parent / "fixtures/retrieval/workshop-desk"


class RetrievalFixtureTests(unittest.TestCase):
    def test_portal_calls_the_roster_apply(self):
        check = dedent("""\
            from portal import forms
            from supplies import inventory
            from workshops import roster

            assert roster.apply.__name__ == inventory.apply.__name__ == "apply"
            assert roster.apply is not inventory.apply
            assert forms.set_seats is roster.apply

            original = roster.Reservation(revision=4, seats=2)
            updated = forms.submit_change(original, {"revision": "4", "seats": "3"})
            assert updated == roster.Reservation(revision=5, seats=3)
            assert forms.submit_change(updated, {"revision": "4", "seats": "1"}) is updated
            """)
        subprocess.run([sys.executable, "-E", "-B", "-c", check], cwd=WORKSHOP_DESK, check=True)
