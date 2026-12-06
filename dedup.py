import asyncio
import aiohttp
import base64
import json
import re
from urllib.parse import urlparse, parse_qs

# ========== 120+ 精选高频真实源 ==========
SOURCES = [
    # ---- MatinGhanbari (大池子) ----
    "https://raw.githubusercontent.com/MatinGhanbari/v2ray-configs/main/subscriptions/v2ray/all_sub.txt",
    "https://raw.githubusercontent.com/MatinGhanbari/v2ray-configs/main/subscriptions/v2ray/super-sub.txt",
    "https://raw.githubusercontent.com/MatinGhanbari/v2ray-configs/main/subscriptions/v2ray/separate/0.txt",
    "https://raw.githubusercontent.com/MatinGhanbari/v2ray-configs/main/subscriptions/v2ray/separate/1.txt",
    "https://raw.githubusercontent.com/MatinGhanbari/v2ray-configs/main/subscriptions/v2ray/separate/2.txt",
    "https://raw.githubusercontent.com/MatinGhanbari/v2ray-configs/main/subscriptions/v2ray/separate/3.txt",

    # ---- barry-far (高可用池) ----
    "https://raw.githubusercontent.com/barry-far/V2ray-Configs/main/All_Configs_Sub.txt",
    "https://raw.githubusercontent.com/barry-far/V2ray-Configs/main/Splitted-By-Protocol/vless.txt",
    "https://raw.githubusercontent.com/barry-far/V2ray-Configs/main/Splitted-By-Protocol/vmess.txt",
    "https://raw.githubusercontent.com/barry-far/V2ray-Configs/main/Splitted-By-Protocol/trojan.txt",
    "https://raw.githubusercontent.com/barry-far/V2ray-Configs/main/Splitted-By-Protocol/ss.txt",

    # ---- Mahdibland (聚合器之王) ----
    "https://raw.githubusercontent.com/mahdibland/V2RayAggregator/master/Eternity",
    "https://raw.githubusercontent.com/mahdibland/V2RayAggregator/master/sub/sub_merge.txt",
    "https://raw.githubusercontent.com/mahdibland/V2RayAggregator/master/sub/splitted/vmess.txt",
    "https://raw.githubusercontent.com/mahdibland/V2RayAggregator/master/sub/splitted/vless.txt",
    "https://raw.githubusercontent.com/mahdibland/V2RayAggregator/master/sub/splitted/trojan.txt",
    "https://raw.githubusercontent.com/mahdibland/V2RayAggregator/master/sub/splitted/ss.txt",

    # ---- Epodonios (全协议) ----
    "https://raw.githubusercontent.com/Epodonios/v2ray-configs/main/All_Configs_Sub.txt",
    "https://raw.githubusercontent.com/Epodonios/v2ray-configs/main/Splitted-By-Protocol/vless.txt",
    "https://raw.githubusercontent.com/Epodonios/v2ray-configs/main/Splitted-By-Protocol/vmess.txt",
    "https://raw.githubusercontent.com/Epodonios/v2ray-configs/main/Splitted-By-Protocol/trojan.txt",

    # ---- 0xRadikal (验证池) ----
    "https://raw.githubusercontent.com/0xRadikal/Free-v2ray-Configs/main/verified/configs_base64.txt",
    "https://raw.githubusercontent.com/0xRadikal/Free-v2ray-Configs/main/All_Configs_Sub.txt",
    "https://raw.githubusercontent.com/0xRadikal/Free-v2ray-Configs/main/Splitted-By-Protocol/vless.txt",
    "https://raw.githubusercontent.com/0xRadikal/Free-v2ray-Configs/main/Splitted-By-Protocol/vmess.txt",
    "https://raw.githubusercontent.com/0xRadikal/Free-v2ray-Configs/main/Splitted-By-Protocol/trojan.txt",

    # ---- SoliSpirit ----
    "https://raw.githubusercontent.com/SoliSpirit/v2ray-configs/refs/heads/main/Protocols/vless.txt",
    "https://raw.githubusercontent.com/SoliSpirit/v2ray-configs/refs/heads/main/Protocols/trojan.txt",
    "https://raw.githubusercontent.com/SoliSpirit/v2ray-configs/refs/heads/main/Protocols/vmess.txt",
    "https://raw.githubusercontent.com/SoliSpirit/v2ray-configs/refs/heads/main/Protocols/ss.txt",

    # ---- roosterkid (高频) ----
    "https://raw.githubusercontent.com/roosterkid/openproxylist/refs/heads/main/V2RAY_RAW.txt",
    "https://raw.githubusercontent.com/roosterkid/openproxylist/refs/heads/main/V2RAY_BASE64.txt",
    "https://raw.githubusercontent.com/roosterkid/openproxylist/refs/heads/main/SS_RAW.txt",
    "https://raw.githubusercontent.com/roosterkid/openproxylist/refs/heads/main/TROJAN_RAW.txt",
    "https://raw.githubusercontent.com/roosterkid/openproxylist/refs/heads/main/VLESS_RAW.txt",

    # ---- Barabama ----
    "https://raw.githubusercontent.com/Barabama/FreeNodes/main/nodes/nodev2ray.txt",
    "https://raw.githubusercontent.com/Barabama/FreeNodes/main/nodes/nodefree.txt",
    "https://raw.githubusercontent.com/Barabama/FreeNodes/main/nodes/v2rayshare.txt",
    "https://raw.githubusercontent.com/Barabama/FreeNodes/main/nodes/wenode.txt",
    "https://raw.githubusercontent.com/Barabama/FreeNodes/main/nodes/cloudflare.txt",

    # ---- soroushmirzaei (TG收集) ----
    "https://raw.githubusercontent.com/soroushmirzaei/telegram-configs-collector/main/protocols/vless",
    "https://raw.githubusercontent.com/soroushmirzaei/telegram-configs-collector/main/protocols/vmess",
    "https://raw.githubusercontent.com/soroushmirzaei/telegram-configs-collector/main/protocols/trojan",
    "https://raw.githubusercontent.com/soroushmirzaei/telegram-configs-collector/main/protocols/ss",
    "https://raw.githubusercontent.com/soroushmirzaei/telegram-configs-collector/main/protocols/hysteria",
    "https://raw.githubusercontent.com/soroushmirzaei/telegram-configs-collector/main/splitted/mixed",

    # ---- Kwinshadow ----
    "https://raw.githubusercontent.com/Kwinshadow/TelegramV2rayCollector/main/sublinks/mix.txt",
    "https://raw.githubusercontent.com/Kwinshadow/TelegramV2rayCollector/main/sublinks/vless.txt",
    "https://raw.githubusercontent.com/Kwinshadow/TelegramV2rayCollector/main/sublinks/vmess.txt",
    "https://raw.githubusercontent.com/Kwinshadow/TelegramV2rayCollector/main/sublinks/trojan.txt",
    "https://raw.githubusercontent.com/Kwinshadow/TelegramV2rayCollector/main/sublinks/ss.txt",

    # ---- yebekhe ----
    "https://raw.githubusercontent.com/yebekhe/TelegramV2rayCollector/main/sub/mix",
    "https://raw.githubusercontent.com/yebekhe/TelegramV2rayCollector/main/sub/vless",
    "https://raw.githubusercontent.com/yebekhe/TelegramV2rayCollector/main/sub/vmess",
    "https://raw.githubusercontent.com/yebekhe/TelegramV2rayCollector/main/sub/trojan",
    "https://raw.githubusercontent.com/yebekhe/TelegramV2rayCollector/main/sub/ss",

    # ---- Leon406 ----
    "https://raw.githubusercontent.com/Leon406/SubCrawler/main/sub/share/all.txt",
    "https://raw.githubusercontent.com/Leon406/SubCrawler/main/sub/share/vless.txt",
    "https://raw.githubusercontent.com/Leon406/SubCrawler/main/sub/share/vmess.txt",
    "https://raw.githubusercontent.com/Leon406/SubCrawler/main/sub/share/trojan.txt",

    # ---- 伊朗社区大池 ----
    "https://raw.githubusercontent.com/darknessm427/IranConfigCollector/main/V2.txt",
    "https://raw.githubusercontent.com/darknessm427/IranConfigCollector/main/bulk/vless_iran.txt",
    "https://raw.githubusercontent.com/darknessm427/IranConfigCollector/main/bulk/vmess_iran.txt",
    "https://raw.githubusercontent.com/darknessm427/IranConfigCollector/main/bulk/trojan_iran.txt",
    "https://raw.githubusercontent.com/SamanGho/v2ray_collector/main/v2tel_links1.txt",
    "https://raw.githubusercontent.com/SamanGho/v2ray_collector/main/v2tel_links2.txt",
    "https://raw.githubusercontent.com/SamanGho/v2ray_collector/main/v2tel_links3.txt",
    "https://raw.githubusercontent.com/SamanGho/v2ray_collector/main/v2tel_links4.txt",
    "https://raw.githubusercontent.com/SamanGho/v2ray_collector/main/v2tel_links5.txt",

    # ---- Surfboardv2ray ----
    "https://raw.githubusercontent.com/Surfboardv2ray/TGParse/main/python/vless",
    "https://raw.githubusercontent.com/Surfboardv2ray/TGParse/main/python/vmess",
    "https://raw.githubusercontent.com/Surfboardv2ray/TGParse/main/python/trojan",
    "https://raw.githubusercontent.com/Surfboardv2ray/TGParse/main/python/ss",

    # ---- mheidari98 ----
    "https://raw.githubusercontent.com/mheidari98/.proxy/main/all",
    "https://raw.githubusercontent.com/mheidari98/.proxy/main/vless",
    "https://raw.githubusercontent.com/mheidari98/.proxy/main/vmess",
    "https://raw.githubusercontent.com/mheidari98/.proxy/main/trojan",

    # ---- 其他老牌高频源 ----
    "https://raw.githubusercontent.com/ermaozi/get_subscribe/main/subscribe/v2ray.txt",
    "https://raw.githubusercontent.com/ermaozi/get_subscribe/main/subscribe/clash.yml",
    "https://raw.githubusercontent.com/Pawdroid/Free-servers/main/sub",
    "https://raw.githubusercontent.com/mfuu/v2ray/master/v2ray",
    "https://raw.githubusercontent.com/mfuu/v2ray/master/clash.yaml",
    "https://raw.githubusercontent.com/peasoft/NoMoreWalls/master/list.txt",
    "https://raw.githubusercontent.com/peasoft/NoMoreWalls/master/list.yml",
    "https://raw.githubusercontent.com/ssrsub/ssr/master/v2ray",
    "https://raw.githubusercontent.com/ssrsub/ssr/master/ss-sub",
    "https://raw.githubusercontent.com/ssrsub/ssr/master/trojan",
    "https://raw.githubusercontent.com/ssrsub/ssr/master/vmess",
    "https://raw.githubusercontent.com/yorkLiu/FreeV2RayNode/main/v2ray.txt",
    "https://raw.githubusercontent.com/aiboboxx/v2rayfree/main/v2",
    "https://raw.githubusercontent.com/xiaoji235/airport-free/main/v2ray/v2rayshare.txt",
    "https://raw.githubusercontent.com/freefq/free/master/v2",
    "https://raw.githubusercontent.com/ripaojiedian/freenode/main/sub",
    "https://raw.githubusercontent.com/ripaojiedian/freenode/main/clash",
    "https://raw.githubusercontent.com/anaer/Sub/main/clash.yaml",
    "https://raw.githubusercontent.com/PuddinCat/BestClash/refs/heads/main/proxies.yaml",
    "https://raw.githubusercontent.com/acymz/AutoVPN/main/data/V2.txt",
    
    # ---- vveg26 ----
    "https://raw.githubusercontent.com/vveg26/get_proxy/main/dist/v2ray.config.txt",
    "https://raw.githubusercontent.com/vveg26/get_proxy/main/dist/Clash.config.yaml",

    # ---- MrPooyaX ----
    "https://raw.githubusercontent.com/MrPooyaX/SansorchiFucker/main/data.txt",
    "https://raw.githubusercontent.com/MrPooyaX/VpnsFucking/main/Reality.txt",
    "https://raw.githubusercontent.com/MrPooyaX/VpnsFucking/main/ShadowSocks.txt",
    "https://raw.githubusercontent.com/MrPooyaX/VpnsFucking/main/Trojan.txt",
    "https://raw.githubusercontent.com/MrPooyaX/VpnsFucking/main/Vless.txt",
    "https://raw.githubusercontent.com/MrPooyaX/VpnsFucking/main/Vmess.txt",

    # ---- miladtahanian ----
    "https://raw.githubusercontent.com/miladtahanian/V2RayCFGDumper/main/config.txt",
    "https://raw.githubusercontent.com/miladtahanian/V2RayCFGDumper/main/mix.txt",

    # ---- CDN / JSDelivr 加速镜像源 ----
    "https://fastly.jsdelivr.net/gh/ALIILAPRO/v2rayng-config@master/sub.txt",
    "https://fastly.jsdelivr.net/gh/mfuu/v2ray@master/v2ray",
    "https://fastly.jsdelivr.net/gh/Pawdroid/Free-servers@main/sub",
    "https://fastly.jsdelivr.net/gh/ermaozi/get_subscribe@main/subscribe/v2ray.txt",
    "https://fastly.jsdelivr.net/gh/peasoft/NoMoreWalls@master/list.txt",
    "https://fastly.jsdelivr.net/gh/mahdibland/V2RayAggregator@master/Eternity",
    "https://fastly.jsdelivr.net/gh/MatinGhanbari/v2ray-configs@main/subscriptions/v2ray/all_sub.txt",
    "https://fastly.jsdelivr.net/gh/barry-far/V2ray-Configs@main/All_Configs_Sub.txt",
]
# ==========================================

