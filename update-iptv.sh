#!/bin/bash
# 合并多个直播源并统一分类，供 APTV 免费版单订阅使用
# cron: 0 3 * * * /usr/local/bin/update-iptv.sh

OUTPUT="/var/www/iptv/playlist.m3u"
TMP=$(mktemp)
LOG="/var/log/iptv-update.log"

echo "#EXTM3U" > $TMP

fetch() {
    local url=$1
    local result
    result=$(curl -s --max-time 40 "$url" | grep -v "^#EXTM3U")
    if [ -n "$result" ]; then
        echo "$result" >> $TMP
        echo "  OK: $url ($(echo "$result" | grep -c EXTINF) ch)" >> $LOG
    else
        echo "  FAIL: $url" >> $LOG
    fi
}

echo "$(date): start update" >> $LOG

# 中文频道：央视+卫视+地方（每日验活）
fetch "https://raw.githubusercontent.com/vbskycn/iptv/master/tv/iptv4.m3u"

# 港澳台高清 + 咪咕赛事
fetch "https://raw.githubusercontent.com/suxuang/myIPTV/main/ipv4.m3u"

# iptv-org：中国大陆/香港/台湾
fetch "https://iptv-org.github.io/iptv/countries/cn.m3u"
fetch "https://iptv-org.github.io/iptv/countries/hk.m3u"
fetch "https://iptv-org.github.io/iptv/countries/tw.m3u"

# 国际体育（F1、NBA、欧冠等）
fetch "https://iptv-org.github.io/iptv/categories/sports.m3u"

# 归一化分类
python3 /usr/local/bin/normalize-iptv.py $TMP $OUTPUT >> $LOG 2>&1

rm -f $TMP
echo "$(date): done" >> $LOG
echo "---" >> $LOG
