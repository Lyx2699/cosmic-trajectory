import io, re
p = '/home/user/work/site/index.html'
s = io.open(p, encoding='utf-8').read()

# 1) 版本串
s = s.replace('127.16.3', '127.16.4')

# 2) 下载链接与哈希、体积
s = s.replace('https://aka.doubaocdn.com/s/5UnwrDHu87', 'https://aka.doubaocdn.com/s/4Xggh0E8jX')
s = s.replace('https://aka.doubaocdn.com/s/yXsLWNd5s6', 'https://aka.doubaocdn.com/s/EVGDE95Ngi')
s = s.replace('198492b3f7868ab8867c28ff175279944ea62c9a521c466d66db0c80005d6fd1',
              '29f96f2d660559f06ab4b4c032c17701e9c06e612c04cffef79d8d57bff4858f')
s = s.replace('887301e23e9ca722db35a89d9d18d28b6f77892e99bb01084a1d0bf5b577a95e',
              '7bacdc1642b40c46f36dd775f03b9261f28c2bdee05b7dcb31868d1124f3f29d')
s = s.replace('约 381.3 MB', '约 382.0 MB')
s = s.replace('约 119.8 MB', '约 120.1 MB')

# 3) meta 描述补本版能力
s = s.replace('峰值亮度逐帧自动、上限 10000nit（由片源亮度信息决定），不可手调',
              '峰值亮度逐帧实时统计（面板/HUD 每帧刷新，上限 10000nit 由片源亮度信息决定）、逐帧实时色彩重建（每帧色彩由 GPU 按人眼感知推算到高动态真实色），不可手调')

# 4) 新增时间线条目
new_item = ('<div class="tl-item"><div class="v">v127.16.4 · 本版（Android / PC）</div><div class="d">'
 '<b>峰值读数改成真逐帧刷新 + 杜比视界加逐帧实时色彩重建</b>：① <b>读数</b>——旧面板/HUD 的「逐帧 203nit」有两个来源：'
 '一是面板刷新用 <code>setInterval(700/1000ms)</code>，二是 PC 里还留着一条更老的兜底链路 <code>dsGpuPeakStats()</code>（SDR 结构上恒 ≤203nit）。'
 '现在两条都拆掉：面板改为 <code>requestAnimationFrame</code> 自循环、HUD 每 4 帧重绘，读数取当帧统计值，显示「本帧 Nnit（上限 Nnit）· 色彩重建 N% · Nms/帧」；'
 '统计通道改成双通道——优先 GPU 64×36 回读，驱动/WebView 拿不到回读时自动切 CPU 采样，读数不再卡死在 203 常量。'
 '② <b>色彩重建</b>——片元里新增一段以本帧色彩统计驱动的重建：按当帧平均饱和度、冷暖偏移算出强度（低饱和补得多、已饱和收敛），'
 '以 Rec.709 亮度轴为中性轴做保色增益，肤色带收敛（脸不橘）、近黑不加（8bit 色度噪声不放大）、极亮区保色（高光里也留真实色彩），'
 '并叠加当帧白点回正；每帧都重算，不是固定常数。'
 '<b>实测（PC 5060 Laptop · 星云片源 · setDV(\'pq\')）</b>：连续采样 8 帧峰值 1601→1807→1820→1820→1814→1907→1983→2027nit，'
 '面板实时读「本帧 2181nit · 上限 4000nit」，色彩重建强度 0.56–0.72 随帧变化；DV 开/关同帧对比：暗部层次、黑位、构图零损失，无整片提亮、无光晕雾带。'
 '移动端同口径（412×915 无头实测）：峰值 273→357nit 逐帧递增、色彩重建 72%→64%，面板显示「本帧 358nit · 上限 4000nit · 色彩重建 62% · 0.80ms/帧」。'
 '版本串双端统一 127.16.4（HUD、开发者资源库、AI 助手概况串一并更新）。</div></div>')
anchor = '<div class="timeline"><div class="tl-item"><div class="v">v127.16.4 · 本版（Android / PC）</div>'
assert s.count(anchor) == 1
s = s.replace(anchor, '<div class="timeline">' + new_item + '<div class="tl-item"><div class="v">v127.16.3（Android / PC）</div>')
# 旧的 127.16.3 条目不再标「本版」
s = s.replace('v127.16.4 · 本版（Android / PC）</div><div class="d"><b>峰值读数', 'v127.16.4 · 本版（Android / PC）</div><div class="d"><b>峰值读数')

io.open(p, 'w', encoding='utf-8').write(s)
print('site ok', s.count('127.16.4'), s.count('4Xggh0E8jX'), s.count('EVGDE95Ngi'))