UUID_RE = re.compile(
    r'[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}'
)

def normalize_host(host):
    if not host:
        return ""
    return host.strip().lower().rstrip(".")

def build_fingerprint(link):
    """
    基于底层连接参数生成指纹：协议 + 主机 + 端口 + 凭证 + 关键传输参数。
    名称、备注完全不参与去重。
    """
    try:
        parsed = urlparse(link)
        proto = parsed.scheme.lower()

        if proto == "vmess":
            raw = link[8:]
            padding = "=" * (-len(raw) % 4)
            data = json.loads(base64.b64decode(raw + padding))
            host = normalize_host(str(data.get("add", "")))
            port = int(data.get("port", 0))
            cred = str(data.get("id", "")).strip().lower()
            if not host or not port or not cred:
                return None
            extra = ""
            for key in ("net", "tls", "host", "path", "sni"):
                val = str(data.get(key, "")).strip().lower()
                if val:
                    extra += f"|{key}={val}"
            return f"vmess|{host}|{port}|{cred}{extra}"

        host = normalize_host(parsed.hostname or "")
        port = parsed.port
        if not host or not port:
            return None

        cred = ""
        if parsed.username:
            cred = parsed.username.strip().lower()

        qs = parse_qs(parsed.query)
        if not cred:
            for key in ("password", "uuid", "auth", "id"):
                if key in qs and qs[key]:
                    cred = qs[key][0].strip().lower()
                    break

        if not cred:
            m = UUID_RE.search(link)
            if m:
                cred = m.group(0).lower()

        extra = ""
        for key in ("security", "type", "sni", "host", "path", "serviceName"):
            if key in qs and qs[key]:
                extra += f"|{key}={qs[key][0].strip().lower()}"

        return f"{proto}|{host}|{port}|{cred}{extra}"
    except Exception:
        return None

