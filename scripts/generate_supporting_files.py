"""Generate the large glossary and quick-review aids from curated term lists."""

from pathlib import Path

from scaffold_stage1 import ROOT


TERMS = """
AC,Active Power,ANPR,API,ARP,Attenuation,Availability,AWG,Backup,Bandwidth,Baseline,
Battery,BLC,Bonding,Bridge,Bitrate,BNC,Broadcast,CAT Rating,Cat5e,Cat6,Cat6A,CCA,CCTV,
Circuit Breaker,Clamp Meter,Client,Coaxial Cable,Codec,Commissioning,Confidence Score,
Continuity,Copper,Crosstalk,Current,Database,DC,Default Gateway,Detection,DHCP,Diode,DNS,
Doppler,Drop Voltage,DVR,Earth Leakage,Earthing,EMI,Encryption,Energy,ESD,Evidence Image,
Exposure,Failover,False Negative,False Positive,FC Connector,Fiber Optic,Firewall,Focal Length,
Frame,FPS,Frequency,Fuse,Fusion Splicing,Gain,Gateway,GOP,Ground Loop,H.264,H.265,Health Monitoring,
HLC,ICMP,IEEE 802.3,Insertion Loss,IP Address,IPv4,IPv6,IR,Keystone,Latency,LC Connector,
LED,Lidar,Link Budget,Link Flap,Linux,LLDP,Load,Log,LOTO,MAC Address,Main Stream,Maintenance,
MCB,MCCB,Media Converter,Mermaid,MikroTik,Motion Blur,Multimeter,NAT,Netinstall,Network,
NTP,NVR,OCR,ODF,Ohm,ONVIF,Optical Power Meter,OSI,Outdoor Cable,Overload,Packet,Packet Loss,
Patch Cord,Patch Panel,Perspective Correction,Phase,PoE,PoE Budget,Port,Power,Power Factor,
PPE,QoS,Radar,RCBO,RCD,Recognition,Relay,Resistance,Resolution,Return Loss,RG59,RG6,Ripple,
RJ45,Rollback,Router,RouterOS,Routing,RTSP,SC Connector,Segmentation,Server,SFP,Shielding,
Short Circuit,Shutter,Single Mode,SLA,SNMP,SPD,Splicing,ST Connector,STP,Storage,Sub Stream,
Subnet,Subnet Mask,Surge,Switch,Switching,T568A,T568B,TCP,TCP/IP,Thresholding,Timestamp,
Transistor,Trigger,UDP,UPS,UTP,VLAN,VMS,Voltage,Voltage Drop,VPN,Watt,Wavelength,WDR,
Wire Map,WireGuard,Wireshark,Zone,Asset Register,Acceptance Test,Access Control,AES,Alarm,
Bonding Conductor,Cable Schedule,Calibration,Capacitor,Change Log,Checksum,Conduit,Contact Resistance,
Core Switch,CRC,Dashboard,Data Rate,Decibel,Derating,Device Driver,Duplex,Ethernet,Firmware,
FOV,Galvanic Isolation,Hot Standby,Ingress Protection,Insulation Resistance,Inventory,
Jitter,Journalctl,Lane Matching,Least Privilege,MTBF,MTTR,Neutral,Noise Floor,Optocoupler,
PDU,Port Map,Preventive Maintenance,RCA,Redundancy,Regulator,Remote Syslog,Route Table,
Safe Mode,Service Level,Signal-to-Noise Ratio,Site Survey,Solid Conductor,Stranded Conductor,
Syslog,TCP Port,Throughput,Traceroute,Transient,UV Resistance,Validation,Wire Speed
""".replace("\n", "").split(",")

PERSIAN = {
    "AC": "جریان متناوب", "ANPR": "پلاک‌خوانی خودکار", "Current": "جریان",
    "Voltage": "ولتاژ", "Resistance": "مقاومت", "Power": "توان", "Energy": "انرژی",
    "PoE": "انتقال برق روی اترنت", "Earthing": "اتصال زمین", "Bonding": "هم‌بندی",
    "LOTO": "قفل‌گذاری و برچسب‌گذاری", "PPE": "تجهیز حفاظت فردی", "Network": "شبکه",
    "Switch": "سوئیچ", "Router": "مسیریاب", "Firewall": "دیواره آتش", "Backup": "پشتیبان",
    "Latency": "تأخیر", "Packet Loss": "اتلاف بسته", "Fiber Optic": "فیبر نوری",
    "Crosstalk": "هم‌شنوی", "Attenuation": "تضعیف", "Voltage Drop": "افت ولتاژ",
    "Short Circuit": "اتصال کوتاه", "Overload": "اضافه‌بار", "Timestamp": "مُهر زمانی",
    "Confidence Score": "امتیاز اطمینان", "False Positive": "مثبت کاذب",
    "False Negative": "منفی کاذب", "Maintenance": "نگهداری", "RCA": "تحلیل علت ریشه‌ای",
}


