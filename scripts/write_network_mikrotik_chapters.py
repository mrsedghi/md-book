"""Complete networking and MikroTik volumes with RouterOS 7-oriented content."""

from __future__ import annotations

from scaffold_stage1 import DOCS
from write_stage1_chapters import Chapter, chapter_text


Term = tuple[str, str, str]

NET_BASE: tuple[Term, ...] = (
    ("خط مبنا", "Baseline", "وضعیت و مقادیر ثبت‌شده از شبکه سالم برای مقایسه"),
    ("دامنه خرابی", "Fault Domain", "محدوده‌ای از تجهیزات و مسیرها که می‌تواند نشانه مشترک ایجاد کند"),
    ("تله‌متری", "Telemetry", "داده‌های شمارنده، رخداد و روند برای مشاهده رفتار شبکه"),
)

MIK_BASE: tuple[Term, ...] = (
    ("حالت امن", "Safe Mode", "سازوکار RouterOS برای بازگردانی تغییرهای تأییدنشده پس از قطع Session"),
    ("خروجی متنی", "Configuration Export", "نمایش متنی و قابل بازبینی بخش مهمی از پیکربندی"),
    ("طرح بازگشت", "Rollback Plan", "مسیر آزموده‌شده بازگرداندن ارتباط یا تنظیم قبلی"),
)