def decode_if_base64(text):
    text = text.strip()
    if re.fullmatch(r'[A-Za-z0-9+/=\s]+', text) and len(text) > 200:
        try:
            padding = "=" * (-len(text.replace("\n", "")) % 4)
            decoded = base64.b64decode(
                text.replace("\n", "") + padding
            ).decode("utf-8", errors="ignore")
            if "://" in decoded:
                return decoded
        except Exception:
            pass
    return text

async def fetch_source(session, url, sem):
    """极速拉取：3秒硬超时，静默处理异常"""
    async with sem:
        try:
            timeout = aiohttp.ClientTimeout(total=3, connect=2)
            async with session.get(url, timeout=timeout) as resp:
                if resp.status != 200:
                    return []
                text = await resp.text()
                text = decode_if_base64(text)
                links = [line.strip() for line in text.splitlines() if "://" in line]
                if links:
                    print(f"[OK] {len(links)} nodes ← {url[:60]}...")
                return links
        except Exception:
            return []

async def main():
    print(f"[*] 启动精选源矩阵，共 {len(SOURCES)} 个有效源")
    
    # 限制并发为 200
    sem = asyncio.Semaphore(200)
    connector = aiohttp.TCPConnector(limit=0, ttl_dns_cache=300)
    
    async with aiohttp.ClientSession(connector=connector) as session:
        tasks = [fetch_source(session, u, sem) for u in SOURCES]
        results = await asyncio.gather(*tasks)

    all_links = []
    for lst in results:
        all_links.extend(lst)

    print(f"\n[*] 原始节点抓取完毕，总计: {len(all_links)}")

    seen = set()
    unique = []
    for link in all_links:
        fp = build_fingerprint(link)
        if fp and fp not in seen:
            seen.add(fp)
            unique.append(link)

    print(f"[*] 底层去重后: {len(unique)}")
    print(f"[*] 移除了 {len(all_links) - len(unique)} 个重复节点")

    # ===== 直接写入根目录 =====
    with open("nodes_raw.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(unique))

    b64 = base64.b64encode("\n".join(unique).encode("utf-8")).decode("ascii")
    with open("sub_base64.txt", "w", encoding="utf-8") as f:
        f.write(b64)

    print(f"\n[✓] 完成: nodes_raw.txt & sub_base64.txt")

if __name__ == "__main__":
    asyncio.run(main())
