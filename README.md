# Eternal-Sub (`Github-Gemini`) — Dual-Core Proxy Subscription Builder

[![Gemini Sub Builder (Github-Gemini)](https://github.com/pashadolf/Eternal-Sub/actions/workflows/gemini-builder.yml/badge.svg)](https://github.com/pashadolf/Eternal-Sub/actions/workflows/gemini-builder.yml)
![Cores](https://img.shields.io/badge/Cores-Xray%20%2B%20Sing--box-2ea44f)
![Python](https://img.shields.io/badge/Python-3.12%2B%20Stdlib-3776ab)

تستر و سازنده‌ی کاملاً خودکار اشتراک **V2Ray / Sing-box** روی GitHub Actions که روزانه کانفیگ‌های عمومی را با هسته‌ی دوگانه (**`Xray-core` + `Sing-box`**) به‌صورت موازی تست واقعی می‌گیرد، سرورهای کُند، بلاک‌جغرافیایی، ناپایدار و مخرب را حذف می‌کند و یک ساب‌اسکریپشن آماده برای **Gemini** و دسترسی پایدار به وب می‌سازد.

---

## لینک‌های اشتراک (Subscription Links)

| فرمت | لینک مستقیم (برای کلاینت‌ها) |
| :--- | :--- |
| **Base64 (پیشنهادی)** | `https://raw.githubusercontent.com/pashadolf/Eternal-Sub/main/Github-Gemini.txt` |
| **CDN (jsDelivr)** | `https://cdn.jsdelivr.net/gh/pashadolf/Eternal-Sub@main/Github-Gemini.txt` |
| **Plaintext (متن خام)** | `https://raw.githubusercontent.com/pashadolf/Eternal-Sub/main/Github-Gemini-plain.txt` |

> گزارش لحظه‌ای هر بیلد به‌همراه آمار کشورها، پروتکل‌ها و عملکرد تک‌تک سورس‌ها در [`REPORT.md`](REPORT.md) منتشر می‌شود.

---

## پروتکل‌ها و هسته‌های پشتیبانی‌شده (Dual-Core Engine)

پروژه به‌صورت خودکار هر لینک را به هسته‌ی مناسب خودش می‌فرستد:

| هسته | پروتکل‌ها و ترنسپورت‌های پشتیبانی‌شده | فیلتر امنیتی و ضد DPI |
| :--- | :--- | :--- |
| **Xray-core** | `VLESS` (Reality, TCP, RAW, XHTTP, gRPC, WS, H2)، `Trojan` (`VMess` در تنظیمات فعلی غیرفعال است) | الزام داشتن uTLS Fingerprint (`fp`) یا Reality |
| **Sing-box** | `Hysteria 2` (`hy2://` / `hysteria2://` + Salamander + Port Hopping)، `TUIC v5`، `AnyTLS`، `NaiveProxy`، `SSH` (`ssh://`)، `WireGuard` (`wireguard://` کامل به صورت Endpoint 1.14)، (`Shadowsocks-2022` در تنظیمات فعلی غیرفعال است) | شدوساکس‌های قدیمی کاملاً مسدود هستند و `SS-2022` فعلاً غیرفعال شده است |

> [!TIP]
> از آنجا که خروجی ساب ترکیبی از پروتکل‌های مدرن (`VLESS Reality`، `Hysteria 2`، `AnyTLS`) است، برای استفاده از تمام کانفیگ‌ها از کلاینت‌هایی با پشتیبانی **Sing-box / Dual-Core** مثل **Hiddify**، **v2rayN**، **v2rayNG** (نسخه‌های جدید)، **Nekobox** یا **Shadowrocket** استفاده کنید.

---

## معماری ۶ مرحله‌ای ساخت ساب (Pipeline)

ورک‌فلو **دو بار در روز** (~۰۸:۵۰ صبح / `05:20 UTC` و ~۰۰:۰۰ شب / `20:33 UTC` به وقت تهران) یا با اجرای دستی (`workflow_dispatch`) اجرا می‌شود:

1. **دریافت و یکتاسازی دو مرحله‌ای (2-Pass Deduplication):**
   * دریافت موازی از ۷۱ ساب‌اسکریپشن منبع با ۱۲ ترد هم‌زمان و پشتیبانی از فرمت خام و Base64.
   * حذف لینک‌های تکراری و یکتاسازی هوشمند سرورها:
     * **Reality:** یکتاسازی بر اساس `UUID + Port + pbk + Transport` (ادغام `raw` و `tcp` با اولویت `tcp` و انتخاب بهترین فینگرپرینت: `chrome > firefox > safari`).
     * **Hysteria 2:** یکتاسازی بر اساس `Password + Host:Port` با اولویت SNI معتبر و `insecure=1`.
     * **SS-2022:** پذیرش و یکتاسازی منحصراً متدهای امن `2022-blake3-*`.
2. **فیلتر ضد DPI (`require_fingerprint`):**
   * کانفیگ‌های VLESS / VMess / Trojan بدون شبیه‌ساز اثرانگشت مرورگر (`fp`) پیش از تست حذف می‌شوند (Reality و پروتکل‌های Sing-box مجازند).
3. **تست اتصال، پینگ و کشور واقعی (`50` ورکر موازی):**
   * هر کانفیگ در یک پورت SOCKS5 ایزوله با هسته‌ی متناظر اجرا می‌شود.
   * بررسی پینگ (سقف `4000ms`)، IP خروجی و کد کشور از طریق `cloudflare.com/cdn-cgi/trace`.
   * فیلتر ۱۷ کشور مجاز (`allowed_countries`) به‌همراه قانون اختصاصی منبع کشور سنگاپور (`SG`) و **استثنای ویژه سرورهای ایران (`IR🇮🇷`)** برای کاربرد تونل/داخلی در صورت قبولی در تست کیفیت.
4. **چک عمیق Gemini (`gemini.google.com/app`):**
   * بررسی پاسخ مستقیم HTTP و ریدایرکت‌های معتبر گوگل (حذف صفحات مسدودیت جغرافیایی `support.google.com` و متن‌های Block).
   * استخراج کد کشور تشخیص‌داده‌شده توسط گوگل (`vXmutd`) و رد خودکار کشورهای تحریمی یا خارج از وایت‌لیست.
5. **باتری کیفیت و سرعت (`Quality Battery`):**
   * **Keep-Alive و Jitter:** ارسال ۶ درخواست متوالی روی یک اتصال پایدار با سقف نوسان (`ka_spread < 8`).
   * **تست دانلود بدون افت سرعت:** دانلود کامل `2.5MB` با حداقل سرعت پایدار **`150 KB/s`** (`dl_min_bps = 150000`).
   * **تست آپلود:** ارسال موفق `512KB` داده برای اطمینان از باز بودن مسیر برگشت.
6. **پالایش تهدید امنیتی GreyNoise:**
   * بررسی آی‌پی سرور و آی‌پی خروجی تمام کاندیداهای نهایی در **GreyNoise Community API**؛ حذف سرورهای دارای تگ `suspicious` یا `malicious` جهت کاهش کپچاهای کلودفلر و گوگل.

---

## ساختار مخزن

```text
Eternal-Sub/
├── .github/workflows/gemini-builder.yml  ← ورک‌فلو نصب Xray + Sing-box، اجرای تست واحد و ساخت ساب
├── tester.py                             ← هسته‌ی اصلی تستر (پایتون ۳، بدون نیاز به پکیج خارجی)
├── settings.json                         ← پیکربندی پارامترها، قوانین کشورها و لیست ساب‌های منبع
├── _unit_test.py                         ← تست‌های واحد پارسرها، ددوپ، Gemini و GreyNoise
├── Github-Gemini.txt                     ← خروجی نهایی ساب (Base64)
├── Github-Gemini-plain.txt               ← خروجی نهایی ساب (Plaintext)
└── REPORT.md                             ← گزارش کامل آخرین اجرا (Funnel، کشورها، پروتکل‌ها، منابع)
```

---

## تنظیمات کلیدی (`settings.json`)

| کلید | مقدار فعلی | توضیح |
| :--- | :---: | :--- |
| `workers` | `24` | تعداد ورکرهای هم‌زمان تست |
| `max_latency_ms` | `4000` | حداکثر پینگ مجاز به میلی‌ثانیه |
| `dl_bytes` / `dl_min_bps` | `2.5MB` / `150KB/s` | حجم تست دانلود و حداقل سرعت پایدار |
| `up_bytes` / `up_max_secs` | `512KB` / `10s` | حجم تست آپلود و حداکثر زمان مجاز |
| `ka_requests` / `ka_spread` | `6` / `8` | تعداد درخواست Keep-Alive و سقف نوسان (Jitter) |
| `enable_singbox` | `true` | فعال بودن هسته `Sing-box` (فاز اول تست) |
| `enable_xray` | `true` | فعال بودن هسته `Xray` (فاز دوم تست) |
| `xray_allowed_countries` | `US, CH` | محدودیت کشوری اختصاصی برای هسته `Xray` |
| `require_fingerprint` | `true` | الزام uTLS Fingerprint برای لینک‌های TLS |
| `allow_ss2022` | `false` | غیرفعال‌سازی موقت کانفیگ‌های Shadowsocks-2022 در فیلترینگ |
| `allow_vmess` | `false` | غیرفعال‌سازی موقت کانفیگ‌های VMess در فیلترینگ |
| `allow_wireguard` | `false` | غیرفعال‌سازی کانفیگ‌های WireGuard (اکثراً Cloudflare WARP) |
| `greynoise_filter` | `true` | مسدودسازی آی‌پی‌های `suspicious` و `malicious` |
| `allowed_countries` | ۱۷ کشور | `US, CA, DE, FR, NL, GB, CH, NO, TR, AE, SG, AU, NZ, FI, SE, IE, BE` |
| `country_allowed_subs` | `SG` | محدودیت دریافت آی‌پی سنگاپور صرفاً از منبع مشخص‌شده |
| `include_alive_no_gemini` | `false` | عدم ورود کانفیگ‌های بدون دسترسی Gemini (به‌جز استثنای `IR`) |
| `max_configs` | `50000` | سقف کانفیگ‌های یکتا در هر اجرا |
| `runtime_budget_min` | `90` | سقف زمانی کل تست (نگهبان ایمنی ورک‌فلو) |

---

## نکات فنی و امنیتی

* پروژه از هیچ وابستگی خارجی پایتونی استفاده نمی‌کند (تنها **Standard Library** پایتون + `curl` + باینری‌های رسمی `XTLS/Xray-core` و `SagerNet/sing-box`).
* هیچ کلید، توکن یا اطلاعات شخصی در مخزن ذخیره نشده است و تمام کامیت‌های خودکار ساب با `GITHUB_TOKEN` داخلی GitHub Actions انجام می‌شود.
* اگر در یک اجرا هیچ کانفیگی تمام مراحل را پاس نکند (`exit 3`)، فایل اشتراک قبلی دست‌نخورده باقی می‌ماند.
