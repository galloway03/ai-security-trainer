# Progressive disclosure: only each skill's name and description load
# at start; the full SKILL.md loads when a request matches.
skills = {
 "pdf-forms": "---\nname: pdf-forms\ndescription: Fill PDF forms\n---\n"
              "Step 1: read fields...\n" + "detail line\n" * 40,
 "brand-deck": "---\nname: brand-deck\ndescription: Style slides in "
               "our brand\n---\nUse colors...\n" + "detail line\n" * 60,
}
def meta(text):
    head = text.split("---")[1]
    return dict(line.split(": ", 1) for line in head.strip().split("\n"))

startup = {n: meta(t)["description"] for n, t in skills.items()}
print("loaded at start:")
for n, d in startup.items():
    print(f"  {n}: {d}")
request = "please fill this PDF form"
for name, desc in startup.items():
    if "pdf" in request.lower() and "PDF" in desc:
        print(f"matched {name}: now load {len(skills[name])} chars")
