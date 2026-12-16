import re
import urllib.request

# 1. get a joke
req = urllib.request.Request(
    "https://icanhazdadjoke.com/",
    headers={
        "Accept": "text/plain",
        "User-Agent": "readme-bot (github.com/NatchathraNagaraj/readme-bot)",
    },
)
joke = urllib.request.urlopen(req).read().decode().strip()

# 2. put it between the markers
with open("README.md") as f:
    readme = f.read()

new = re.sub(
    r"(<!-- JOKE:START -->).*?(<!-- JOKE:END -->)",
    lambda m: f"{m.group(1)}\n{joke}\n{m.group(2)}",
    readme,
    flags=re.DOTALL,
)

with open("README.md", "w") as f:
    f.write(new)

print("README updated with:", joke)