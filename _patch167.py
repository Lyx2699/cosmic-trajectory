import io,sys
p='/home/user/work/site/index.html'
s=io.open(p,encoding='utf-8').read()
orig=s

def rep(old,new,cnt=None):
    global s
    n=s.count(old)
    if n==0:
        print('MISS:',old[:60]); return
    if cnt is not None and n!=cnt:
        print('COUNT MISMATCH %d!=%d:'%(n,cnt),old[:60])
    s=s.replace(old,new)
    print('ok(%d):'%n,old[:50])

# 1 version strings in headers/meta
rep('PC v127.16.6 / Android v127.16.6','PC v127.16.7 / Android v127.16.7')
rep('PC v127.16.6 · Android v127.16.6','PC v127.16.7 · Android v127.16.7')
# 2 links
rep('https://aka.doubaocdn.com/s/vhI5N9njWb','https://aka.doubaocdn.com/s/lLeU2AuE2T')
rep('https://aka.doubaocdn.com/s/VEgGahhexF','https://aka.doubaocdn.com/s/cUM0EFP67p')
# 3 hashes
rep('08442d5deb4c29252f1d4a2c11cf41e4150daf1e74a434b19aa5de0aad016da1','24501466847501a13a427eabced21049273d1987ff2f4c5f3605872e6eec90b3')
rep('6d256c18ca0aeed656d4bd1e3663c5585f1601c7a6d57d91a780a88baac8d6cb','d444cdf9ad5724e6a065da51120062421d470d280b25ebf10fd9226205b09ac1')
# 4 PC ver block head
rep('<div class="ver">v127.16.6 完整包 · 逐帧峰值读数不再冻结',
    '<div class="ver">v127.16.7 完整包 · 峰值上限统一到物理极限 10000nit（不再按片源类型锁 4000nit：普通片源实测峰值本来就落在 1200–2200nit，只有超高光空间、带真实空间极高光的片源才会冲到 4000 以上）· 极高光追加项（极小面积近削波 + 本帧贴白 + 高对比同时成立才触发，大面积过曝与普通亮面不参与）· 逐帧峰值读数不再冻结')
# 5 android ver block head
rep('<div class="ver">Android v127.16.6 · 逐帧峰值读数不再冻结',
    '<div class="ver">Android v127.16.7 · 峰值上限统一到物理极限 10000nit（不再按片源类型锁 4000nit）· 极高光追加项（极小面积近削波 + 本帧贴白 + 高对比才触发）· 逐帧峰值读数不再冻结')
# 6 current version paragraph
rep('<p>当前为 PC v127.16.7 / Android v127.16.7：',
    '<p>当前为 PC v127.16.7 / Android v127.16.7：峰值亮度上限不再按片源类型锁死 4000nit，统一到物理极限 10000nit——普通片源实际峰值本来就只落在几百至两千 nit，只有真正在超高光空间拍摄、带真实空间极高光的片源才会接近 10000nit、')
# 7 download section paragraph wording about cap
rep('峰值逐帧自动分析（上限 10000nit，由片源亮度信息决定）',
    '峰值逐帧自动分析（物理上限 10000nit，不按片源类型锁档：普通片源实测峰值落在 1200–2200nit，超高光空间片源的极高光段才会上到 4000 以上）')
# 8 timeline label + new entry
old_tl='<div class="timeline"><div class="tl-item"><div class="v">v127.16.6 · 本版（Android / PC）</div>'
new_tl=('<div class="timeline"><div class="tl-item"><div class="v">v127.16.7 · 本版（Android / PC）</div><div class="d">'
 '<b>峰值亮度上限不再锁 4000nit，统一到物理极限 10000nit</b>：此前峰值统计段有一行按传递函数分档的硬上限——'
 '<code>capN = (trcN === 16 || trcN === 18) ? 10000 : 4000</code>，SDR / HLG 片源一律被压到 4000nit 天花板，'
 '面板「上限」也固定读 4000。这与真实光无关：普通片源本身就没有那么高的绝对亮度，峰值只会落在几百到两千 nit，'
 '上限存在与否都不会把暗场推亮；真正需要 headroom 的是在超高光空间拍摄、带真实空间极高光的片源（爆闪、日面、金属镜面反射），'
 '这类画面才应该摸到 4000 以上甚至接近 10000nit。现在改成：① <b>上限统一 10000nit</b>（<code>if (!capN) capN = 10000;</code>），'
 '面板「上限」同步显示 10000nit，不再出现 4000 的字样；② <b>新增极高光追加项</b>——在原有按近白面积 / 对比度 / 平均亮度推算的基值之上，'
 '再加一条只在「极小面积近削波（<code>smoothstep(0.0015, 0.0135, 1-A)</code>）+ 本帧最亮档真的贴白（<code>smoothstep(0.90, 1.0, p999)</code> 平方）+ 高对比」同时成立时才抬升的项'
 '（<code>tgt = _base + 6000 * _spec * _spec</code>，最多再加 6000nit），整片过曝的天空、雪地、白墙和普通亮面完全不参与，暗场与中调一分不动；'
 '③ <b>PQ 母版仍走绝对测量</b>——母版带绝对亮度信息时按当帧 p999 的实测 PQ 值取（<code>tgt = _nit * 1.06</code>），这条路本来就能到 4000+ 直至 10000。'
 '<b>实测（PC 5060 Laptop · asar 覆盖重启 · CDP 采样 state，每段连采 10 帧）</b>：'
 '星云段 peak 1767–2159nit / cap 10000；冰川全景 1238–1316nit；超分段 1552–2178nit；杜比视界段 1877–1975nit；'
 '标题画面 501nit 恒定（静帧，读数本就不该跳）；高光测试段 3153–3169nit；宇宙巡游段 1428–3177nit。'
 '所有片源 cap 均为 10000，普通片源仍稳定落在 1200–2200nit，只有高光片段上到 3100+，与「普通片源不会冲到顶、超高光片源才有极高光」的预期一致。'
 '需要说明的口径：SDR / HLG 母版没有绝对亮度信息，这里的 nit 是按当帧高光、对比与面积推算出的可用 headroom，不是测光表读数；PQ 母版才是绝对值实测。双端同源，版本串统一 127.16.7。</div></div>'
 '<div class="tl-item"><div class="v">v127.16.6（Android / PC）</div>')
rep(old_tl,new_tl)
# 9 footer
rep('Deep space cinema v1.3 · PC v127.16.6 / Android v127.16.6 ·','Deep space cinema v1.3 · PC v127.16.7 / Android v127.16.7 ·')

io.open(p,'w',encoding='utf-8').write(s)
print('remaining 127.16.6 count:',s.count('127.16.6'))
print('127.16.7 count:',s.count('127.16.7'))
print('old links left:',s.count('vhI5N9njWb'),s.count('VEgGahhexF'))
