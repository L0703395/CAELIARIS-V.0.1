"""Append-only, hash-chained event journal for the Caeliaris prototype.

This module records provenance and state transitions. It does not claim that a
record is scientifically true; it makes changes detectable and auditable.
"""

from __future__ import annotations

import hashlib
import json
import os
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable

GENESIS_HASH = "0" * 64
SCHEMA_VERSION = 1


def _canonical_json(value: Any) -> str:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def _record_hash(record_without_hash: dict[str, Any]) -> str:
    return hashlib.sha256(_canonical_json(record_without_hash).encode("utf-8")).hexdigest()


class EventJournal:
    """Write and verify newline-delimited, hash-chained JSON event records."""

    def __init__(self, path: str | os.PathLike[str]):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)

    def _read_records(self) -> list[dict[str, Any]]:
        if not self.path.exists():
            return []
        records: list[dict[str, Any]] = []
        with self.path.open("r", encoding="utf-8") as stream:
            for line_number, line in enumerate(stream, start=1):
                if not line.strip():
                    raise ValueError(f"Blank journal line at {line_number}")
                try:
                    value = json.loads(line)
                except json.JSONDecodeError as exc:
                    raise ValueError(f"Invalid JSON at journal line {line_number}") from exc
                if not isinstance(value, dict):
                    raise ValueError(f"Journal line {line_number} is not an object")
                records.append(value)
        return records

    def append(
        self,
        event_type: str,
        payload: dict[str, Any],
        *,
        source: str,
        metadata: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        """Append one event and return the committed record.

        Callers should avoid putting credentials or unnecessary personal data in
        payloads. Existing records are never edited by this API.
        """
        if not event_type or not event_type.strip():
            raise ValueError("event_type must be a non-empty string")
        if not source or not source.strip():
            raise ValueError("source must be a non-empty string")
        if not isinstance(payload, dict):
            raise TypeError("payload must be a dictionary")

        previous = self._read_records()
        previous_hash = previous[-1]["hash"] if previous else GENESIS_HASH
        record: dict[str, Any] = {
            "schema_version": SCHEMA_VERSION,
            "event_id": str(uuid.uuid4()),
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "event_type": event_type.strip(),
            "source": source.strip(),
            "payload": payload,
            "metadata": metadata or {},
            "previous_hash": previous_hash,
        }
        record["hash"] = _record_hash(record)

        with self.path.open("a", encoding="utf-8") as stream:
            stream.write(_canonical_json(record) + "\n")
            stream.flush()
            os.fsync(stream.fileno())
        return record

    def records(self) -> Iterable[dict[str, Any]]:
        """Return a snapshot of the journal records."""
        return tuple(self._read_records())

    def verify(self) -> dict[str, Any]:
        """Verify record structure, ordering, and the complete hash chain."""
        records = self._read_records()
        expected_previous = GENESIS_HASH

        for index, record in enumerate(records, start=1):
            supplied_hash = record.get("hash")
            body = {key: value for key, value in record.items() if key != "hash"}
            calculated_hash = _record_hash(body)

            if record.get("previous_hash") != expected_previous:
                return {
                    "valid": False,
                    "records_checked": index - 1,
                    "failed_record": index,
                    "reason": "previous_hash_mismatch",
                }
            if supplied_hash != calculated_hash:
                return {
                    "valid": False,
                    "records_checked": index - 1,
                    "failed_record": index,
                    "reason": "record_hash_mismatch",
                }
            expected_previous = supplied_hash

        return {
            "valid": True,
            "records_checked": len(records),
            "head_hash": expected_previous,
        }
