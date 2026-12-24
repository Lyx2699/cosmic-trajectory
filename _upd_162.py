# -*- coding: utf-8 -*-
import io, sys

p = "/home/user/work/site/index.html"
s = io.open(p, encoding="utf-8").read()
orig = s

# 旧历史条目去掉「本版」标记
s = s.replace("v127.16.1 · 本版（Android / PC）", "v127.16.1（Android / PC）")
s = s.replace("127.16.1", "127.16.2")

# 下载卡数值
s = s.replace("3f264f26c49a613c83afce2b269d3e5250523a00f9be4a9655a9860b439e62c2",
              "96fd73434606d42df25c341251d4d20dbe63b947a0c8dcf9a3622d99b2cdbece")
s = s.replace("https://aka.doubaocdn.com/s/oU2BYSm7Tu", "https://aka.doubaocdn.com/s/Ai4acvvVr1")
s = s.replace("39b73cd48f1afb79f605dcb47bc649e68dd882650c758f5e49754c0d905db389",
              "2861c1abbbd3cea8bdec1f34a4a077e8793e79d025226c9bffc8f8176b4828c9")
s = s.replace("https://aka.doubaocdn.com/s/TUU2PKUasf", "https://aka.doubaocdn.com/s/qSvlKiF7Qv")
s = s.replace("APK 安装包 · 约 123.5 MB", "APK 安装包 · 约 119.8 MB")

# 卡片首句补本版改动
s = s.replace('<div class="ver">v127.16.2 完整包 · ', '<div class="ver">v127.16.2 完整包 · 冷启动先回首页（仅崩溃重载自动续播）· ')
s = s.replace('<div class="ver">Android v127.16.2 · ', '<div class="ver">Android v127.16.2 · 冷启动先回首页（仅崩溃重载自动续播）· ')

NEW_ITEM = ('<div class="tl-item"><div class="v">v127.16.2 · 本版（Android / PC）</div><div class="d">'
 '<b>「每次打开都直接跳进影院/导入页，回不到首页」修死，双端同源一份代码</b>：根因是启动链路里两处叠加——'
 '① 启动脚本只要本地存过上次会话快照（<code>ds_active_theater_v1</code>）就给 <code>&lt;html&gt;</code> 加上 '
 '<code>ds-theater-boot</code> 类，而这个类把 <code>#homeScreen</code> 强制 <code>display:none</code>、'
 '<code>#theaterScreen</code> 强制显示；② 启动末尾还有一次无条件的 <code>dsBootRestore()</code>，'
 '读 localStorage / 主进程快照、校验 12 小时有效期后直接 <code>showScreen(\'theater\')</code> 并载回片源与进度。'
 '于是用户没点任何东西，冷启动也永远落在影院里。现在改成：'
 '① 启动脚本只在 URL 带 <code>recover=1</code> 时才加类，其余情况主动移除该类；'
 '② <code>dsBootRestore()</code> 整段包进 <code>recover=1</code> 判断，只有渲染进程崩溃后由主进程带 '
 '<code>?recover=1</code> 重新加载才会自动续播上次片源。'
 '<b>该保留的没动</b>：用户自己从首页点进影院、返回首页再重进的断点续播逻辑原样保留（v127.14.2 的那套事件驱动 seek 未改一行）。'
 '<b>双端同源</b>：PC（Electron）与 Android（WebView）共用同一份 <code>www/index.html</code>，两端逐字一致，版本串统一 127.16.2。'
 '<b>实测</b>：PC 便携包解压后双击 <code>DeepSpaceTheater.exe</code>，在已有上次会话快照的机器上启动，直接落在首页、标题栏版本 v127.16.2，未跳影院；'
 '无头 Chromium 冷启动 <code>&lt;html&gt;</code> 无 <code>ds-theater-boot</code>、<code>#homeScreen</code> 可见、<code>#theaterScreen</code> 带 <code>hidden</code>；'
 '带 <code>?recover=1</code> 打开时该类正常出现（崩溃恢复通道保留）。'
 '移动端 <code>assets/public.bak</code> 里那份旧版 www 备份一并清出包外，不再夹带历史页面。'
 '</div></div>')

anchor = '<div class="timeline">'
i = s.find(anchor)
assert i > 0, "timeline anchor missing"
s = s[:i + len(anchor)] + NEW_ITEM + s[i + len(anchor):]

io.open(p, "w", encoding="utf-8").write(s)
print("changed", len(orig), "->", len(s))
print("127.16.1 left", s.count("127.16.1"), "| 127.16.2", s.count("127.16.2"))
