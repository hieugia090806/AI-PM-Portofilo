"""Grading helper shared by every Day (you do not need to edit this file).

Each Day's tests call  E.check("task_name", your_result)  and this compares your result with the
reference answer stored in that Day's expected.json, printing a readable difference when they differ.
"""
from __future__ import annotations

import datetime as dt
import json
import math
import os
from pathlib import Path

import numpy as np
import pandas as pd

RECORD = os.environ.get("NP_RECORD") == "1"     # used once by the course author to create expected.json


def _scalar(v):
    if v is None or v is pd.NaT or v is pd.NA:
        return None
    if isinstance(v, np.generic):
        v = v.item()
    if isinstance(v, float):
        if math.isnan(v):
            return None
        if math.isinf(v):
            return "inf" if v > 0 else "-inf"
        return v
    if isinstance(v, (pd.Timestamp, dt.datetime, dt.date)):
        return v.isoformat()
    if isinstance(v, (pd.Timedelta, dt.timedelta)):
        return str(pd.Timedelta(v))
    if isinstance(v, pd.Interval):
        return str(v)
    if isinstance(v, (bool, int, str)):
        return v
    try:
        if pd.isna(v):
            return None
    except (TypeError, ValueError):
        pass
    return str(v)


def normalise(obj):
    """Turn numbers, arrays, Series, DataFrames, dicts and lists into plain JSON-friendly data."""
    if isinstance(obj, pd.DataFrame):
        return {"__type__": "DataFrame",
                "columns": [str(c) for c in obj.columns],
                "index_names": [None if n is None else str(n) for n in obj.index.names],
                "index": [normalise(i) for i in obj.index.tolist()],
                "rows": [[normalise(v) for v in row] for row in obj.astype(object).itertuples(index=False, name=None)]}
    if isinstance(obj, pd.Series):
        return {"__type__": "Series", "name": None if obj.name is None else str(obj.name),
                "index": [normalise(i) for i in obj.index.tolist()],
                "values": [normalise(v) for v in obj.astype(object).tolist()]}
    if isinstance(obj, pd.Index):
        return [normalise(v) for v in obj.tolist()]
    if isinstance(obj, np.ndarray):
        return {"__type__": "ndarray", "shape": list(obj.shape), "values": normalise(obj.tolist())}
    if isinstance(obj, dict):
        return {"__type__": "dict", "items": [[str(k), normalise(v)] for k, v in obj.items()]}
    if isinstance(obj, (list, tuple)):
        return [normalise(v) for v in obj]
    return _scalar(obj)


def _describe(x, limit=6):
    text = json.dumps(x, ensure_ascii=False, default=str)
    return text if len(text) < 300 else text[:300] + " ..."


def first_difference(got, want, path="result"):
    """Return a human readable description of the first difference, or None if equal."""
    if isinstance(want, dict) and want.get("__type__") in ("DataFrame", "Series", "ndarray", "dict"):
        kind = want["__type__"]
        if not isinstance(got, dict) or got.get("__type__") != kind:
            got_kind = got.get("__type__") if isinstance(got, dict) else type(got).__name__
            return f"{path}: expected a {kind}, got {got_kind}"
        if kind == "DataFrame":
            if got["columns"] != want["columns"]:
                return f"{path}: columns differ\n  expected: {want['columns']}\n  got:      {got['columns']}"
            if len(got["rows"]) != len(want["rows"]):
                return f"{path}: expected {len(want['rows'])} rows, got {len(got['rows'])}"
            if got["index_names"] != want["index_names"]:
                return f"{path}: index names differ: expected {want['index_names']}, got {got['index_names']}"
            d = first_difference(got["index"], want["index"], f"{path}.index")
            if d:
                return d
            for i, (g, w) in enumerate(zip(got["rows"], want["rows"])):
                if first_difference(g, w):
                    return f"{path}: row {i} (index {want['index'][i]!r}) differs\n  expected: {_describe(w)}\n  got:      {_describe(g)}"
            return None
        if kind == "Series":
            if got["name"] != want["name"]:
                return f"{path}: Series name differs: expected {want['name']!r}, got {got['name']!r}"
            if len(got["values"]) != len(want["values"]):
                return f"{path}: expected {len(want['values'])} values, got {len(got['values'])}"
            return (first_difference(got["index"], want["index"], f"{path}.index")
                    or first_difference(got["values"], want["values"], f"{path}.values"))
        if kind == "ndarray":
            if got["shape"] != want["shape"]:
                return f"{path}: expected shape {tuple(want['shape'])}, got {tuple(got['shape'])}"
            return first_difference(got["values"], want["values"], f"{path}.values")
        if kind == "dict":
            gk, wk = [k for k, _ in got["items"]], [k for k, _ in want["items"]]
            if sorted(gk) != sorted(wk):
                return f"{path}: keys differ\n  expected: {wk}\n  got:      {gk}"
            gd = dict(got["items"])
            for k, v in want["items"]:
                d = first_difference(gd[k], v, f"{path}[{k!r}]")
                if d:
                    return d
            return None
    if isinstance(want, list):
        if not isinstance(got, list):
            return f"{path}: expected a list/sequence, got {_describe(got)}"
        if len(got) != len(want):
            return f"{path}: expected length {len(want)}, got {len(got)}\n  expected: {_describe(want)}\n  got:      {_describe(got)}"
        for i, (g, w) in enumerate(zip(got, want)):
            d = first_difference(g, w, f"{path}[{i}]")
            if d:
                return d
        return None
    if isinstance(want, (int, float)) and not isinstance(want, bool) and isinstance(got, (int, float)):
        if math.isclose(got, want, rel_tol=1e-6, abs_tol=1e-6):
            return None
        return f"{path}: expected {want!r}, got {got!r}"
    if got != want:
        return f"{path}: expected {want!r}, got {got!r}"
    return None


def _sorted_rows(norm):
    if isinstance(norm, dict) and norm.get("__type__") == "DataFrame":
        rows = sorted(norm["rows"], key=lambda r: json.dumps(r, default=str))
        return {**norm, "rows": rows, "index": list(range(len(rows))), "index_names": [None]}
    if isinstance(norm, list):
        return sorted(norm, key=lambda r: json.dumps(r, default=str))
    return norm


class Expected:
    """Load the reference answers of one Day and compare results against them."""

    def __init__(self, test_file: str | Path):
        self.path = Path(test_file).resolve().parent / "expected.json"
        self.data = json.loads(self.path.read_text(encoding="utf-8")) if self.path.exists() else {}

    def check(self, key: str, value, ordered: bool = True) -> None:
        got = normalise(value)
        if RECORD:
            self.data[key] = {"value": got, "ordered": ordered}
            self.path.write_text(json.dumps(self.data, ensure_ascii=False, indent=1), encoding="utf-8")
            return
        assert key in self.data, f"expected.json has no answer for {key!r} (was the file changed?)"
        want = self.data[key]["value"]
        if not self.data[key]["ordered"]:
            got, want = _sorted_rows(got), _sorted_rows(want)
        diff = first_difference(got, want)
        assert diff is None, diff
