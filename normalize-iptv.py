#!/usr/bin/env python3
import re, sys

GROUP_MAP = {
    "央视高清":   "📺 央视频道",
    "咪咕央视":   "📺 央视频道",
    "央视频道":   "📺 央视频道",
    "直播中国":   "📺 央视频道",
    "卫视频道":   "📡 卫视频道",
    "地方频道":   "🏙️ 地方频道",
    "移动IPTV":   "🏙️ 地方频道",
    "港澳台频道": "🇭🇰 港澳台",
    "港澳代理":   "🇭🇰 港澳台",
    "埋堆堆频道": "🇭🇰 港澳台",
    "Sports":     "⚽ 体育频道",
    "咪咕赛事":   "⚽ 体育频道",
    "解说频道":   "⚽ 体育频道",
    "国际频道":   "🌍 国际频道",
    "News":       "🌍 国际频道",
    "General":    "🌍 国际频道",
    "电影频道":   "🎬 影视娱乐",
    "电视剧频道": "🎬 影视娱乐",
    "NewTV频道":  "🎬 影视娱乐",
    "虎牙影视":   "🎬 影视娱乐",
    "数字频道":   "🎬 影视娱乐",
    "纪录频道":   "📷 纪录频道",
    "儿童频道":   "👧 少儿频道",
    "动画频道":   "👧 少儿频道",
    "音乐频道":   "🎵 音乐频道",
    "春晚频道":   None,
    "备用频道":   None,
    "Undefined":  None,
    "更新时间":   None,
}

LOCAL_PATTERN = re.compile(r"[☘️🔴🌸🌺]")

src, dst = sys.argv[1], sys.argv[2]

with open(src, "r", errors="ignore") as f:
    lines = f.readlines()

out = ["#EXTM3U\n"]
i = 0
while i < len(lines):
    line = lines[i]
    if line.startswith("#EXTINF"):
        m = re.search(r'group-title="([^"]*)"', line)
        if m:
            orig = m.group(1).strip()
            if orig in GROUP_MAP:
                new_group = GROUP_MAP[orig]
            elif LOCAL_PATTERN.search(orig):
                new_group = "🏙️ 地方频道"
            else:
                new_group = orig
            if new_group is None:
                i += 2
                continue
            line = re.sub(r'group-title="[^"]*"', f'group-title="{new_group}"', line)
        out.append(line)
        i += 1
        if i < len(lines):
            out.append(lines[i])
    i += 1

with open(dst, "w") as f:
    f.writelines(out)

total = sum(1 for l in out if l.startswith("#EXTINF"))
groups = {}
for l in out:
    m = re.search(r'group-title="([^"]*)"', l)
    if m:
        g = m.group(1)
        groups[g] = groups.get(g, 0) + 1

print(f"total channels: {total}")
for g, c in sorted(groups.items(), key=lambda x: -x[1]):
    print(f"  {g}: {c}")
