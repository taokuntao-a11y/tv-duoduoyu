#!/bin/bash
# 每天凌晨 3 点（新加坡时间）由 cron 自动执行
# 从 iptv-org/iptv 拉取 CN + HK + TW 频道，合并写入 playlist.m3u
#
# 部署路径：/usr/local/bin/update-iptv.sh
# cron：0 3 * * * /usr/local/bin/update-iptv.sh

OUTPUT="/var/www/iptv/playlist.m3u"
TMP=$(mktemp)

echo "#EXTM3U" > $TMP

for url in \
  "https://iptv-org.github.io/iptv/countries/cn.m3u" \
  "https://iptv-org.github.io/iptv/countries/hk.m3u" \
  "https://iptv-org.github.io/iptv/countries/tw.m3u"; do
    curl -s --max-time 30 "$url" | grep -v "^#EXTM3U" >> $TMP
done

mv $TMP $OUTPUT
echo "$(date): updated $(grep -c EXTINF $OUTPUT) channels" >> /var/log/iptv-update.log
