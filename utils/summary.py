import sys
import xml.etree.ElementTree as ET
from datetime import UTC, datetime

print("# Результаты последнего прогона\n")
print(f"Сформировано: {datetime.now(UTC):%d.%m.%Y %H:%M} UTC\n")
print("| Тест | Результат |\n|---|---|")
for case in ET.parse(sys.argv[1]).iter("testcase"):
    tags = {child.tag for child in case}
    if tags & {"failure", "error"}:
        status = "Упал"
    elif "skipped" in tags:
        status = "Пропущен"
    else:
        status = "Пройден"
    print(f"| {case.get('name')} | {status} |")