NETWORK = (
    ("02-osi-tcp-ip.md", "مدل‌های OSI و TCP/IP", "ردیابی نشانه از Medium تا Application",
     (("مدل OSI", "OSI Model", "مدل مفهومی هفت‌لایه برای تفکیک وظایف ارتباطی"),
      ("مدل TCP/IP", "TCP/IP Model", "مدل عملی مجموعه پروتکل‌های اینترنت"),
      ("کپسوله‌سازی", "Encapsulation", "افزودن Header یا Trailer هر لایه به داده")),
     "Ping موفق است اما RTSP برقرار نمی‌شود؛ لایه شبکه سالم بودن Application را ثابت نمی‌کند."),
    ("03-ethernet-mac-arp.md", "Ethernet، نشانی MAC و ARP", "تحویل Frame میان دوربین و Gateway در شبکه محلی",
     (("اترنت", "Ethernet", "خانواده فناوری لایه پیوند برای شبکه محلی"),
      ("نشانی MAC", "MAC Address", "شناسه لایه پیوند Interface در دامنه Broadcast"),
      ("ARP", "Address Resolution Protocol", "نگاشت IPv4 محلی به نشانی MAC")),
     "دوربین IP درست دارد ولی ARP آن Incomplete است؛ VLAN، Link و پاسخ لایه دوم بررسی می‌شوند."),
    ("04-ipv4-addressing.md", "آدرس‌دهی IPv4", "اختصاص نشانی یکتا و قابل‌مسیریابی به دوربین، سرور و مدیریت",
     (("نشانی IPv4", "IPv4 Address", "شناسه ۳۲ بیتی Interface در شبکه IP"),
      ("Prefix", "Prefix Length", "تعداد بیت‌های بخش شبکه در CIDR"),
      ("دروازه پیش‌فرض", "Default Gateway", "Next Hop برای مقصدهای خارج از شبکه محلی")),
     "دو دوربین نشانی تکراری دارند و تصویر متناوب جابه‌جا می‌شود؛ ARP و IP Plan تطبیق داده می‌شوند."),
    ("05-subnetting.md", "Subnetting", "تقسیم فضای IPv4 برای حداقل ۵۰ دوربین و VLANهای عملیاتی",
     (("زیرشبکه", "Subnet", "بخش منطقی فضای IP با Prefix مشترک"),
      ("CIDR", "Classless Inter-Domain Routing", "نمایش Prefix و تجمیع بدون کلاس‌های قدیمی"),
      ("نشانی Broadcast", "Broadcast Address", "آخرین نشانی سنتی زیرشبکه IPv4 برای Broadcast")),
     "VLAN دوربین ظرفیت توسعه ندارد؛ Prefix، نشانی رزرو، Gateway و رشد آینده دوباره محاسبه می‌شوند."),
    ("06-tcp-udp-ports.md", "TCP، UDP و Portها", "تفکیک Reachability میزبان از دسترسی سرویس ویدیو و مدیریت",
     (("TCP", "Transmission Control Protocol", "انتقال Connection-Oriented با ترتیب و کنترل تحویل"),
      ("UDP", "User Datagram Protocol", "انتقال Datagram بدون تضمین تحویل در خود پروتکل"),
      ("Port", "Transport Port", "شماره منطقی Endpoint سرویس در TCP یا UDP")),
     "Ping دوربین موفق ولی Port مدیریت یا RTSP بسته است؛ Listener، ACL و مسیر برگشت بررسی می‌شوند."),
    ("07-dhcp-dns.md", "DHCP و DNS", "مدیریت خودکار پارامتر IP و نام‌های قابل‌ردیابی تجهیزات",
     (("DHCP", "Dynamic Host Configuration Protocol", "تخصیص Lease و پارامترهای شبکه به Client"),
      ("DNS", "Domain Name System", "نگاشت نام و داده‌های مرتبط در ساختار توزیع‌شده"),
      ("Reservation", "DHCP Reservation", "تخصیص قابل تکرار Lease بر اساس شناسه Client")),
     "دوربین پس از تعویض IP دیگری می‌گیرد؛ Reservation، Lease قدیمی و MAC واقعی بررسی می‌شوند."),
    ("08-switching-vlan-stp.md", "Switching، VLAN و STP", "جداسازی Cameras، Management، Servers و Maintenance روی زیرساخت مشترک",
     (("VLAN", "Virtual LAN", "دامنه Broadcast منطقی با شناسه 802.1Q"),
      ("Trunk", "Tagged Link", "لینکی که چند VLAN را با Tag توافق‌شده حمل می‌کند"),
      ("STP", "Spanning Tree Protocol", "سازوکار جلوگیری از Loop لایه دوم")),
     "پس از اتصال لینک دوم کل سایت ناپایدار می‌شود؛ Loop و وضعیت STP پیش از قطع تصادفی Port بررسی می‌شوند."),
    ("09-routing.md", "مسیریابی", "انتخاب Next Hop میان سایت دوربین، VPN و مرکز کنترل",
     (("Route", "Route", "قاعده تطبیق Prefix مقصد با Next Hop یا Interface"),
      ("Longest Prefix Match", "Longest Prefix Match", "انتخاب Route با مشخص‌ترین Prefix مطابق"),
      ("مسیر نامتقارن", "Asymmetric Routing", "رفت و برگشت از مسیرهای متفاوت با اثر احتمالی بر Stateful Firewall")),
     "سایت مرکز را Ping می‌کند اما مرکز پاسخ دوربین را نمی‌بیند؛ Route برگشت و Firewall Stateful بررسی می‌شوند."),
    ("10-nat-firewall.md", "NAT و Firewall", "محدودکردن دسترسی و ترجمه نشانی بدون پنهان‌کردن خطای Routing",
     (("NAT", "Network Address Translation", "بازنویسی نشانی یا Port در نقطه مشخص مسیر"),
      ("Stateful Firewall", "Stateful Firewall", "فیلتر مبتنی بر وضعیت Connection علاوه بر Header بسته"),
      ("اصل کمترین دسترسی", "Least Privilege", "اعطای فقط دسترسی لازم برای نقش و زمان لازم")),
     "با Rule جدید ارتباط دوربین قطع شده است؛ Counter، ترتیب Rule و Rollback کنترل‌شده بررسی می‌شوند."),
    ("11-poe.md", "PoE", "انتقال توان و داده به دوربین با Budget و Class کنترل‌شده",
     (("PSE", "Power Sourcing Equipment", "تجهیز تأمین‌کننده توان PoE مانند Switch"),
      ("PD", "Powered Device", "تجهیز دریافت‌کننده توان PoE مانند دوربین"),
      ("بودجه PoE", "PoE Budget", "توان قابل تخصیص PSE پس از محدودیت‌های منبع و Port")),
     "دوربین روز روشن ولی شب خاموش می‌شود؛ Budget، Class، کابل و جریان IR بررسی می‌شوند."),
    ("12-qos-video-traffic.md", "QoS و ترافیک ویدیو", "حفظ تأخیر و Loss قابل قبول هنگام ازدحام Backhaul",
     (("QoS", "Quality of Service", "طبقه‌بندی و مدیریت منابع شبکه برای رفتار قابل پیش‌بینی"),
      ("Jitter", "Packet Delay Variation", "تغییرپذیری تأخیر رسیدن بسته‌ها"),
      ("صف", "Queue", "بافر و سیاست زمان‌بندی بسته هنگام رقابت بر سر خروجی")),
     "در ساعات اوج تصویر Macroblock دارد؛ Utilization، Drop، Queue و Bitrate مجموع بررسی می‌شوند."),
    ("13-vpn-remote-access.md", "VPN و دسترسی راه دور", "اتصال امن سایت به مرکز و دسترسی نگهداری قابل حسابرسی",
     (("VPN", "Virtual Private Network", "تونل منطقی برای حفاظت یا جداسازی ترافیک روی شبکه واسط"),
      ("WireGuard", "WireGuard", "پروتکل VPN مبتنی بر کلید عمومی و پیکربندی Peer"),
      ("Split Tunnel", "Split Tunneling", "ارسال فقط Prefixهای انتخابی از تونل")),
     "Handshake برقرار است اما LAN دوربین قابل دسترس نیست؛ Allowed Prefix، Route و Firewall بررسی می‌شوند."),
    ("14-wireless-radio-links.md", "لینک‌های بی‌سیم و رادیویی", "Backhaul سایت در شرایط Line of Sight، نویز و آب‌وهوا",
     (("Line of Sight", "Line of Sight - LOS", "مسیر دید مستقیم هندسی میان دو آنتن"),
      ("ناحیه فرنل", "Fresnel Zone", "حجم پیرامون مسیر رادیویی که انسداد آن بر لینک اثر دارد"),
      ("RSSI", "Received Signal Strength Indicator", "شاخص توان دریافتی با تفسیر وابسته به سازنده")),
     "لینک هنگام باد افت می‌کند؛ Mount، Alignment، Fresnel، Noise و Log رادیو بررسی می‌شوند."),
    ("15-network-security.md", "امنیت شبکه", "کاهش سطح حمله دوربین، Switch، Router و سرور مدیریت",
     (("سطح حمله", "Attack Surface", "مجموع Interfaceها، سرویس‌ها و اعتمادهای قابل سوءاستفاده"),
      ("تفکیک شبکه", "Network Segmentation", "محدودکردن مسیر ارتباطی میان Zoneهای با نقش متفاوت"),
      ("سخت‌سازی", "Hardening", "حذف پیش‌فرض ناامن و اعمال تنظیمات دفاعی مستند")),
     "اسکن یک Port مدیریتی باز از Office نشان می‌دهد؛ Zone، ACL، حساب و Log بازبینی می‌شوند."),
    ("16-packet-analysis.md", "تحلیل Packet", "اثبات مسیر، Handshake، Retransmission و پاسخ سرویس با Capture",
     (("Packet Capture", "Packet Capture", "ثبت Header و در صورت مجاز Payload ترافیک در نقطه معین"),
      ("Display Filter", "Display Filter", "فیلتر نمایش Capture بدون تغییر داده ثبت‌شده"),
      ("Retransmission", "TCP Retransmission", "ارسال دوباره Segment در پاسخ به نبود تأیید یا تشخیص Loss")),
     "SYN از Client دیده می‌شود ولی SYN-ACK نیست؛ نقطه Capture و مسیر برگشت برای تعیین محل فقدان پاسخ بررسی می‌شوند."),
    ("17-network-troubleshooting.md", "عیب‌یابی شبکه", "حل لایه‌به‌لایه خطاهای دوربین تا VMS با شواهد",
     (("Top-Down", "Top-Down Troubleshooting", "آغاز بررسی از Application و حرکت به لایه‌های پایین"),
      ("Bottom-Up", "Bottom-Up Troubleshooting", "آغاز از Physical و حرکت به سرویس"),
      ("Divide and Conquer", "Divide and Conquer", "انتخاب یک لایه میانی برای نصف‌کردن دامنه فرضیه")),
     "دوربین Ping می‌شود ولی در VMS Offline است؛ Port، Stream، Credential، Time و Server جدا می‌شوند."),
)

