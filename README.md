# tv-duoduoyu

自托管 IPTV 订阅服务，运行在新加坡 VPS，供 APTV（Apple TV）使用。

## 订阅地址

```
https://tv.duoduoyu.com/playlist.m3u
```

## 架构

- **服务器**：新加坡 VPS，Ubuntu 24.04，43.134.90.177
- **Web 服务**：Caddy（自动 HTTPS）
- **直播源**：[iptv-org/iptv](https://github.com/iptv-org/iptv)，每天自动更新
- **当前频道**：中国大陆 + 香港 + 台湾

## 文件说明

| 文件 | 说明 |
|------|------|
| `update-iptv.sh` | 拉取并合并直播源脚本，部署到 `/usr/local/bin/` |
| `Caddyfile` | Caddy 站点配置片段，追加到 `/etc/caddy/Caddyfile` |

## 部署

```bash
# 1. 上传脚本
scp update-iptv.sh root@43.134.90.177:/usr/local/bin/
ssh root@43.134.90.177 chmod +x /usr/local/bin/update-iptv.sh

# 2. 追加 Caddy 配置
cat Caddyfile >> /etc/caddy/Caddyfile
systemctl reload caddy

# 3. 添加 cron（每天凌晨 3 点新加坡时间）
(crontab -l; echo "0 3 * * * /usr/local/bin/update-iptv.sh") | crontab -

# 4. 立即运行一次
/usr/local/bin/update-iptv.sh
```

## 更新日志

查看服务器上的 `/var/log/iptv-update.log`

## 扩展频道

在 `update-iptv.sh` 中添加更多 iptv-org 地址，例如：

```bash
"https://iptv-org.github.io/iptv/countries/jp.m3u"   # 日本
"https://iptv-org.github.io/iptv/countries/kr.m3u"   # 韩国
"https://iptv-org.github.io/iptv/categories/sports.m3u"  # 体育
```
