# Why stop_reason, not the reply's wording, should end the loop.
# Each turn is (stop_reason, text). Turn 1 sounds finished but
# still asks for a tool.
turns = [
    ("tool_use", "Done checking the order. Now I'll look up the refund."),
    ("tool_use", ""),
    ("end_turn", "Your refund of $40 was issued."),
]

def stop_on_words(turns):            # anti-pattern
    for n, (_, text) in enumerate(turns, 1):
        if "done" in text.lower():
            return n

def stop_on_reason(turns):           # what the API tells you
    for n, (reason, _) in enumerate(turns, 1):
        if reason != "tool_use":     # end_turn, max_tokens, refusal...
            return n, reason

print("Stops on wording at turn", stop_on_words(turns),
      "- the refund never happens")
print("Stops on stop_reason at turn %d (%s)" % stop_on_reason(turns))
