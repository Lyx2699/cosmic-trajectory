import io
p = '/home/user/work/site/index.html'
s = io.open(p, encoding='utf-8', newline='').read()
n0 = s
pairs = [
 ('版本串双端统一 127.16.6（HUD、开发者资源库、AI 助手概况串一并更新）',
  '版本串双端统一 127.16.5（HUD、开发者资源库、AI 助手概况串一并更新）'),
 ('两端逐字一致，版本串统一 127.16.6。',
  '两端逐字一致，版本串统一 127.16.5。'),
 ('两端渲染循环里各插一处 <code>tick(performance.now())</code>，版本串统一 127.16.6。',
  '两端渲染循环里各插一处 <code>tick(performance.now())</code>，版本串统一 127.16.5。'),
 ('界面版本串统一 v127.16.6。',
  '界面版本串统一 v127.16.5。'),
 ('<div class="v">v127.16.6（Android / PC）</div>',
  '<div class="v">v127.16.5（Android / PC）</div>'),
]
for a, b in pairs:
    assert a in s, a[:30]
    s = s.replace(a, b)
io.open(p, 'w', encoding='utf-8', newline='').write(s)
print('ok', s != n0, s.count('127.16.6'), s.count('127.16.5'))
