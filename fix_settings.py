#!/usr/bin/env python3
import re

with open('c:\\Users\\ADMIN\\Desktop\\CLIENT WORKS\\PONZI\\templates\\dashboard\\settings.html', 'r', encoding='utf8') as f:
    content = f.read()

# Remove the NGN option line (the entire <option> block for NGN)
# Pattern matches: <option value="NGN" ...>₦ — Naira (NGN)</option>
content = re.sub(r'<option value="NGN"[^>]*>₦ — Naira \(NGN\)</option>', '', content)

# Also clean up any double remnants - remove extra "selected" checks if NGN was the only option
# and make sure the select tag is properly closed

with open('c:\\Users\\ADMIN\\Desktop\\CLIENT WORKS\\PONZI\\templates\\dashboard\\settings.html', 'w', encoding='utf8') as f:
    f.write(content)

print("Done fixing settings.html")