MIKROTIK = (
    ("01-routeros-introduction.md", "معرفی RouterOS 7", "شناخت معماری، Package، License و روش مدیریت RouterOS 7",
     (("RouterOS", "RouterOS", "سیستم‌عامل شبکه MikroTik برای Router، Switch و سرویس‌ها"),
      ("Package", "RouterOS Package", "بسته قابلیت با وابستگی به نسخه و معماری دستگاه"),
      ("Resource", "System Resource", "اطلاعات CPU، RAM، Storage، Uptime و Version")),
     "مدل و معماری دستگاه با Package دانلودشده سازگار نیست؛ Resource و مستند همان نسخه بررسی می‌شوند."),
    ("02-winbox-cli-safe-mode.md", "WinBox، CLI و Safe Mode", "مدیریت امن محلی و راه دور بدون قفل‌کردن دسترسی",
     (("WinBox", "WinBox", "رابط مدیریت MikroTik با دسترسی IP یا MAC در دامنه مناسب"),
      ("CLI", "Command-Line Interface", "رابط متنی سلسله‌مراتبی RouterOS"),
      ("Session", "Management Session", "نشست مدیریتی که باید هویت، مسیر و زمان آن مشخص باشد")),
     "پس از تغییر IP دسترسی قطع می‌شود؛ Safe Mode، مسیر OOB و Console پیش از تغییر طراحی می‌شوند."),
    ("03-interfaces-bridge.md", "Interfaceها و Bridge", "اتصال Portها و Switching لایه دوم با Hardware Offload قابل مشاهده",
     (("Interface", "Interface", "نقطه منطقی یا فیزیکی ورود و خروج ترافیک"),
      ("Bridge", "Bridge", "Switch نرم‌افزاری/سخت‌افزاری لایه دوم در RouterOS"),
      ("Hardware Offload", "Hardware Offload", "پردازش سازگار Bridge در Switch Chip به‌جای CPU")),
     "افزودن Port به Bridge مدیریت را قطع می‌کند؛ عضویت، VLAN و مسیر Management بررسی می‌شوند."),
    ("04-ip-addressing.md", "آدرس‌دهی IP در RouterOS", "اختصاص IP به Interface درست و حفظ مسیر مدیریت سایت",
     (("IP Address", "IP Address", "نشانی و Prefix متصل به Interface RouterOS"),
      ("Connected Route", "Connected Route", "Route حاصل از Prefix متصل به Interface"),
      ("Neighbor Discovery", "Neighbor Discovery", "کشف همسایه با دامنه و ریسک مدیریتی مشخص")),
     "IP روی Interface فیزیکی عضو Bridge گذاشته شده و رفتار مبهم است؛ Interface منطقی درست بررسی می‌شود."),
    ("05-dhcp-dns.md", "DHCP و DNS در RouterOS", "تخصیص کنترل‌شده IP و Resolution برای مدیریت تجهیزات",
     (("DHCP Server", "DHCP Server", "سرویس Lease روی Interface و Pool معین"),
      ("Lease", "DHCP Lease", "رکورد تخصیص IP با زمان و شناسه Client"),
      ("DNS Cache", "DNS Cache", "ذخیره پاسخ‌های DNS با سیاست و زمان اعتبار")),
     "دو DHCP Server در VLAN پاسخ می‌دهند؛ Capture، Lease و Interface سرویس بررسی می‌شوند."),
    ("06-routing.md", "Routing در RouterOS 7", "مسیریابی سایت، مرکز، VPN و Default Route در RouterOS 7",
     (("Routing Table", "Routing Table", "جدول Routeهای قابل Lookup با FIB مستقل"),
      ("Routing Rule", "Routing Rule", "قاعده انتخاب Table بر اساس معیارهای پشتیبانی‌شده"),
      ("Distance", "Administrative Distance", "اولویت نسبی Routeها در انتخاب Candidate")),
     "Route در Table سفارشی هست ولی استفاده نمی‌شود؛ Rule، Mark، Lookup و Return Route بررسی می‌شوند."),
    ("07-nat.md", "NAT در RouterOS", "کنترل Source NAT و Destination NAT با ترتیب و Scope مشخص",
     (("Srcnat", "Source NAT", "زنجیره بازنویسی مبدأ برای ترافیک خروجی"),
      ("Dstnat", "Destination NAT", "زنجیره بازنویسی مقصد برای انتشار سرویس"),
      ("Masquerade", "Masquerade", "نوع Source NAT مناسب Interface با IP متغیر و رفتار Connection Tracking")),
     "Port Forward از اینترنت کار نمی‌کند؛ Public IP، CGNAT، Filter، Dstnat و Route برگشت بررسی می‌شوند."),
    ("08-firewall-filter.md", "Firewall Filter در RouterOS", "اعمال Least Privilege روی Input، Forward و Output",
     (("Input Chain", "Input Chain", "ترافیک مقصد خود Router"),
      ("Forward Chain", "Forward Chain", "ترافیک عبوری از Router"),
      ("Connection State", "Connection State", "وضعیت Stateful مانند established، related، new یا invalid")),
     "Rule Drop بالاتر از Allow مدیریت قرار گرفته است؛ Counter و ترتیب با Safe Mode اصلاح می‌شوند."),
    ("09-vlan.md", "VLAN در RouterOS", "جداسازی Management، Cameras، Servers و Maintenance روی Bridge VLAN Filtering",
     (("Bridge VLAN Filtering", "Bridge VLAN Filtering", "اعمال جدول VLAN روی Bridge و Portها"),
      ("PVID", "Port VLAN ID", "VLAN منتسب به Frame بدون Tag ورودی روی Port"),
      ("Tagged/Untagged", "Tagged and Untagged Membership", "عضویت Port در VLAN با نحوه خروج Tag")),
     "فعال‌کردن vlan-filtering دسترسی را قطع می‌کند؛ Management VLAN و Bridge CPU Port ناقص است."),
    ("10-queues-qos.md", "Queue و QoS در RouterOS", "مدیریت ترافیک ویدیو و Maintenance بدون پنهان‌کردن کمبود ظرفیت",
     (("Simple Queue", "Simple Queue", "روش صف‌بندی بر اساس Target و پارامترهای ساده"),
      ("Queue Tree", "Queue Tree", "ساختار سلسله‌مراتبی صف متصل به Parent"),
      ("FastTrack", "FastTrack", "مسیر سریع برخی Connectionها که می‌تواند از Queue/پردازش عبور کند")),
     "Queue Counter صفر است؛ FastTrack، جهت، Mark و Target بررسی می‌شوند."),
    ("11-wireguard-vpn.md", "WireGuard VPN در RouterOS", "تونل سایت دوربین به مرکز با Peer و Route محدود",
     (("WireGuard Interface", "WireGuard Interface", "Interface تونل با کلید خصوصی محلی و Listen Port"),
      ("Peer", "WireGuard Peer", "طرف مقابل با Public Key، Endpoint و Allowed Address"),
      ("Allowed Address", "Allowed Address", "Prefixهای مجاز و مورد استفاده در انتخاب Peer")),
     "Handshake هست ولی دوربین دیده نمی‌شود؛ Allowed Address، Route، Forward Filter و NAT بررسی می‌شوند."),
    ("12-failover.md", "Failover", "جابه‌جایی کنترل‌شده Backhaul سایت با معیار سلامت مناسب",
     (("Recursive Route", "Recursive Route", "Routeی که Gateway آن از طریق Lookup دیگری Resolve می‌شود"),
      ("Check Gateway", "Gateway Check", "آزمون محدود سلامت Next Hop با روش پشتیبانی‌شده"),
      ("Failback", "Failback", "بازگشت به مسیر اصلی پس از احیای معیار سلامت")),
     "Gateway محلی پاسخ می‌دهد ولی اینترنت قطع است؛ معیار Failover فقط Next Hop را می‌سنجد و باید بازطراحی شود."),
    ("13-monitoring-logging.md", "Monitoring و Logging در RouterOS", "ارسال Log و روند منابع به مرکز با Timestamp معتبر",
     (("Logging Topic", "Logging Topic", "دسته رخداد برای انتخاب Action و سطح ثبت"),
      ("Remote Syslog", "Remote Syslog", "ارسال رخداد به Collector بیرونی"),
      ("SNMP", "Simple Network Management Protocol", "پایش Counter و وضعیت با Community یا User محدود")),
     "رخداد قبل از Reboot از دست می‌رود؛ Remote Log، NTP و Retention بررسی می‌شوند."),
    ("14-backup-export-upgrade.md", "Backup، Export و Upgrade", "بازیابی و ارتقای کنترل‌شده RouterOS 7 با بررسی سازگاری",
     (("Binary Backup", "System Backup", "پشتیبان دودویی وابسته‌تر به دستگاه و نسخه"),
      ("Export", "Text Export", "پیکربندی متنی قابل بازبینی با محدودیت در Secrets و داده‌ها"),
      ("Release Channel", "Release Channel", "کانال انتشار با سیاست ثبات و به‌روزرسانی مشخص")),
     "پس از Upgrade یک Package یا رفتار تغییر کرده است؛ Release Note، Architecture و Lab Restore بررسی می‌شوند."),
    ("15-netinstall-recovery.md", "Netinstall و بازیابی", "بازیابی کنترل‌شده دستگاهی که Boot یا دسترسی آن از بین رفته است",
     (("Netinstall", "Netinstall", "ابزار نصب مجدد RouterOS از شبکه در حالت Etherboot"),
      ("Etherboot", "Etherboot", "حالت Boot شبکه برای دریافت Installer"),
      ("Recovery", "Recovery", "فرایند بازگرداندن Firmware، Package و پیکربندی معتبر")),
     "دستگاه در Netinstall دیده نمی‌شود؛ NIC، Firewall میزکار، Interface، Boot Mode و کابل ایزوله بررسی می‌شوند."),
    ("16-mikrotik-troubleshooting.md", "عیب‌یابی MikroTik", "حل خطای Interface، Route، Firewall، VPN و منابع بدون Reset بی‌دلیل",
     (("Torch", "Torch", "ابزار مشاهده جریان ترافیک روی Interface با اثر و محدودیت مشخص"),
      ("Packet Sniffer", "Packet Sniffer", "Capture داخلی RouterOS برای بررسی Packet"),
      ("Supout", "Support Output File", "فایل تشخیصی برای پشتیبانی که ممکن است داده حساس داشته باشد")),
     "Router قابل Ping است ولی ترافیک عبور نمی‌کند؛ Forward، Route، NAT و Connection Tracking با Counter بررسی می‌شوند."),
)


