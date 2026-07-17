"""Create the stage-one handbook structure and draft chapter placeholders.

This script is intentionally deterministic: rerunning it only creates missing files.
Completed chapters and manually edited files are never overwritten.
"""

from __future__ import annotations

from datetime import date
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"

VOLUMES: dict[str, tuple[str, list[str]]] = {
    "00-introduction": ("مقدمه", [
        "01-how-to-use-this-book.md", "02-field-engineer-role.md", "03-safety-scope.md",
    ]),
    "01-electrical-electronics": ("برق، الکترونیک و ایمنی", [
        "01-electrical-basics.md", "02-ac-dc-frequency.md", "03-power-energy-power-factor.md",
        "04-electrical-safety.md", "05-earthing-bonding.md", "06-protection-devices.md",
        "07-multimeter-clamp-meter.md", "08-electronic-components.md", "09-power-supplies.md",
        "10-noise-emi-esd.md", "11-electrical-troubleshooting.md",
    ]),
    "02-cabling-infrastructure": ("کابل و زیرساخت فیزیکی", [
        "01-electrical-cables.md", "02-cable-sizing-voltage-drop.md", "03-ethernet-cables.md",
        "04-cable-shielding.md", "05-outdoor-cabling.md", "06-rj45-termination.md",
        "07-patch-panel-keystone.md", "08-coaxial-cables.md", "09-fiber-optic-basics.md",
        "10-fiber-connectors-splicing.md", "11-fiber-testing-otdr.md", "12-rack-cabinet.md",
        "13-cabling-troubleshooting.md",
    ]),
    "03-networking": ("شبکه", [
        "01-network-fundamentals.md", "02-osi-tcp-ip.md", "03-ethernet-mac-arp.md",
        "04-ipv4-addressing.md", "05-subnetting.md", "06-tcp-udp-ports.md", "07-dhcp-dns.md",
        "08-switching-vlan-stp.md", "09-routing.md", "10-nat-firewall.md", "11-poe.md",
        "12-qos-video-traffic.md", "13-vpn-remote-access.md", "14-wireless-radio-links.md",
        "15-network-security.md", "16-packet-analysis.md", "17-network-troubleshooting.md",
    ]),
    "04-linux-server": ("Linux و سرور", [
        "01-linux-basics.md", "02-filesystem-navigation.md", "03-users-permissions.md",
        "04-processes-services.md", "05-package-management.md", "06-linux-networking.md",
        "07-ssh-remote-access.md", "08-logs-journalctl.md", "09-storage-filesystems.md",
        "10-time-ntp.md", "11-firewall-security.md", "12-monitoring-performance.md",
        "13-backup-restore.md", "14-database-service-basics.md", "15-linux-troubleshooting.md",
    ]),
    "05-mikrotik": ("MikroTik", [
        "01-routeros-introduction.md", "02-winbox-cli-safe-mode.md", "03-interfaces-bridge.md",
        "04-ip-addressing.md", "05-dhcp-dns.md", "06-routing.md", "07-nat.md",
        "08-firewall-filter.md", "09-vlan.md", "10-queues-qos.md", "11-wireguard-vpn.md",
        "12-failover.md", "13-monitoring-logging.md", "14-backup-export-upgrade.md",
        "15-netinstall-recovery.md", "16-mikrotik-troubleshooting.md",
    ]),
    "06-cameras-video": ("دوربین، ویدیو، NVR و VMS", [
        "01-camera-types.md", "02-image-sensors.md", "03-lens-focal-length-fov.md",
        "04-exposure-shutter-gain.md", "05-wdr-blc-hlc-ir.md", "06-resolution-fps-bitrate.md",
        "07-h264-h265-gop.md", "08-rtsp-onvif.md", "09-nvr-dvr-vms.md",
        "10-storage-calculation.md", "11-time-synchronization.md", "12-outdoor-installation.md",
        "13-camera-security.md", "14-camera-troubleshooting.md",
    ]),
    "07-ocr-anpr-speed": ("OCR، ANPR و کنترل سرعت", [
        "01-ocr-fundamentals.md", "02-anpr-pipeline.md", "03-image-preprocessing.md",
        "04-plate-detection-segmentation.md", "05-confidence-errors.md",
        "06-anpr-camera-positioning.md", "07-speed-measurement-basics.md", "08-radar-doppler.md",
        "09-lidar.md", "10-loop-detectors-triggers.md", "11-evidence-generation.md",
        "12-calibration-validation.md", "13-time-lane-synchronization.md",
        "14-weather-night-challenges.md", "15-ocr-anpr-troubleshooting.md",
    ]),
    "08-its-system-design": ("معماری ITS", [
        "01-its-overview.md", "02-roadside-site-architecture.md", "03-power-design.md",
        "04-network-design.md", "05-fiber-backhaul.md", "06-server-ocr-database.md",
        "07-monitoring-logging.md", "08-security-hardening.md", "09-redundancy-failover.md",
        "10-environmental-protection.md", "11-documentation-asset-management.md",
        "12-complete-reference-design.md",
    ]),
    "09-troubleshooting": ("عیب‌یابی", [
        "01-troubleshooting-methodology.md", "02-electrical-scenarios.md", "03-cabling-scenarios.md",
        "04-network-scenarios.md", "05-fiber-scenarios.md", "06-poe-scenarios.md",
        "07-linux-scenarios.md", "08-mikrotik-scenarios.md", "09-camera-scenarios.md",
        "10-nvr-vms-scenarios.md", "11-ocr-anpr-scenarios.md",
        "12-outdoor-environment-scenarios.md", "13-end-to-end-scenarios.md",
    ]),
    "10-maintenance-documentation": ("نگهداری و مستندسازی", [
        "01-installation-checklist.md", "02-commissioning-checklist.md", "03-acceptance-testing.md",
        "04-daily-weekly-maintenance.md", "05-monthly-seasonal-maintenance.md",
        "06-incident-report.md", "07-root-cause-analysis.md", "08-network-documentation.md",
        "09-cable-labeling.md", "10-backup-configuration.md", "11-spare-parts-inventory.md",
    ]),
    "11-interview": ("مصاحبه", [
        "01-hr-introduction.md", "02-resume-defense.md", "03-electrical-interview.md",
        "04-cabling-interview.md", "05-network-interview.md", "06-linux-interview.md",
        "07-mikrotik-interview.md", "08-camera-interview.md", "09-ocr-anpr-interview.md",
        "10-troubleshooting-interview.md", "11-behavioral-interview.md",
        "12-pressure-interview.md", "13-final-mock-interview.md",
    ]),
    "12-practical-labs": ("آزمایشگاه‌های عملی", [
        "01-tools-lab.md", "02-rj45-lab.md", "03-multimeter-lab.md", "04-ip-subnet-lab.md",
        "05-vlan-lab.md", "06-packet-capture-lab.md", "07-linux-service-lab.md",
        "08-linux-network-lab.md", "09-mikrotik-internet-lab.md", "10-mikrotik-firewall-lab.md",
        "11-mikrotik-vpn-lab.md", "12-camera-nvr-lab.md", "13-rtsp-onvif-lab.md",
        "14-poe-troubleshooting-lab.md", "15-fiber-testing-lab.md",
        "16-anpr-configuration-lab.md", "17-end-to-end-capstone.md",
    ]),
}

