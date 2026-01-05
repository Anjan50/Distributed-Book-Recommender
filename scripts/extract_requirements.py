import re

with open('requirements.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Extract package names and versions
pattern = r'<span class="pl-en">([^<]+)</span><span class="pl-k">==</span><span class="pl-c1">([^<]+)</span>'
matches = re.findall(pattern, html)

# Write to requirements.txt
with open('requirements.txt', 'w') as f:
    for pkg, ver in matches:
        f.write(f'{pkg}=={ver}\n')

print(f'Extracted {len(matches)} packages to requirements.txt')

