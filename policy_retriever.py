from sklearn.feature_extraction.text import TfidfVectorizer

from policy_loader import load_policy_sections


class PolicyRetriever:
    def __init__(self):
        self.sections = load_policy_sections()
        if not self.sections:
            raise RuntimeError("No policy sections were loaded.")

        self.vectorizer = TfidfVectorizer(
            stop_words="english",
            ngram_range=(1, 2),
        )
        self.index = self.vectorizer.fit_transform(
            f"{section['doc_id'].replace('_', ' ')} {section['text']}"
            for section in self.sections
        )

    def search(self, question, limit=5):
        query_vector = self.vectorizer.transform([question])
        scores = (self.index @ query_vector.T).toarray().ravel()
        ranked_indices = scores.argsort()[::-1]

        return [
            (self.sections[index], float(scores[index]))
            for index in ranked_indices[:limit]
            if scores[index] > 0
        ]


if __name__ == "__main__":
    import sys

    question = " ".join(sys.argv[1:])
    if not question:
        raise SystemExit('Usage: python policy_retriever.py "Your question"')

    for section, score in PolicyRetriever().search(question):
        print(f"{section['doc_id']}#{section['section']}  score={score:.3f}")
        print(section["text"])
        print()