# A circuit breaker trips after repeated failures and sends
# traffic to a fallback. A person resets it after review.
class Breaker:
    def __init__(self, limit=3):
        self.limit, self.fails, self.open = limit, 0, False
    def call(self, model, fallback, request):
        if self.open:
            return fallback(request)
        try:
            result = model(request)
            self.fails = 0
            return result
        except RuntimeError:
            self.fails += 1
            if self.fails >= self.limit:
                self.open = True
            return fallback(request)

def broken_model(req):
    raise RuntimeError("provider timeout")
def manual_queue(req):
    return f"queued for staff: {req}"

b = Breaker()
for i in range(1, 6):
    out = b.call(broken_model, manual_queue, f"claim-{i}")
    print(f"request {i}: {out:<28} breaker open: {b.open}")
