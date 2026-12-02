# RAG retrieval that applies the user's permissions
# BEFORE anything reaches the model.
DOCS = [
    {"id": "hr-001", "allowed": {"all"},
     "text": "Holiday schedule for 2027"},
    {"id": "hr-777", "allowed": {"hr"},
     "text": "Salary bands for every employee"},
    {"id": "it-042", "allowed": {"all"},
     "text": "How to reset your password"},
]

def search(query, docs):
    # stand-in for vector search: rank by shared words
    words = set(query.lower().split())
    def score(d):
        return len(words & set(d["text"].lower().split()))
    return sorted(docs, key=score, reverse=True)

def retrieve_for(user_groups, query, k=2):
    groups = user_groups | {"all"}
    permitted = [d for d in DOCS if d["allowed"] & groups]  # filter first
    return [d["id"] for d in search(query, permitted)[:k]]

print("Engineer:", retrieve_for({"engineering"}, "salary bands"))
print("HR:      ", retrieve_for({"hr"}, "salary bands"))
