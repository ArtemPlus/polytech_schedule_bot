import logging
from config import BELL_TIMES, MONTH, WEEK
from datetime import date, datetime
from parser_run import current_this_week

logger = logging.getLogger(__name__)

def append_info_about_pair(lines, pair):    
    lines.append(f"{pair['number']}. {BELL_TIMES[pair['number']]} - {pair['subject']}")
    if pair["subgroup"] is not None:
        lines.append(f"   • Подгруппа: {pair['subgroup']}")
    lines.append(f"   • Тип: {pair["type"]}")
    lines.append(f"   • Препод: {pair['teacher']}")
    lines.append(f"   • Кабинет: {pair['cabinet']}")
    if str(pair["number"]) != "8":
        lines.append(" ")

def format_day(lessons: list[dict], day: str, group_name, last_update):
    try:
        day_lesson = lessons[day]
        lines = []
        date_today = day_lesson[0]["date"]
        last_update = datetime.fromisoformat(str(last_update[0]))
        normal_date_today = date.fromisoformat(date_today)
        lines.append(f"📅 {day} - {normal_date_today.day} {MONTH[normal_date_today.month]} {normal_date_today.year}")
        lines.append(f"📚 Учебная неделя - {current_this_week(normal_date_today)}")
        lines.append(f"👥 Учебная группа - {group_name}")
        lines.append(f"📌 Расписание актуально на {last_update.day} {MONTH[last_update.month]} {last_update.strftime('%H:%M')}")
        lines.append("----")
        for pair in day_lesson:
            if pair["subject"] is None:
                lines.append(f"{pair['number']}. {BELL_TIMES[pair['number']]} - ❌ Пары нет")
                if str(pair["number"]) != "8":
                    lines.append(" ")
            else:
                append_info_about_pair(lines, pair)
    except Exception:
        logger.exception("Форматтер упал для группы %s (день %s)", group_name, day)
        return "Произошла ошибка при оформлении расписания, попробуй позже"
    lines.append("----")
    lines.append("Посмотреть оригинал расписания на сайте БТИ - {{SOURCE}}")
    return "\n".join(lines)

def format_search(lessons, teacher_query=None):
    if not lessons:
        if teacher_query:
            return f"🔎 По запросу «{teacher_query}» пар на этой неделе не найдено."
        return "Пар не найдено."

    lines = []
    if teacher_query:
        lines.append(f"🔎 Поиск по преподавателю: {teacher_query}")
        lines.append("----")
    
    current_date = None
    for lesson in lessons:
        if lesson["date"] != current_date:
            current_date = lesson["date"]
            d = date.fromisoformat(current_date)
            
            if lines: 
                lines.append("")
            
            day_name = WEEK[d.weekday()] 
            lines.append(f"📅 {day_name} - {d.day} {MONTH[d.month]} {d.year}")
            lines.append("----")
            
        num = lesson["number"]
        time_str = BELL_TIMES.get(num, "??:??-??:??")
        
        subject = lesson["subject"] or "❌ Пары нет"
        lines.append(f"{num}. {time_str} - {subject}")
        
        if lesson["subject"]: 
            if lesson["subgroup"] is not None:
                lines.append(f"   • Подгруппа: {lesson['subgroup']}")
            lines.append(f"   • Группа: {lesson['group_name']}")
            lines.append(f"   • Тип: {lesson['type']}")
            lines.append(f"   • Препод: {lesson['teacher']}")
            lines.append(f"   • Кабинет: {lesson['cabinet']}")
        else:
            pass 
            
        lines.append(" ")
    return "\n".join(lines)

# if __name__ == "__main__":
#     from datetime import date
#     from database.db import get_lessons_by_teacher

#     query = "Павлова"
#     lessons = get_lessons_by_teacher(date.today().isoformat(), query)
#     print(format_search(lessons, query))