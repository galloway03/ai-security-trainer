# Permission-aware retrieval: filter BEFORE text reaches the model.
docs = [
    {"id": "handbook", "groups": {"all"}, "text": "pay day is the 25th"},
    {"id": "salary-letter-17", "groups": {"hr"},
     "text": "your pay is 92,000"},
    {"id": "exec-plan", "groups": {"execs"}, "text": "pay cuts planned"},
]

def retrieve(query, user_groups):
    allowed = user_groups | {"all"}
    hits = [d for d in docs if query in d["text"]]
    return [d["id"] for d in hits if d["groups"] & allowed]

print("contractor:", retrieve("pay", {"contractors"}))
print("hr staff:  ", retrieve("pay", {"hr"}))
print("executive: ", retrieve("pay", {"execs"}))
