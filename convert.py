import re
import urllib.request

with open('input.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace css / js with CDN or absolute paths
content = content.replace('/docs/5.3/', 'https://getbootstrap.com/docs/5.3/')

# Specifically, we can use jsdelivr for the main bootstrap files for reliability, but getbootstrap is fine too since it's an example sheet. Let's just use getbootstrap for everything since it has it all.

try:
    req = urllib.request.Request('https://getbootstrap.com/docs/5.3/examples/blog/blog.css', headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req) as response:
        blog_css = response.read().decode('utf-8')
except Exception as e:
    blog_css = "/* Failed to fetch blog css */"

# Embed blog_css
content = content.replace('<link href="blog.css" rel="stylesheet">', f'<style>{blog_css}</style>')

# Replace names with user name
name = "Yuan Jasper Rodriguez"
handle = "@YuanJasperRodriguez"

content = content.replace('Mark Otto, Jacob Thornton', name)
content = content.replace('Mark Otto', name)
content = content.replace('Jacob Thornton', name)
content = content.replace('>Mark<', f'>{name}<')
content = content.replace('>Jacob<', f'>{name}<')
content = content.replace('>Chris<', f'>{name}<')
content = content.replace('@mdo', handle)

# Because there is a line `<meta name="author" content="... Bootstrap contributors">` it gets replaced.

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Conversion complete.")
