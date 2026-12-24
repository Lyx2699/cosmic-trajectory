import io
p = '/home/user/work/site/patch164.py'
s = io.open(p, encoding='utf-8').read()
s = s.replace("""anchor = '<div class="timeline"><div class="tl-item"><div class="v">v127.16.3 · 本版（Android / PC）</div>'""",
              """anchor = '<div class="timeline"><div class="tl-item"><div class="v">v127.16.4 · 本版（Android / PC）</div>'""")
s = s.replace("""s = s.replace(anchor, '<div class="timeline">' + new_item + '<div class="tl-item"><div class="v">v127.16.3（Android / PC）</div>')""",
              """s = s.replace(anchor, '<div class="timeline">' + new_item + '<div class="tl-item"><div class="v">v127.16.3（Android / PC）</div>')""")
io.open(p, 'w', encoding='utf-8').write(s)
print('ok')