def net_commands(slug: str) -> str:
    extra = {
        "packet-analysis": "sudo tcpdump -ni eth0 host 192.0.2.20\n",
        "tcp-udp-ports": "ss -lntup\nnc -vz 192.0.2.20 554\n",
        "dhcp-dns": "dig camera.example.invalid\nip addr show\n",
        "routing": "ip route show\ntracepath 192.0.2.20\n",
    }.get(slug, "ip addr show\nip route show\nping -c 4 192.0.2.20\n")
    return f"پیش‌نیاز: فرمان‌ها روی میزکار یا میزبان مجاز و با نشانی مستند اجرا شوند. نتیجه مورد انتظار باید پیش از اجرا نوشته شود.\n\n```bash\n{extra}```"


def mik_commands(slug: str) -> str:
    menu = {
        "interfaces-bridge": "/interface print\n/interface bridge print\n/interface bridge port print",
        "ip-addressing": "/ip address print detail\n/ip route print detail",
        "dhcp-dns": "/ip dhcp-server print detail\n/ip dhcp-server lease print\n/ip dns print",
        "routing": "/routing table print\n/routing rule print\n/ip route print detail",
        "nat": "/ip firewall nat print stats",
        "firewall-filter": "/ip firewall filter print stats",
        "vlan": "/interface bridge vlan print\n/interface bridge port print detail",
        "queues-qos": "/queue simple print stats\n/queue tree print stats",
        "wireguard-vpn": "/interface wireguard print detail\n/interface wireguard peers print detail",
        "failover": "/ip route print detail where dst-address=0.0.0.0/0",
        "monitoring-logging": "/log print\n/system resource print\n/system clock print",
        "backup-export-upgrade": "/system package print\n/system resource print\n/export hide-sensitive",
        "netinstall-recovery": "/system routerboard print\n/system resource print",
        "mikrotik-troubleshooting": "/interface print stats\n/ip route print detail\n/ip firewall filter print stats\n/log print",
    }.get(slug, "/system resource print\n/interface print\n/ip address print\n/ip route print")
    return ("پیش‌نیاز: نسخه RouterOS 7 و مسیر مدیریت/OOB ثبت شود. فرمان‌های زیر مشاهده‌ای هستند؛ پیش از هر تغییر از Safe Mode، Export و Rollback استفاده کنید.\n\n"
            f"```routeros\n{menu}\n```")


