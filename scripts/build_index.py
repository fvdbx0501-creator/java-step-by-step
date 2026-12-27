#!/usr/bin/env python3
"""Build a GitHub-friendly table of contents and previous/next links."""
from pathlib import Path
import re
import argparse
root=Path(__file__).resolve().parents[1]
levels=[("01-beginner","Старт с нуля",8,"Первые программы, ввод, условия, циклы, методы и калькулятор."),
        ("02-core","Основы Java",16,"Массивы, строки, классы, ООП, исключения и коллекции."),
        ("03-advanced","Уверенная Java",32,"Generics, коллекции, Stream API, файлы, время и тестирование."),
        ("04-pro","Продвинутая Java",64,"Проектирование, многопоточность, HTTP, архитектура и завершение проекта.")]
parser=argparse.ArgumentParser()
parser.add_argument("--levels",type=int,choices=range(1,5),default=4,help="Количество полностью готовых уровней")
args=parser.parse_args()
levels=levels[:args.levels]
marker="<!-- COURSE_NAV -->"
end="<!-- /COURSE_NAV -->"
pages=[]
for dir,title,count,desc in levels:
    paths=[root/"lessons"/dir/f"{i:02}.md" for i in range(1,count+1)]
    for p in paths:
        if not p.is_file(): raise SystemExit(f"Нет урока: {p.relative_to(root)}")
        m=re.search(r"^#\s+(.+)$",p.read_text(),re.M)
        if not m: raise SystemExit(f"Нет заголовка: {p}")
        pages.append((p,m.group(1).strip()))
for i,(p,title) in enumerate(pages):
    parts=[]
    if i: parts.append(f"[← Предыдущий]({__import__('os').path.relpath(pages[i-1][0],p.parent)})")
    parts.append("[Оглавление](../../README.md)")
    if i+1<len(pages): parts.append(f"[Следующий →]({__import__('os').path.relpath(pages[i+1][0],p.parent)})")
    old=re.sub(r"\n?"+re.escape(marker)+r".*?"+re.escape(end)+r"\n?","",p.read_text(),flags=re.S).rstrip()
    p.write_text(old+"\n\n"+marker+"\n"+" · ".join(parts)+"\n"+end+"\n")
lines=["# Java: шаг за шагом","",f"**{len(pages)} из 120 уроков опубликовано · Java 21 · на русском**" if len(pages)<120 else "**120 уроков на русском · Java 21 · от первой строки к самостоятельным проектам**",
       "","Курс для тех, кто никогда не программировал. Не нужно знать английские термины заранее: они объясняются там, где появляются.",
       "","## Как учиться","",
       "1. Начни с [первого урока](lessons/01-beginner/01.md).",
       "2. Прочитай объяснение, набери пример руками и запусти.",
       "3. Выполни задание до открытия решения. Если застрял, начни с подсказки.",
       "4. Переходи дальше, когда можешь объяснить свой код и изменить его.",
       "","Ориентир — 30–60 минут в день. Сложные уроки и проекты можно разбивать на несколько занятий.",
       "","## Перед началом","",
       "Установи JDK 21 (не только среду запуска), проверь команды `java -version` и `javac -version`. Подробности — в первом уроке.",
       "Сохраняй каждый самостоятельный пример в отдельной папке как `Main.java` и запускай из терминала:","","```bash","javac --release 21 -encoding UTF-8 Main.java","java Main","```","",
       "Java и JavaScript — разные языки. Этот курс именно о Java, включая основы серверной разработки, а не о дизайне веб-страниц.",
       "","## Оглавление",""]
offset=0
for level_no,(dir,title,count,desc) in enumerate(levels,1):
    lines += [f"### Уровень {level_no}. {title} ({count} страниц{'ы' if count in (32,64) else ''})","",desc,""]
    for p,t in pages[offset:offset+count]:
        lines.append(f"- [{t}]({p.relative_to(root).as_posix()})")
    offset+=count
    lines.append("")
if args.levels<4:
    lines += ["Остальные уровни готовятся: 16, 32 и 64 страницы соответственно.",""]
lines += ["## Источники и документация","",
          "- [Dev.java — обучение Java](https://dev.java/learn/)",
          "- [Документация JDK 21](https://docs.oracle.com/en/java/javase/21/)",
          "- [Справочник API Java 21](https://docs.oracle.com/en/java/javase/21/docs/api/index.html)",
          "- [Спецификация языка Java 21](https://docs.oracle.com/javase/specs/jls/se21/html/)",
          "","## Проверка примеров","",
          "Автоматическая проверка компилирует самостоятельные блоки Java в изолированных папках. Для запуска локально: `python3 scripts/check_examples.py`.",
          "","Если обнаружишь неточность, открой Issue с номером урока, ожидаемым и фактическим результатом."]
(root/"README.md").write_text("\n".join(lines)+"\n")
print(f"Оглавление: {len(pages)} уроков")
