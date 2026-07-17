# نمایه عیب‌یابی بر اساس نشانه

این نمایه علت را حدس نمی‌زند؛ نقطه شروع کم‌ریسک و فصل مرتبط را نشان می‌دهد. پیش از Reset، شواهد، زمان و تغییرهای اخیر را ثبت کنید.

| نشانه | بررسی نخست | مسیر مرتبط |
|---|---|---|
| دستگاه روشن نمی‌شود | منبع، حفاظت، اتصال و بار را بدون کار برقدار غیرمجاز جدا کنید | [سناریوهای برق](docs/09-troubleshooting/02-electrical-scenarios.md) |
| دوربین Ping نمی‌شود | Link، VLAN، IP، ARP و Route را لایه‌به‌لایه بررسی کنید | [سناریوهای شبکه](docs/09-troubleshooting/04-network-scenarios.md) |
| تصویر نمایش داده نمی‌شود | Port، RTSP/ONVIF، Codec، اعتبارنامه و VMS | [سناریوهای دوربین](docs/09-troubleshooting/09-camera-scenarios.md) |
| تصویر قطع و وصل می‌شود | روند برق/PoE، خطای Interface، Packet Loss و بار سرور | [سناریوهای End-to-End](docs/09-troubleshooting/13-end-to-end-scenarios.md) |
| پلاک خوانده نمی‌شود | Exposure، Shutter، زاویه، IR، Focus و Pipeline | [سناریوهای OCR/ANPR](docs/09-troubleshooting/11-ocr-anpr-scenarios.md) |
| سرعت اشتباه ثبت می‌شود | Calibration، Lane Mapping، Trigger و Timestamp | [اعتبارسنجی Calibration](docs/07-ocr-anpr-speed/12-calibration-validation.md) |
| Fiber Link Down | Power، Connector، Patch، SFP و مسیر دو سر | [سناریوهای فیبر](docs/09-troubleshooting/05-fiber-scenarios.md) |
| PoE Down | Budget، PSE/PD، زوج‌ها، طول و افت | [سناریوهای PoE](docs/09-troubleshooting/06-poe-scenarios.md) |
| VPN Down | اینترنت، زمان، Route، Firewall، Peer و Key | [سناریوهای MikroTik](docs/09-troubleshooting/08-mikrotik-scenarios.md) |
| OCR Service Down | Process، Log، Dependency، Storage و License | [سناریوهای OCR/ANPR](docs/09-troubleshooting/11-ocr-anpr-scenarios.md) |
| Disk Full | `df`، inode، Log/Retention و رشد پایگاه داده | [سناریوهای Linux](docs/09-troubleshooting/07-linux-scenarios.md) |
| Time Mismatch | Source، NTP Reachability، Timezone و Drift | [زمان و NTP](docs/04-linux-server/10-time-ntp.md) |

> [!WARNING]
> فصل‌های لینک‌شده ممکن است هنوز Draft باشند؛ وضعیت Front Matter و `PROGRESS.md` را بررسی کنید.
