# Two views of the same AI training program.
# Numbers are illustrative.
before = {"completion": 0.00, "pasted_secrets": 31,
          "reported_ai_issues": 4, "phish_sim_fail": 0.22}
after = {"completion": 0.97, "pasted_secrets": 12,
         "reported_ai_issues": 19, "phish_sim_fail": 0.11}

print(f"Completion: {after['completion']:.0%} "
      "(shows attendance, not behavior)")
for k in ["pasted_secrets", "reported_ai_issues",
          "phish_sim_fail"]:
    b, a = before[k], after[k]
    change = (a - b) / b
    print(f"{k:<20} {b!s:>5} -> {a!s:>5}  ({change:+.0%})")
