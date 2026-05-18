"""Local embedding model that simulates Vertex AI text embeddings."""

from __future__ import annotations

import math
import re
from collections import Counter
from dataclasses import dataclass
from typing import Iterable


@dataclass
class EmbeddingRecord:
    values: list[float]


class MockTextEmbeddingModel:
    """Local stand-in for vertexai.language_models.TextEmbeddingModel."""

    def __init__(self) -> None:
        self.vocabulary: dict[str, int] = {}
        self.idf: list[float] | None = None
        self._is_fitted = False

    @classmethod
    def from_pretrained(cls, _model_name: str) -> "MockTextEmbeddingModel":
        return cls()

    def fit(self, texts: Iterable[str]) -> None:
        documents = [self._tokenize(text) for text in texts]
        terms: dict[str, int] = {}
        document_frequency: Counter[str] = Counter()

        for tokens in documents:
            for token in sorted(set(tokens)):
                document_frequency[token] += 1
                if token not in terms:
                    terms[token] = len(terms)

        total_documents = max(len(documents), 1)
        idf = [0.0] * len(terms)
        for token, index in terms.items():
            idf[index] = math.log((1 + total_documents) / (1 + document_frequency[token])) + 1.0

        self.vocabulary = terms
        self.idf = idf
        self._is_fitted = True

    def embed(self, texts: Iterable[str]) -> list[list[float]]:
        if not self._is_fitted:
            raise RuntimeError("Embedding model must be fitted before calling embed().")
        assert self.idf is not None

        rows: list[list[float]] = []
        for text in texts:
            tokens = self._tokenize(text)
            counts = Counter(tokens)
            total_tokens = max(len(tokens), 1)
            vector = [0.0] * len(self.vocabulary)
            for token, count in counts.items():
                index = self.vocabulary.get(token)
                if index is None:
                    continue
                term_frequency = count / total_tokens
                vector[index] = term_frequency * self.idf[index]
            rows.append(vector)
        return rows

    def get_embeddings(self, texts: Iterable[str]) -> list[EmbeddingRecord]:
        return [EmbeddingRecord(values=row) for row in self.embed(texts)]

    @staticmethod
    def _tokenize(text: str) -> list[str]:
        words = re.findall(r"[a-z0-9]+", text.lower())
        bigrams = [f"{words[i]}_{words[i + 1]}" for i in range(len(words) - 1)]
        return words + bigrams
