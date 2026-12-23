# -*- coding: utf-8 -*-
import io
p = "/home/user/work/site/index.html"
s = io.open(p, encoding="utf-8").read()
orig = len(s)

PC_NEW = "https://aka.doubaocdn.com/s/LUgWZR6Ic0"
APK_NEW = "https://aka.doubaocdn.com/s/3lBqjBgS2i"
n_pc = s.count("https://aka.doubaocdn.com/s/Y7OAVn18Y9")
n_apk = s.count("https://aka.doubaocdn.com/s/x1BPUtnlKU")
s = s.replace("https://aka.doubaocdn.com/s/Y7OAVn18Y9", PC_NEW)
s = s.replace("https://aka.doubaocdn.com/s/x1BPUtnlKU", APK_NEW)

s = s.replace("fe7b9c99d93ae0b140b823e5cfa13c49a355d2fe425773a78b5820f4005e3a66",
              "15d19fb433445da398cab6c6734e9a8800a5a63cefac978fdaa467f9150b34ed")
s = s.replace("5922bbd0814f5bdca4dde615e7f2bf5b0350080de84e9bcc418ab33a4c333893",
              "7cddce0201b30d889d4c025ffc24c73fd245988fcf2f68b942f7e8693c77ce55")

# PC 卡片版本行
s = s.replace('<div class="ver">v127.14.2 完整包 · 往返首页不丢 DV/超分',
              '<div class="ver">v127.14.5 完整包 · 强光DV 光源拉至屏面峰值 · 首页能力标签对齐本版 · 往返首页不丢 DV/超分', 1)

# 首页标签能力一行（Android 卡）
s = s.replace('Android v127.14.4 · 杜比全景声当帧生效 · 影院底栏单行 · 自动横竖屏',
              'Android v127.14.5 · 强光DV 光源拉至屏面峰值 · 首页能力标签对齐本版 · 杜比全景声当帧生效 · 影院底栏单行 · 自动横竖屏', 1)

# 头部与 meta 版本串
s = s.replace('PC v127.14.2 / Android v127.14.4', 'PC v127.14.5 / Android v127.14.5')
s = s.replace('PC v127.8.0 · Android v127.10.0', 'PC v127.14.5 · Android v127.14.5')
s = s.replace('<p class="note">PC v127.8.0 / Android v127.10.0', '<p class="note">PC v127.14.5 / Android v127.14.5')

NEW_TL = ('<div class="timeline"><div class="tl-item"><div class="v">v127.14.5 · 本版（Android / PC）</div><div class="d">'
 '<b>强光DV「真实光源拉至最高」按人眼感知重做</b>：之前一直推不动亮度，真正的原因不在光源重建本身，而在成片末尾那道色相软膝——'
 '<code>_k0=0.945</code> 的压缩式会把 mx3=1 的像素压到 <b>0.971</b>，整帧峰值永远到不了屏面峰值（实测基线各帧最大值只有 0.839–0.967）。'
 '现在把这道理改成只做单通道保护（<code>_k0=0.985</code>、压缩系数 20→12），并新增峰值驱动：'
 '只有真正贴到本帧白点的像素（太阳、灯、金属高光、火）才被顶到 1.0，判据用帧内相对白点 <code>smoothstep(0.900,0.995,t)</code>，'
 '普通亮面一分不动；同时受逐帧高光覆盖率与自适应收敛约束，满屏大亮面不会整片洗白。'
 '<b>实测</b>（同一片源同一定点帧，幕面区统计）：t=4 峰值 0.963→<b>1.000</b>、t=30 0.963→0.999、t=60 0.967→0.998，'
 '而平均亮度只从 0.181/0.081/0.379 变到 0.187/0.083/0.396，p99 仍≈0（没有整片过曝）；火焰、冰刃、刀刃高光呈"刺眼到没有细节"的观感，暗部与人物面部细节保留，无雾化、无光晕带。'
 '移动端与 PC 同口径。<br><b>首页能力标签对齐本版（双端一致）</b>：旧标签「4D 弧形大屏 / 偏振光 3D / 4K 映射 / 宇宙音轨 / 360° 视角 / 多轴运镜」转为本版真实卖点「双激光杜比视界 / 强光DV 光重建 / 原生GPU 重建 / 无损直通 PCM / 7.1.4 全景声 / 4D 弧形大屏」，'
 '两端文案逐字相同，界面版本串统一 v127.14.5。<br><b>移动端返回首页重进：断点续播彻底稳定</b>：旧实现按固定 700ms 轮询补 seek，'
 '而重新挂载片源时 <code>emptied</code> 会把时间冲回 0，并且软休眠瞬间的 0 秒会被周期快照写回会话——两者叠加就偶发从头播（实测四轮里会挂一轮）。'
 '现在改为事件驱动：目标进度挂 <code>__dsPendingSeek</code>，由 <code>loadedmetadata/canplay/seeked/playing</code> 驱动落点，'
 '只有"确实发过 seek 且已落点"才解除；同时记录最近真实进度 <code>__dsLastGoodPos</code>，任何 <2s 的假进度都不许覆盖它；'
 '换片（片源指纹变化）才清空续播点。实测连续 5 轮往返、以及含全景声连打/横竖屏互转的 4 轮完整验收全部通过（如 66.5s→续 81.9s、67.7s→73.2s），'
 '重进后杜比视界（pq）、双激光、强光DV、超分 4K、7.1.4 全景声全部按原状态恢复，不停播。'
 '<b>PC 端同步检查</b>：PC 同口径往返实测 170s→继续播，DV/强光DV/超分/全景声全部保持，逻辑无需改动，只同步标签与强光DV 峰值口径。'
 '</div></div>')

assert s.count('<div class="timeline">') >= 1
s = s.replace('<div class="timeline">', NEW_TL, 1)

io.open(p, "w", encoding="utf-8", newline="").write(s)
print("links pc/apk:", n_pc, n_apk, "size", orig, "->", len(s))
