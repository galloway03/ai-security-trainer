# Glob matches names, Grep matches contents, Edit needs a unique match.
import fnmatch

files = {"src/auth.py": "def login(user):\n    check(user)\n",
         "src/util.py": "def check(x):\n    return x\n",
         "tests/test_auth.py": "login('a')\nlogin('b')\n"}

print("Glob src/*.py:", fnmatch.filter(files, "src/*.py"))
print("Grep 'login(':", [f for f, t in files.items() if "login(" in t])

def edit(path, old, new):
    n = files[path].count(old)
    if n != 1:
        return f"error: {n} matches for {old!r}; add context"
    files[path] = files[path].replace(old, new)
    return "edited"
print(edit("tests/test_auth.py", "login(", "sign_in("))
print(edit("tests/test_auth.py", "login('b')", "sign_in('b')"))
