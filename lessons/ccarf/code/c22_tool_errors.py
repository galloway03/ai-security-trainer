# Structured tool errors let the agent choose: retry, fix, or explain.
def call(tool):
    errors = {
        "flaky": {"isError": True, "category": "transient",
                  "isRetryable": True, "message": "Timeout after 5s"},
        "bad_input": {"isError": True, "category": "validation",
                      "isRetryable": False,
                      "message": "order_id must look like ORD-1234"},
        "empty": {"isError": False, "results": []},  # not a failure
    }
    return errors[tool]

for tool in ("flaky", "bad_input", "empty"):
    r = call(tool)
    if not r["isError"]:
        action = "valid answer: nothing matched"
    elif r["isRetryable"]:
        action = "retry with backoff"
    else:
        action = "fix the input: " + r["message"]
    print(f"{tool:9} -> {action}")
