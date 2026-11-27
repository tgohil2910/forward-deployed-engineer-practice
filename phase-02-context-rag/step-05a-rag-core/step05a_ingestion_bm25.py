import math
import re
from collections import Counter
from typing import List


def tokenize(text: str) -> List[str]:
    return re.findall(r"[a-z0-9_\-]+", text.lower())


class MiniBM25:
    def __init__(self, docs: List[str], k1: float = 1.5, b: float = 0.75):
        self.k1, self.b = k1, b
        self.toks = [tokenize(d) for d in docs]
        self.doc_lens = [len(t) for t in self.toks]
        self.avgdl = sum(self.doc_lens) / max(len(self.doc_lens), 1)
        self.N = len(docs)
        self.df = Counter()
        self.tf = []
        for t in self.toks:
            c = Counter(t)
            self.tf.append(c)
            for term in c:
                self.df[term] += 1

    def score(self, query: str) -> List[float]:
        q_terms = tokenize(query)
        scores = [0.0] * self.N
        for term in q_terms:
            df = self.df.get(term, 0)
            if df == 0:
                continue
            idf = math.log((self.N - df + 0.5) / (df + 0.5) + 1.0)
            for i in range(self.N):
                f = self.tf[i].get(term, 0)
                if f == 0:
                    continue
                denom = f + self.k1 * (1 - self.b + self.b * self.doc_lens[i] / self.avgdl)
                scores[i] += idf * (f * (self.k1 + 1)) / denom
        return scores
