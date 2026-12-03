# Run model-generated code in a separate process with no
# inherited secrets, a CPU limit and a timeout.
import os, resource, signal, subprocess, sys
os.environ["DB_PASSWORD"] = "s3cret"   # lives in the parent only

def limits():
    resource.setrlimit(resource.RLIMIT_CPU, (1, 3))

def run_untrusted(code):
    try:
        r = subprocess.run([sys.executable, "-I", "-c", code],
                           env={}, capture_output=True, text=True,
                           timeout=5, preexec_fn=limits)
    except subprocess.TimeoutExpired:
        return "stopped: wall-clock time limit"
    if r.returncode == -signal.SIGXCPU:
        return "stopped: CPU limit"
    return (r.stdout + r.stderr).strip() or "(no output)"

print(run_untrusted("print(2 + 2)"))
print(run_untrusted(
    "import os; print(os.environ.get('DB_PASSWORD'))"))
print(run_untrusted("while True: pass"))
