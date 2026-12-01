
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class KnowledgeRetriever:

    def __init__(self, documents):

        self.documents = documents

        self.texts = [
            doc["title"] + " " + doc["content"]
            for doc in documents
        ]

        self.vectorizer = TfidfVectorizer(
            stop_words="english"
        )

        self.document_vectors = self.vectorizer.fit_transform(
            self.texts
        )

    def search(self, query, top_k=3, min_score=0.20):

        query_vector = self.vectorizer.transform([query])

        scores = cosine_similarity(
            query_vector,
            self.document_vectors
        )[0]

        ranked_indices = scores.argsort()[::-1]

        results = []

        for index in ranked_indices:

            score = float(scores[index])

        # Ignore documents with low similarity
            if score < min_score:
                continue

            results.append({
                "id": self.documents[index]["id"],
                "title": self.documents[index]["title"],
                "category": self.documents[index]["category"],
                "content": self.documents[index]["content"],
                "score": score
            })

            if len(results) == top_k:
                break

        return results

if __name__ == "__main__":

    from knowledge_base.knowledge import knowledge_base

    retriever = KnowledgeRetriever(knowledge_base)

    results = retriever.search(
        "VPN connection timeout on corporate network",
        top_k=2
    )

    for result in results:
        print("\nTitle:", result["title"])
        print("Score:", result["score"])
