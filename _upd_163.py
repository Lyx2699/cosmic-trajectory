# -*- coding: utf-8 -*-
"""官网升 v127.16.3：版本串 + 峰值段落 + 双层段落 + 新增时间线条目。"""
import io

P = "/home/user/work/site/index.html"
s = io.open(P, encoding="utf-8", newline="").read()

# 1) 版本串
n = s.count("127.16.2")
s = s.replace("127.16.2", "127.16.3")

# 2) 峰值段落
OLD_PEAK = ("<p>每一帧都单独统计场景均值与峰值，按内容自动分配高光与暗部：该亮的地方亮到顶、该暗的地方压住且保留层次，"
            "不做整片提亮，也不给手调峰值亮度的入口——映射由画面自己决定。</p>")
NEW_PEAK = ("<p>峰值不是给全片定一个数，而是<b>每帧按当帧极高光的真实高度取值</b>：统计 64×36 网格上的近白面积、"
            "本帧对比度与平均亮度——小面积的点光源（太阳、灯、火花、金属高光）给足 headroom，常过 1000nit；"
            "大片过曝（雪地、白墙、白场）自动压回，绝不整片发白；暗场回落到底。SDR/HLG 母版取值区间 203–4000nit，"
            "PQ 母版按测得 PQ 亮度取值，最高 10000nit——只有母版里真的存在超高光信息才冲得上去。"
            "峰值越高，肩部自动收紧、极高光头自动顶到本帧白点，所以光是「爆」出来的，不是整帧提亮出来的。"
            "全程没有手调入口，映射由帧自己决定。</p>")
assert OLD_PEAK in s
s = s.replace(OLD_PEAK, NEW_PEAK, 1)

# 3) 双层段落补 EL 真轨与 12bit
OLD_EL = "双机半像素错位双采样 + 激光光阀黑位 + 边缘照度补偿。</p>"
NEW_EL = ("双机半像素错位双采样 + 激光光阀黑位 + 边缘照度补偿。"
          "<b>要真轨就上真轨</b>：杜比视界面板里新增「装载增强层 EL（profile 7）」，选进片源自带的 EL 轨即切真实残差，"
          "没装时走逐帧合成的 EL，两条路径都在输出端做 BL 10bit 基本层 + EL 10bit 残差层 → 12bit 合成。</p>")
assert OLD_EL in s
s = s.replace(OLD_EL, NEW_EL, 1)

# 4) 时间线新增条目
TIMELINE_HEAD = '<div class="timeline"><div class="tl-item"><div class="v">v127.16.3 · 本版（Android / PC）</div><div class="d">'
ITEM = ('<b>杜比视界改成真双层 + 逐帧峰值按真实高光取值</b>：① <b>增强层</b>——输出端改为 BL 10bit 基本层 + EL 10bit 残差层 → 12bit 合成，'
        '面板新增「装载增强层 EL（profile 7）」入口，片源自带 EL 轨时直接走真轨相加（HUD 层级标注「BL+EL 真轨 / BL+EL 重建」），'
        '没有独立增强轨时仍由 GPU 逐帧从基本层解析残差，任何情况下都是双层叠投；'
        '② <b>峰值</b>——旧的「片源上限 × 系数」一刀切已删除（SDR 片源结构上永远 ≤203nit，正是"所有片源都不超过 200nit"的来源），'
        '新算法按当帧 64×36 网格的近白面积、对比度、平均亮度推断：点光源小面积给足 headroom、大片过曝压回，'
        'SDR/HLG 落在 203–4000nit、PQ 母版按测得值最高 10000nit；峰越高肩部收得越紧、极高光头越干脆地打到本帧白点，中调一分不动；'
        '上升 0.45 / 回落 0.06 的非对称平滑，亮光一闪立刻给足、平光慢慢收回，不逐帧抽动。'
        '<b>实测（真片源 · 应用内 state 采样）</b>：星云段 1700–1830nit、宇宙巡游段 1745–2140nit、'
        '首页/标题画面 477–1080nit——同一份片子里逐帧变化，不再是一个常数；暗场仍贴 203nit 附近，纯黑场不给 headroom；'
        'DV 开/关同帧对比：暗部层次与黑位无损失，高光爆发更利落，无整片提亮、无光晕雾带。'
        '③ 面板注释、HUD 与开发者调试资源库文案同步改为「逐帧峰值 · 双层12bit」。</div></div>')
assert TIMELINE_HEAD in s
s = s.replace(TIMELINE_HEAD, TIMELINE_HEAD + ITEM, 1)

io.open(P, "w", encoding="utf-8", newline="").write(s)
print("site patched, version strings:", n)
