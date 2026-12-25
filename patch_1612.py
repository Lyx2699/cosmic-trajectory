import io, re
p = '/home/user/work/site/index.html'
s = io.open(p, encoding='utf-8', newline='').read()

# 1) 版本串统一升到 16.12
s = s.replace('127.16.11', '127.16.12')

# 2) 下载链与会话
s = s.replace('https://aka.doubaocdn.com/s/9mJUbedVet', 'https://aka.doubaocdn.com/s/uhXDFqNAeF')
s = s.replace('https://aka.doubaocdn.com/s/tiqVzzm4AO', 'https://aka.doubaocdn.com/s/YaVeSEWXCH')

# 3) SHA
s = s.replace('F1C4C811EB02BA608A145188E0435597FC983F2E7267384168EAA26DA5DECC1C',
              '01D5B3AD878C461F77C60C51433FBB20BE91E4065310204DDC97C0AF2149A661')
s = s.replace('1944119ca344818c9aa9e9297fe9aacbc3cdde18b99564c4bee74d03ed840826',
              '4796fec50d5f8ba47535bbdd7aa87c3e0e809b3b5147b420652b3d6a1217f3d4')

# 4) PC 本版说明
pc_new = ('<div class="ver">v127.16.12 修掉「切了独显，面板还显示核显」：GPU 选择本来就由 Windows 每应用图形首选项在'
          '<b>进程启动时</b>才落卡，旧版改完设置只写注册表、面板照旧读整个进程的实际适配器，也不提示，看起来就像没生效。'
          '现在面板同时给两组读数——「实际渲染卡」与「已选择的卡」，两者不是同一张就直说「已选择 X，当前进程仍跑在 Y —— GPU 选择在进程启动时才落卡」，'
          '并给一键「立即重启生效」（app.relaunch，启动参数原样带回）。实测闭环：核显运行中切独显 → 面板立即提示、注册表写成 '
          '<code>GpuPreference=2;</code> → 点重启 → 实际渲染卡变 NVIDIA RTX 5060；反向切核显同理回到 AMD Radeon 780M。'
          '双显卡联合也不再写「帧率提升」这种空话：同一片源 8K 逐帧重建实测独显 <b>63.0 fps</b> / 核显 <b>29.8 fps</b>（差 2.1 倍），'
          '联合开 63.0 fps / 关 59.3 fps——真正的帧率差距来自「落哪张卡」，不是联合开关。Chromium 只有一条 WebGL 上下文、一个 GPU 进程，'
          '同一帧无法由两张卡分片渲染，跨卡分担逐帧渲染需要原生多适配器后端；面板与官网按此如实表述，不做得不到的承诺。'
          '下面是上一版 v127.16.11 的实测记录：v127.16.11 修掉一个会「导入片源后画面不动')
assert '<div class="ver">v127.16.12 修掉一个会「导入片源后画面不动' in s
s = s.replace('<div class="ver">v127.16.12 修掉一个会「导入片源后画面不动', pc_new, 1)

# 5) Android 本版说明
and_new = ('<div class="ver">与 PC 同口径：双显卡联合的说明不再承诺「两张卡分片渲染同一帧」，'
           '改成主链钉主卡 + 关闭后台渲染节流 + 呈现交系统混合图形链路，并附 PC 端同一片源的实测帧率（独显 63.0 / 核显 29.8 fps）；'
           '单卡机型开关仍按规则置灰。其余同上一版 v127.16.11：开超分不再「只有声音没有画面」')
anchor_and = 'Android v127.16.12 · 开超分不再「只有声音没有画面」'
assert anchor_and in s, 'android ver anchor'
s = s.replace(anchor_and, 'Android ' + and_new[len('<div class="ver">'):], 1)

# 6) 首屏 note 承接句
old_note = ('<p class="note">PC v127.16.12 / Android v127.16.12 采用与 PC 完全相同的探针修复（单例上下文 + 读取主渲染器卡名 + 自动播放点击兜底），'
            '并在手机尺寸下实测')
new_note = ('<p class="note">PC v127.16.12 / Android v127.16.12 把「换了显卡设置却没反应」讲清楚并修掉：面板并列显示实际渲染卡与已选择的卡，'
            '不一致时直接提示并给一键重启；双显卡联合改为如实口径（主链钉卡 + 呈现交系统链路），附本机 8K 重建实测 独显 63.0 / 核显 29.8 fps。'
            '上一版 v127.16.11 的双端探针修复（单例上下文 + 读取主渲染器卡名 + 自动播放点击兜底）保持不变，')
assert old_note in s, 'note anchor'
s = s.replace(old_note, new_note, 1)

io.open(p, 'w', encoding='utf-8', newline='').write(s)
print('site patched, 16.12 count =', s.count('127.16.12'))
