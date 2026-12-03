# A staged (canary) rollout that rolls back automatically
# if the new model's safety metric is worse than baseline.
baseline_unsafe_rate = 0.004   # current model, from monitoring
stages = [0.01, 0.05, 0.25, 1.00]
observed = {0.01: 0.004, 0.05: 0.005, 0.25: 0.011}
TOLERANCE = 1.5                # allow up to 50% above baseline

for share in stages:
    rate = observed.get(share)
    if rate is None:
        print(f"{share:>5.0%} of traffic: full rollout")
        break
    ok = rate <= baseline_unsafe_rate * TOLERANCE
    print(f"{share:>5.0%} of traffic: unsafe rate {rate:.3f} "
          f"{'ok, expand' if ok else '-> ROLL BACK'}")
    if not ok:
        break