PERSIAN_TITLES = {
    "electrical-basics": "مبانی برق",
    "electrical-safety": "ایمنی برق",
    "multimeter-clamp-meter": "مولتی‌متر و کلمپ‌متر",
    "ethernet-cables": "کابل شبکه",
    "network-fundamentals": "مفاهیم پایه شبکه",
}


def human_title(filename: str) -> str:
    slug = filename.removesuffix(".md").split("-", 1)[-1]
    return PERSIAN_TITLES.get(slug, slug.replace("-", " ").title())


def front_matter(title: str, slug: str, chapter: int, section: str, status: str) -> str:
    return f'''---
title: "{title}"
slug: {slug}
chapter: {chapter}
section: {section}
description: "راهنمای کاربردی {title} برای سامانه‌های ITS"
keywords:
  - ITS
  - {slug}
difficulty: beginner-to-intermediate
estimated_time: "90 minutes"
prerequisites: []
last_updated: "{date.today().isoformat()}"
status: {status}
---
'''


def draft(title: str, slug: str, chapter: int, section: str) -> str:
    return front_matter(title, slug, chapter, section, "draft") + f'''
# {title}

> [!NOTE]
> این فصل در برنامهٔ تدوین قرار دارد و هنوز کامل نیست. وضعیت معتبر آن `draft` است.

## دامنه فصل

در نسخهٔ کامل، این فصل مفاهیم پایه، جزئیات تخصصی، کاربرد در سایت‌های کنار جاده، مثال عددی، سناریوی عیب‌یابی، نکات ایمنی، پرسش‌های مصاحبه و تمرین عملی را پوشش خواهد داد.

## موضوعات برنامه‌ریزی‌شده

- تعریف‌ها و واژگان کلیدی
- طراحی و اجرای مرتبط با دوربین کنترل سرعت و ANPR
- شرایط Outdoor، محدودیت‌های سازنده و ملاحظات ایمنی
- روش اندازه‌گیری، اعتبارسنجی و مستندسازی
- خطاهای رایج و مسیر عیب‌یابی مبتنی بر شواهد
- پرسش‌های مصاحبه و آزمایشگاه عملی

## معیار تکمیل

این فایل تنها زمانی `complete` می‌شود که تمام بخش‌های اجباری، مثال‌ها، جدول‌ها، دیاگرام، سناریوها و پرسش‌های تعیین‌شده در راهنمای مشارکت را داشته باشد و اعتبارسنجی پروژه را بگذراند.
'''


def index_page(section: str, title: str, files: list[str]) -> str:
    items = "\n".join(f"- [{human_title(f)}]({f}) — Draft" for f in files)
    return front_matter(title, f"{section}-index", 0, section, "draft") + f'''
# {title}

این جلد بخشی از «راهنمای جامع مهندس میدانی سامانه‌های ITS» است. فصل‌ها به‌ترتیب پیشنهادی زیر تدوین می‌شوند:

{items}

> [!WARNING]
> وجود لینک به معنی کامل‌بودن فصل نیست؛ وضعیت معتبر هر فصل در Front Matter و `PROGRESS.md` ثبت می‌شود.
'''


def main() -> None:
    for rel in ("assets/images", "assets/diagrams", "assets/tables", "assets/attachments",
                "docs/stylesheets", "docs/javascripts", "build"):
        (ROOT / rel).mkdir(parents=True, exist_ok=True)
    for section, (title, files) in VOLUMES.items():
        folder = DOCS / section
        folder.mkdir(parents=True, exist_ok=True)
        idx = folder / "index.md"
        if not idx.exists():
            idx.write_text(index_page(section, title, files), encoding="utf-8")
        for number, filename in enumerate(files, 1):
            path = folder / filename
            if path.exists():
                continue
            slug = filename.removesuffix(".md").split("-", 1)[-1]
            path.write_text(draft(human_title(filename), slug, number, section), encoding="utf-8")


if __name__ == "__main__":
    main()
