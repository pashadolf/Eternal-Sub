# Github-Gemini — Build Report

- **Run:** https://github.com/pashadolf/Eternal-Sub/actions/runs/51371006088
- **Date (UTC):** 2026-12-23 15:39
- **Duration:** 1 min
- **Xray core:** v26.12.22
- **Sing-box core:** v1.14.11

## Funnel

- **No-fingerprint excluded:** 14592 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 9898 configs — **alive:** 111 (70 in allowed countries, 41 in other countries skipped)
- **Gemini-OK:** 40 of 70 (30 Gemini-blocked)
- **Quality rejects:** 12 (dl=9, jitter=3) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **GreyNoise check:** 16 configs excluded (checked 29 unique IPs — 18 clean, 4 API/rate-limit errors)
- **In sub:** **18** configs = **18** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 24 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Gemini-OK |
|---|---|
| US 🇺🇸 | 11 |
| FR 🇫🇷 | 3 |
| NL 🇳🇱 | 1 |
| AU 🇦🇺 | 1 |
| SG 🇸🇬 | 1 |
| DE 🇩🇪 | 1 |

## Protocols in sub

| Protocol / Transport | Count |
|---|---|
| hysteria2 | 10 |
| anytls | 8 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 1500 | 510 | 37 | 20 |
| 2 | miladtahanian/sub.txt | 113 | 51 | 0 | 0 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 106 | 39 | 0 | 0 |
| 4 | roosterkid/V2RAY_RAW.txt | 51 | 2 | 0 | 0 |
| 5 | MahanKenway/vless.txt | 107 | 50 | 0 | 0 |
| 6 | luckylukam/configs_tested.txt | 127 | 79 | 0 | 0 |
| 7 | iampedii/base64.txt | 915 | 46 | 3 | 3 |
| 8 | Au1rxx/v2ray-base64.txt | 1689 | 96 | 6 | 0 |
| 9 | 0xRadikal/configs.txt | 2239 | 83 | 0 | 0 |
| 10 | 0xRadikal/configs_base64.txt | 8840 | 575 | 1 | 0 |
| 11 | ermaozi/v2ray.txt | 287 | 149 | 2 | 1 |
| 12 | ninjastrikers/all.txt | 2164 | 178 | 0 | 0 |
| 13 | Farid-Karimi/mixed_iran.txt | 179 | 33 | 0 | 0 |
| 14 | liketolivefree/sub.txt | 181 | 85 | 0 | 0 |
| 15 | MhdiTaheri/mix.txt | 286 | 60 | 0 | 0 |
| 16 | 10ium/merged_base64 | 1505 | 589 | 0 | 0 |
| 17 | 4n0nymou3/proxy_configs_tested.txt | 1190 | 7 | 0 | 0 |
| 18 | Danialsamadi/AllConfigsSub.txt | 753 | 4 | 0 | 0 |
| 19 | Pawdroid/sub | 3 | 0 | 0 | 0 |
| 20 | Twiddllo/result.txt | 1144 | 9 | 0 | 0 |
| 21 | shabane/merged.txt | 2036 | 55 | 0 | 0 |
| 22 | lanzm/list.b64 | 1195 | 17 | 0 | 0 |
| 23 | BlueKnightNet/BlueKnight.txt | 1336 | 320 | 0 | 0 |
| 24 | lagzian/subscription-all.b64 | 66 | 12 | 0 | 0 |
| 25 | hello-world-1989/end-gfw-free | 4 | 4 | 0 | 0 |
| 26 | Mahdi0024/proxies.txt | 586 | 0 | 0 | 0 |
| 27 | acymz/V2.txt | 246 | 2 | 1 | 0 |
| 28 | pourih/pfs_servers.txt | 1500 | 0 | 0 | 0 |
| 29 | ShatakVPN/all.txt | 1499 | 151 | 1 | 0 |
| 30 | cbusifabcap/Z.txt | 1842 | 77 | 2 | 1 |
| 31 | wuqb2i4f/mix | 355 | 53 | 0 | 0 |
| 32 | whoahaow/bypass-all.txt | 1005 | 241 | 1 | 0 |
| 33 | peasoft/list_raw.txt | 230 | 0 | 0 | 0 |
| 34 | Barabama/merged.txt | 2269 | 355 | 14 | 1 |
| 35 | MustafaBaqer/mix-base64.txt | 6613 | 1151 | 1 | 0 |
| 36 | barry-far/All_Configs_base64_Sub.txt | 5923 | 1268 | 1 | 1 |
| 37 | VPN-Subcription-Links/v2ray.config.txt | 523 | 65 | 0 | 0 |
| 38 | SoliSpirit/sub2.txt | 32 | 3 | 0 | 0 |
| 39 | iboxz/mix.txt | 270 | 49 | 0 | 0 |
| 40 | DukeMehdi/All-DukeMehdi-Configs.txt | 10429 | 613 | 3 | 2 |
| 41 | awesome-vpn/all | 14 | 3 | 0 | 0 |
| 42 | free18/v.txt | 4 | 0 | 0 | 0 |
| 43 | hamedcode/top100.txt | 69 | 1 | 0 | 0 |
| 44 | mahsanet/sub_1.txt | 12 | 0 | 0 | 0 |
| 45 | Q3dlaXpoaQ/cg1.txt | 163 | 20 | 0 | 0 |
| 46 | itsyebekhe/mix | 266 | 69 | 0 | 0 |
| 47 | ripaojiedian/sub | 21 | 11 | 0 | 0 |
| 48 | bin1site1/config.txt | 33 | 14 | 0 | 0 |
| 49 | Surfboardv2ray/converted.txt | 3676 | 53 | 0 | 0 |
| 50 | ssrsub/v2ray | 30 | 6 | 4 | 2 |
| 51 | snakem982/v2ray-2.txt | 47 | 4 | 0 | 0 |
| 52 | luxxuria/ping_tested.txt | 20 | 12 | 0 | 0 |
| 53 | Surfboardv2ray/mixed | 5683 | 4 | 0 | 0 |
| 54 | bobrinaw/working_configs.txt | 185 | 61 | 10 | 5 |
| 55 | lm705/all_alive.txt | 11 | 6 | 1 | 0 |
| 56 | Kolandone/vless.txt | 0 | 0 | 0 | 0 |
| 57 | nikita29a/1.txt | 5037 | 2079 | 6 | 1 |
| 58 | sakha1370/all_valid_proxies.txt | 5037 | 0 | 0 | 0 |
| 59 | youfoundamin/mixed_iran.txt | 253 | 145 | 0 | 0 |
| 60 | Hidashimora/3.1.txt | 254 | 102 | 0 | 0 |
| 61 | zieng2/vless_lite.txt | 53 | 14 | 0 | 0 |
| 62 | mheidari98/all | 15126 | 2239 | 15 | 3 |
| 63 | Firmfox/subscription-1.txt | 79 | 0 | 0 | 0 |
| 64 | mohamadfg-dev/vless.txt | 214 | 0 | 0 | 0 |
| 65 | igareck/WHITE-CIDR-RU-all.txt | 68 | 53 | 2 | 0 |
| 66 | shaoyouvip/base64.txt | 1 | 0 | 0 | 0 |
| 67 | zhuhaiuk/nodes.txt | 6 | 1 | 0 | 0 |
| 68 | NiREvil/SSTime | 19 | 0 | 0 | 0 |
| | **TOTAL** | **97719** | **11978** | **111** | **40** |

**Subscription:** https://raw.githubusercontent.com/pashadolf/Eternal-Sub/main/Github-Gemini.txt
