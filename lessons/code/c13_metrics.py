# Why accuracy misleads on rare events such as fraud.
from sklearn.metrics import (accuracy_score, f1_score,
                             precision_score, recall_score)

# 10 real frauds in 1,000 transactions
y_true = [1] * 10 + [0] * 990
# the model catches 3 of the 10 and never raises a false alarm
y_pred = [1] * 3 + [0] * 7 + [0] * 990

print("Accuracy :", accuracy_score(y_true, y_pred))   # looks great
print("Precision:", precision_score(y_true, y_pred))  # every alert was real
print("Recall   :", recall_score(y_true, y_pred))     # 7 of 10 missed
print("F1       :", round(f1_score(y_true, y_pred), 2))
