from __future__ import annotations

import json
import math
import os
import re
import tempfile
from pathlib import Path
from threading import Lock
from typing import Any
from uuid import uuid4

from agent_marketplace.security import pseudonymize, redact_pii

TOKEN_RE = re.compile(r"[a-z0-9]+")
EMBED_DIM = 256


def _tokenize(text: str) -> list[str]:
    return TOKEN_RE.findall(text.lower())


def _embed(text: str) -> dict[int, float]:
    counts: dict[int, float] = {}
    for token in _tokenize(text):
        bucket = hash(token) % EMBED_DIM
        counts[bucket] = counts.get(bucket, 0.0) + 1.0
    norm = math.sqrt(sum(v * v for v in counts.values())) or 1.0
    return {k: v / norm for k, v in counts.items()}


def _cosine(a: dict[int, float], b: dict[int, float]) -> float:
    if len(a) > len(b):
        a, b = b, a
    return sum(value * b.get(key, 0.0) for key, value in a.items())


class LocalVectorMemory:
    def __init__(self, path: str | None = None, collection: str = "marketplace_memory") -> None:
        self.collection = collection
        default_path = Path(os.getenv("MARKETPLACE_MEMORY_PATH")) if os.getenv("MARKETPLACE_MEMORY_PATH") else Path(tempfile.mkdtemp(prefix="marketplace_memory_")) / "memory.json"
        self.path = Path(path) if path else default_path
        self._lock = Lock()
        self._records: list[dict[str, Any]] = []
        self._load()

    @property
    def engine_name(self) -> str:
        return "local_vector"

    def _load(self) -> None:
        if self.path.exists():
            try:
                self._records = json.loads(self.path.read_text(encoding="utf-8"))
            except Exception:
                self._records = []

    def _save(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(json.dumps(self._records, indent=2), encoding="utf-8")

    def add_case_memory(self, *, request_text: str, normalized_text: str, customer_name: str, zipcode: str, category: str, status: str, provider_id: str | None, summary: str, metadata: dict[str, Any] | None = None) -> str:
        record_id = str(uuid4())
        redacted_request = redact_pii(request_text)
        redacted_summary = redact_pii(summary)
        embedding = _embed(f"{normalized_text} zipcode {zipcode} category {category} {status} {provider_id or ''}")
        record = {
            "memory_id": record_id,
            "kind": "case",
            "customer": pseudonymize(customer_name),
            "request_text": redacted_request,
            "summary": redacted_summary,
            "zipcode": zipcode,
            "category": category,
            "status": status,
            "provider_id": provider_id,
            "metadata": metadata or {},
            "embedding": embedding,
        }
        with self._lock:
            self._records.append(record)
            self._save()
        return record_id

    def search(self, *, query_text: str, zipcode: str | None = None, category: str | None = None, limit: int = 3) -> list[dict[str, Any]]:
        query_embedding = _embed(query_text)
        with self._lock:
            records = list(self._records)
        hits: list[dict[str, Any]] = []
        for record in records:
            if zipcode and record.get("zipcode") != zipcode:
                continue
            if category and record.get("category") != category:
                continue
            score = _cosine(query_embedding, record.get("embedding", {}))
            if score <= 0:
                continue
            hits.append(
                {
                    "memory_id": record["memory_id"],
                    "kind": record["kind"],
                    "score": round(score, 4),
                    "summary": record["summary"],
                    "status": record["status"],
                    "provider_id": record.get("provider_id"),
                    "zipcode": record.get("zipcode"),
                    "category": record.get("category"),
                }
            )
        hits.sort(key=lambda item: item["score"], reverse=True)
        return hits[:limit]

    def recent(self, limit: int = 20) -> list[dict[str, Any]]:
        with self._lock:
            items = list(self._records)[-limit:]
        sanitized = []
        for record in reversed(items):
            sanitized.append({k: v for k, v in record.items() if k != "embedding"})
        return sanitized

    def stats(self) -> dict[str, Any]:
        with self._lock:
            return {"engine": self.engine_name, "collection": self.collection, "count": len(self._records), "path": str(self.path)}


class ChromaVectorMemory(LocalVectorMemory):
    def __init__(self, path: str | None = None, collection: str = "marketplace_memory") -> None:
        try:
            import chromadb  # type: ignore
        except Exception as exc:  # pragma: no cover
            raise RuntimeError("chromadb is not installed") from exc
        self.chromadb = chromadb
        self.collection = collection
        default_path = Path(os.getenv("MARKETPLACE_MEMORY_PATH")) if os.getenv("MARKETPLACE_MEMORY_PATH") else Path(tempfile.mkdtemp(prefix="marketplace_chroma_"))
        self.path = Path(path) if path else default_path
        self.client = chromadb.PersistentClient(path=str(self.path))
        self.col = self.client.get_or_create_collection(name=collection)

    @property
    def engine_name(self) -> str:
        return "chroma"

    def add_case_memory(self, *, request_text: str, normalized_text: str, customer_name: str, zipcode: str, category: str, status: str, provider_id: str | None, summary: str, metadata: dict[str, Any] | None = None) -> str:
        record_id = str(uuid4())
        redacted_request = redact_pii(request_text)
        redacted_summary = redact_pii(summary)
        embedding_sparse = _embed(f"{normalized_text} zipcode {zipcode} category {category} {status} {provider_id or ''}")
        embedding = [0.0] * EMBED_DIM
        for idx, value in embedding_sparse.items():
            embedding[idx] = value
        payload = {
            "customer": pseudonymize(customer_name),
            "request_text": redacted_request,
            "summary": redacted_summary,
            "zipcode": zipcode,
            "category": category,
            "status": status,
            "provider_id": provider_id or "",
            **(metadata or {}),
        }
        self.col.add(ids=[record_id], embeddings=[embedding], documents=[redacted_summary], metadatas=[payload])
        return record_id

    def search(self, *, query_text: str, zipcode: str | None = None, category: str | None = None, limit: int = 3) -> list[dict[str, Any]]:
        embedding_sparse = _embed(query_text)
        embedding = [0.0] * EMBED_DIM
        for idx, value in embedding_sparse.items():
            embedding[idx] = value
        where: dict[str, Any] | None = None
        clauses = []
        if zipcode:
            clauses.append({"zipcode": zipcode})
        if category:
            clauses.append({"category": category})
        if clauses:
            where = clauses[0] if len(clauses) == 1 else {"$and": clauses}
        results = self.col.query(query_embeddings=[embedding], n_results=limit, where=where)
        hits = []
        for idx, memory_id in enumerate(results.get("ids", [[]])[0]):
            metadata = results.get("metadatas", [[]])[0][idx]
            distance = results.get("distances", [[]])[0][idx] if results.get("distances") else 0.0
            score = max(0.0, 1.0 - float(distance))
            hits.append(
                {
                    "memory_id": memory_id,
                    "kind": "case",
                    "score": round(score, 4),
                    "summary": metadata.get("summary", ""),
                    "status": metadata.get("status", "unknown"),
                    "provider_id": metadata.get("provider_id") or None,
                    "zipcode": metadata.get("zipcode"),
                    "category": metadata.get("category"),
                }
            )
        return hits

    def recent(self, limit: int = 20) -> list[dict[str, Any]]:
        results = self.col.get(limit=limit, include=["metadatas", "documents"])
        rows = []
        ids = results.get("ids", [])
        metadatas = results.get("metadatas", [])
        documents = results.get("documents", [])
        for idx, memory_id in enumerate(ids):
            metadata = metadatas[idx] if idx < len(metadatas) else {}
            rows.append({
                "memory_id": memory_id,
                "kind": "case",
                "summary": metadata.get("summary") or (documents[idx] if idx < len(documents) else ""),
                "status": metadata.get("status"),
                "provider_id": metadata.get("provider_id") or None,
                "zipcode": metadata.get("zipcode"),
                "category": metadata.get("category"),
                "customer": metadata.get("customer"),
            })
        return list(reversed(rows))

    def stats(self) -> dict[str, Any]:
        return {"engine": self.engine_name, "collection": self.collection, "count": self.col.count(), "path": str(self.path)}


def create_memory_backend() -> LocalVectorMemory:
    backend = os.getenv("MARKETPLACE_MEMORY_BACKEND", "local").strip().lower()
    if backend == "chroma":
        try:
            return ChromaVectorMemory()
        except Exception:
            return LocalVectorMemory()
    return LocalVectorMemory()
