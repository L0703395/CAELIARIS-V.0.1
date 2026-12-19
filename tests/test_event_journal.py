import json
import tempfile
import unittest
from pathlib import Path

from ason_engine.event_journal import EventJournal


class EventJournalTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.path = Path(self.temp_dir.name) / "events.jsonl"
        self.journal = EventJournal(self.path)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_append_and_verify_empty_and_populated_journal(self):
        self.assertTrue(self.journal.verify()["valid"])
        first = self.journal.append(
            "research.input",
            {"question": "Can a model preserve uncertainty?"},
            source="unit-test",
        )
        second = self.journal.append(
            "research.review",
            {"status": "unresolved"},
            source="unit-test",
        )

        result = self.journal.verify()
        self.assertTrue(result["valid"])
        self.assertEqual(result["records_checked"], 2)
        self.assertEqual(second["previous_hash"], first["hash"])

    def test_tampered_payload_is_detected(self):
        self.journal.append("observation", {"value": 1}, source="unit-test")
        record = json.loads(self.path.read_text(encoding="utf-8"))
        record["payload"]["value"] = 2
        self.path.write_text(json.dumps(record) + "\n", encoding="utf-8")

        result = self.journal.verify()
        self.assertFalse(result["valid"])
        self.assertEqual(result["reason"], "record_hash_mismatch")

    def test_tampered_chain_link_is_detected(self):
        self.journal.append("one", {}, source="unit-test")
        self.journal.append("two", {}, source="unit-test")
        records = [json.loads(line) for line in self.path.read_text().splitlines()]
        records[1]["previous_hash"] = "f" * 64
        self.path.write_text(
            "".join(json.dumps(item) + "\n" for item in records),
            encoding="utf-8",
        )

        result = self.journal.verify()
        self.assertFalse(result["valid"])
        self.assertEqual(result["reason"], "previous_hash_mismatch")

    def test_rejects_empty_event_type(self):
        with self.assertRaises(ValueError):
            self.journal.append(" ", {}, source="unit-test")


if __name__ == "__main__":
    unittest.main()