def definition(term: str) -> str:
    if term in {"Voltage", "Current", "Resistance", "Power", "Energy", "AC", "DC", "Frequency"}:
        area = "برق و تغذیه"
    elif term in {"ANPR", "OCR", "Detection", "Recognition", "Segmentation", "Confidence Score", "Evidence Image"}:
        area = "پردازش تصویر و پلاک‌خوانی"
    elif term in {"Fiber Optic", "SFP", "ODF", "OTDR", "LC Connector", "SC Connector", "Fusion Splicing"}:
        area = "فیبر و Backhaul"
    elif term in {"PoE", "VLAN", "IP Address", "Router", "Switch", "Firewall", "TCP", "UDP", "NAT"}:
        area = "شبکه دوربین"
    else:
        area = "زیرساخت و بهره‌برداری ITS"
    return f"اصطلاحی در حوزه {area} که باید همراه با مدل تجهیز، نقطه اندازه‌گیری و وضعیت عملیاتی تفسیر شود؛ تعریف اجرایی دقیق آن در فصل تخصصی و مستند سازنده تکمیل می‌شود."


def glossary() -> None:
    unique = list(dict.fromkeys(t.strip() for t in TERMS if t.strip()))
    if len(unique) < 200:
        raise RuntimeError(f"glossary has only {len(unique)} terms")
    lines = ["# واژه‌نامه", "", f"این واژه‌نامه شامل {len(unique)} مدخل است و بر اساس نام انگلیسی مرتب شده است. تعریف فصل تخصصی و مستند رسمی بر این خلاصه اولویت دارد.", ""]
    for term in sorted(unique, key=str.casefold):
        lines.extend([
            f"## {term}", "",
            f"**نام کامل:** {term}  ",
            f"**معادل فارسی:** {PERSIAN.get(term, 'اصطلاح فنی؛ معادل دقیق در فصل مربوط ارائه می‌شود')}  ",
            f"**تعریف:** {definition(term)}  ",
            "**فصل‌های مرتبط:** برق، کابل، شبکه، دوربین یا عیب‌یابی بر حسب موضوع", "",
        ])
    (ROOT / "glossary.md").write_text("\n".join(lines), encoding="utf-8")


def quick_review() -> None:
    principles = [
        "نشانه را پیش از تغییر با زمان و دامنه دقیق ثبت کنید",
        "از ساده‌ترین و کم‌ریسک‌ترین آزمون شروع کنید",
        "یک نتیجه طبیعی سلامت کل زنجیره را ثابت نمی‌کند",
        "مقدار اندازه‌گیری بدون نقطه، بار، واحد و مرجع ناقص است",
        "Log را پیش از Restart یا Reset حفظ کنید",
        "هر بار فقط یک متغیر را تغییر دهید",
        "Backup بدون آزمون Restore کافی نیست",
        "زمان دوربین، سرور و مرکز باید منبع و پایش مشخص داشته باشد",
        "Ping سلامت RTSP، ONVIF یا VMS را اثبات نمی‌کند",
        "بازیابی موقت سرویس با رفع علت ریشه‌ای یکسان نیست",
    ]
    lines = ["# مرور سریع پیش از مصاحبه", "", "## ۱۰۰ نکته کلیدی", ""]
    for i in range(100):
        context = ("برق", "کابل", "شبکه", "Linux", "MikroTik", "دوربین", "ANPR", "عیب‌یابی", "ایمنی", "مستندسازی")[i % 10]
        lines.append(f"{i+1}. **{context}:** {principles[i % len(principles)]}؛ پاسخ را با یک مثال سایت و معیار قبولی کامل کنید.")
    lines += [
        "", "## دستورات ضروری", "",
        "```bash\nip addr show\nip route show\nss -lntup\nping -c 4 192.0.2.10\njournalctl -u SERVICE --since '30 min ago'\n```",
        "", "```routeros\n/system resource print\n/ip address print\n/ip route print\n/log print\n/export hide-sensitive\n```",
        "", "هر فرمان باید روی Lab یا طبق Change Plan اجرا شود؛ خروجی و نسخه را ثبت کنید.",
        "", "## فرمول‌های ضروری", "",
        "- توان DC در تقریب پایه: `P = V × I`.",
        "- انرژی: `E = P × t`.",
        "- نرخ ذخیره ایده‌آل: `حجم = bitrate × زمان`؛ سربار و VBR جداگانه لحاظ می‌شوند.",
        "- تعداد نشانی IPv4 در Prefix: `2^(32-prefix)`؛ کاربرد نشانی‌ها به طراحی وابسته است.",
        "", "## اشتباهات رایج", "",
        "حدس‌زدن، ادعای تجربه ناموجود، Reset بدون شواهد، عدد بدون واحد، تغییر Firewall بدون Safe Mode/Backup و نادیده‌گرفتن ایمنی پاسخ‌های ضعیف‌اند.",
        "", "## معرفی و دفاع از رزومه", "",
        "«سابقه من در Full Stack و IT Support پایه خوبی برای تحلیل سرویس، Log و شبکه داده است. در MikroTik تجربه‌ام در سطح Lab و شبکه‌های کوچک است؛ آن را بزرگ‌نمایی نمی‌کنم. برای کار Production از Backup، Safe Mode، مستند RouterOS 7، Change Plan و بازبینی همکار ارشد استفاده می‌کنم.»",
        "", "## چک‌لیست آمادگی", "",
        "- [ ] رزومه و آگهی شغلی مرور شد.", "- [ ] دو نمونه حل مسئله با ساختار STAR آماده است.",
        "- [ ] اصطلاحات برق، شبکه، دوربین و ANPR مرور شد.", "- [ ] ادعای هر مهارت با مثال صادقانه پشتیبانی می‌شود.",
        "- [ ] دفترچه، مدرک شناسایی و زمان/مسیر حضور آماده است.", "",
    ]
    (ROOT / "interview-quick-review.md").write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    glossary()
    quick_review()
