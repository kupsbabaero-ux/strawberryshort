import datetime
import xml.etree.ElementTree as ET
from pathlib import Path

CHANNEL_ID = "strawberry-shortcake"
CHANNEL_NAME = "Strawberry Shortcake"
CHANNEL_ICON = "https://example.com/strawberry-shortcake.png"  # optional

TIMEZONE_OFFSET = "+0800"  # PHT (UTC+8)

# 12-hour schedule format (start_hour_24, duration_hours, title)
DAILY_SCHEDULE = [
    (0, 1, "Strawberry Shortcake"),
    (1, 1, "Strawberry Shortcake"),
    (2, 1, "Strawberry Shortcake"),
    (3, 1, "Strawberry Shortcake"),
    (4, 1, "Strawberry Shortcake"),
    (5, 1, "Strawberry Shortcake"),
    (6, 1, "Strawberry Shortcake"),
    (7, 1, "Strawberry Shortcake"),
    (8, 1, "Strawberry Shortcake"),
    (9, 1, "Strawberry Shortcake"),
    (10, 1, "Strawberry Shortcake"),
    (11, 1, "Strawberry Shortcake"),
    (12, 1, "Strawberry Shortcake"),
    (13, 1, "Strawberry Shortcake"),
    (14, 1, "Strawberry Shortcake"),
    (15, 1, "Strawberry Shortcake"),
    (16, 1, "Strawberry Shortcake"),
    (17, 1, "Strawberry Shortcake"),
    (18, 1, "Strawberry Shortcake"),
    (19, 1, "Strawberry Shortcake"),
    (20, 1, "Strawberry Shortcake"),
    (21, 1, "Strawberry Shortcake"),
    (22, 1, "Strawberry Shortcake"),
    (23, 1, "Strawberry Shortcake"),
]


def fmt_xmltv(dt: datetime.datetime) -> str:
    return dt.strftime("%Y%m%d%H%M%S") + f" {TIMEZONE_OFFSET}"


def main() -> None:
    tz = datetime.timezone(datetime.timedelta(hours=8))
    now_local = datetime.datetime.now(tz)
    day_start = now_local.replace(hour=0, minute=0, second=0, microsecond=0)

    tv = ET.Element("tv", attrib={"generator-info-name": "strawberry-epg-action"})

    ch = ET.SubElement(tv, "channel", attrib={"id": CHANNEL_ID})
    display = ET.SubElement(ch, "display-name")
    display.text = CHANNEL_NAME
    icon = ET.SubElement(ch, "icon", attrib={"src": CHANNEL_ICON})
    icon.attrib["width"] = "512"

    for start_hour, duration_hours, title_text in DAILY_SCHEDULE:
        start_dt = day_start + datetime.timedelta(hours=start_hour)
        stop_dt = start_dt + datetime.timedelta(hours=duration_hours)

        prog = ET.SubElement(
            tv,
            "programme",
            attrib={
                "start": fmt_xmltv(start_dt),
                "stop": fmt_xmltv(stop_dt),
                "channel": CHANNEL_ID,
            },
        )
        title = ET.SubElement(prog, "title", attrib={"lang": "en"})
        title.text = title_text

    out_path = Path("epg/strawberry-shortcake.xml")
    out_path.parent.mkdir(parents=True, exist_ok=True)

    tree = ET.ElementTree(tv)
    ET.indent(tree, space="  ")
    tree.write(out_path, encoding="utf-8", xml_declaration=True)


if __name__ == "__main__":
    main()
