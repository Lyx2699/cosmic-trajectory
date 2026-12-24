import io
p = '/home/user/work/site/index.html'
s = io.open(p, encoding='utf-8', newline='').read()

a = '<div class="v">v127.16.6 · 本版（Android / PC）</div>'
assert a in s
s = s.replace(a, '<div class="v">v127.16.6（Android / PC）</div>', 1)

new = (
'<div class="timeline"><div class="tl-item"><div class="v">v127.16.6 · 本版（Android / PC）</div><div class="d">'
'<b>逐帧峰值读数「卡住一会儿又恢复」修死</b>：读数冻结的根因是统计通道被单向吞掉——<code>stUpdate()</code> 每次采 64×36 GPU 回读，'
'整段包在外层 <code>try{…}catch(e){}</code> 里，一旦 <code>readRenderTargetPixels</code> 抛错（Android WebView / 移动驱动或换片瞬间的上下文状态），'
'异常被静默吃掉，<code>M.dvPeak</code> 不更新、<code>ST.tStat</code> 不前进，读数就停在上一帧的数值上，直到某次回读「碰巧」成功才跳回真实值'
'——正是「卡一下又恢复」。四层修法：① <b>CPU 采样兜底</b>——新增 <code>stCpuFill()</code>，GPU 回读失败时把当前视频帧 <code>drawImage</code> 进 64×36 画布再 '
'<code>getImageData</code> 拷进同一统计缓冲，峰值永远有当帧数据；② <b>异常不再吞整段</b>——回读失败只记 <code>ST.rdFail</code> 并落到 CPU 通道，'
'连续失败 4 次后暂停 GPU 尝试、每 240 次采样重试一次，恢复后自动回到 GPU 通道（PC 端同口径：失败不永久降级，每 600 次统计重试）；'
'③ <b>过期即补采</b>——统计打点超过 400ms 就把采样计数清零，下一次渲染立刻重采，不等原来「每 3 帧（移动端每 6 帧）」的节流；'
'④ <b>面板/HUD 看门狗</b>——两条刷新路径（主面板 <code>dsGpuPeakSync</code> 的 rAF 自循环、面板底部 <code>dsGpuStatPaint</code>）'
'在读到 <code>statAge&gt;700ms</code> 时直接调 <code>__DS_SRDV.forceStats()</code> 强制补采并重取 state，读数不会再停在一帧上。'
'另把回落系数 0.06→0.16，亮闪过后不再长时间停在近似值上冒充「卡住」。'
'<b>实测（PC · asar 覆盖重启 · CDP 采样 state）</b>：星云片源 <code>setDV(\'pq\')</code> 连采 22 帧 → 峰值 1144→1841nit 全部逐帧不同（20–22 个唯一值）、'
'<code>statAge</code> 最大 131ms；把全部 WebGL 画布的 <code>readPixels</code> 强制抛错后再采 22 帧 → 通道自动切 <code>cpu</code>、'
'峰值 1199→1342nit 仍有 17 个唯一值、<code>statAge</code> 最大 144ms，面板继续走（修复前此处会整段冻结）；恢复回读后按周期重试回到 GPU。'
'双端同源，版本串统一 127.16.6。</div></div>'
)

old_open = '<div class="timeline"><div class="tl-item"><div class="v">v127.16.6（Android / PC）</div>'
assert old_open in s
s = s.replace(old_open, new + old_open, 1)

a2 = '· 冷启动先回首页（仅崩溃重载自动续播）· 星空层 GPU 动态化'
b2 = '· 逐帧峰值读数不再冻结（GPU 回读失败自动走 CPU 采样兜底 + 面板看门狗）· 冷启动先回首页（仅崩溃重载自动续播）· 星空层 GPU 动态化'
s = s.replace(a2, b2, 2)

io.open(p, 'w', encoding='utf-8', newline='').write(s)
print('newentries', s.count('v127.16.6 · 本版'))
