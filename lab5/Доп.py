import re

with open("task_add.txt", "r", encoding="utf-8") as file:
    text = file.read()

pattern_date = (
    r"(?<![A-Za-z0-9])"  # Chan chu cai tieng Anh hoac chu so ngay truoc ngay.
    r"(?:\d{2}[-/.]\d{2}[-/.]\d{4}|"  # Mo nhom khong bat va khop ngay-thang-nam. Dau | nghia la hoac.
    r"\d{4}[-/.]\d{2}[-/.]\d{2})"  # Khop nam-thang-ngay roi dong nhom. Moi [-/.] cho phep -, / hoac .
    r"(?![A-Za-z0-9])"  # Chan chu cai tieng Anh hoac chu so ngay sau ngay.
)

dates = re.findall(pattern_date, text)

for date in dates:
    print(date)

print("Всего найдено дат:", len(dates))
pattern_name = r"(?<![A-Za-z0-9])([\w#()-]{3,}\.[A-Za-z0-9]+)(?![A-Za-z0-9])"

files = re.findall(pattern_name, text)

for name in files:
    print(name)

print("Всего найдено файлов:", len(files))

pattern_phone = r"(?<![A-Za-z0-9])\+\d[\d()-]{9,}\d(?![A-Za-z0-9])"

phones = re.findall(pattern_phone, text)

for phone in phones:
    print(phone)

print("Всего найдено телефонов:", len(phones))
if len(dates) == 5 and len(files) == 5 and len(phones) == 5:
    print("Все 15 элементов найдены!")
else:
    print("Найдены не все элементы!")