def build_network() -> tuple[Chapter, ...]:
    calculation = ("برای IPv4 تعداد کل نشانی‌های یک Prefix برابر `2^(32-prefix)` است. برای ظرفیت ویدیو، مجموع Bitrate جریان‌ها با سربار، "
                   "الگوی VBR و ترافیک مدیریتی مقایسه می‌شود. نمونه: ۵۰ جریان ۴ مگابیت‌برثانیه در مدل ساده ۲۰۰ مگابیت‌برثانیه تولید می‌کنند؛ "
                   "این عدد بدون اندازه‌گیری Peak، جهت ترافیک و ظرفیت واقعی Interface معیار طراحی نهایی نیست.")
    out = []
    for filename, title, focus, terms, scenario in NETWORK:
        slug = filename.removesuffix(".md").split("-", 1)[1]
        out.append(Chapter(f"03-networking/{filename}", title, slug, "03-networking", focus,
                           terms + NET_BASE, "تغییر VLAN، IP، Route یا Firewall بدون Backup و مسیر بازگشت می‌تواند سایت را قطع کند.",
                           "Link، Counter، VLAN/MAC، IP/Route، Port و سرویس به‌ترتیب با فرمان مشاهده‌ای و Capture مجاز بررسی می‌شوند.",
                           scenario, ("دوربین", "سوئیچ دسترسی", "روتر سایت", "VMS مرکز"), calculation, net_commands(slug)))
    return tuple(out)


