# Same transactions, two paradigms:
# with labels (supervised) and without them (unsupervised).
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import IsolationForest

rng = np.random.default_rng(7)
# columns: amount in dollars, purchases per hour
normal = rng.normal(loc=[50, 2], scale=[20, 1], size=(500, 2))
fraud = rng.normal(loc=[900, 12], scale=[150, 3], size=(10, 2))
X = np.vstack([normal, fraud])
y = np.array([0] * 500 + [1] * 10)   # labels: 1 = confirmed fraud

# Supervised: learn from labeled history, then predict a label for new data
clf = LogisticRegression(max_iter=1000).fit(X, y)
new = [[1000, 15]]                   # $1,000 at 15 purchases/hour
print("Supervised prediction:", clf.predict(new)[0])

# Unsupervised: no labels at all, just flag what looks unusual
iso = IsolationForest(contamination=0.02, random_state=7).fit(X)
print("Unsupervised flag (-1 = anomaly):", iso.predict(new)[0])