def build_mikrotik() -> tuple[Chapter, ...]:
    calculation = ("محاسبه باید به سناریو متصل باشد: Prefix و Route بر مبنای CIDR، ظرفیت Interface بر مبنای Throughput واقعی و Queue بر مبنای "
                   "ترافیک اندازه‌گیری‌شده تعیین می‌شود. برای ۵۰ دوربین با Bitrate اسمی ۴ مگابیت‌برثانیه، جمع ساده ۲۰۰ مگابیت‌برثانیه است؛ "
                   "Peak، سربار، رمزنگاری، CPU، Duplex و مسیر برگشت جداگانه آزموده می‌شوند.")
    out = []
    for filename, title, focus, terms, scenario in MIKROTIK:
        slug = filename.removesuffix(".md").split("-", 1)[1]
        out.append(Chapter(f"05-mikrotik/{filename}", title, slug, "05-mikrotik", focus,
                           terms + MIK_BASE, "تغییر Remote روی Firewall، Route، Bridge یا VLAN ممکن است دسترسی را فوراً قطع کند؛ Safe Mode و OOB الزامی‌اند.",
                           "Version، Export، Counter، Flagهای پویا، Log و Packet Flow RouterOS 7 پیش و پس از یک تغییر کنترل‌شده مقایسه می‌شوند.",
                           scenario, ("Camera VLAN", "Bridge/Firewall", "WireGuard/Route", "مرکز کنترل"), calculation, mik_commands(slug)))
    return tuple(out)


def main() -> None:
    chapters = build_network() + build_mikrotik()
    for chapter in chapters:
        text = chapter_text(chapter)
        path = DOCS / chapter.path
        path.write_text(text, encoding="utf-8")
        print(f"{path}: {len(text.split())} words")


if __name__ == "__main__":
    main()
