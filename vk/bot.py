from vkbottle import Bot, Keyboard, Callback, GroupEventType
from vkbottle.bot import MessageEvent
from config import WEEK, MATERIALS, TEACHERS
from dotenv import load_dotenv
from os import getenv
from math import ceil
from database.db import get_lesson, track_user, create_db, get_group_by_id, set_group_by_id, reset_user_group, get_active_user, get_last_update, get_lessons_by_teacher
from formatter import format_day, format_search
from parser_run import build_url, is_group_supported
from datetime import datetime, timedelta, date
from log_config import setup_logging
import asyncio
import logging

logger = logging.getLogger(__name__)

load_dotenv()
BOT_TOKEN = getenv("BOT_TOKEN")
ADMIN_ID = getenv("ADMIN_ID")
bot = Bot(BOT_TOKEN)


ITEMS_PER_PAGE = 7

def get_teachers_list():
    """Возвращает отсортированный список кортежей (key, info) для пагинации."""
    return sorted(TEACHERS.items(), key=lambda x: x[1]["short"])

def build_teachers_page_keyboard(page: int = 0):
    teachers = get_teachers_list()
    total_pages = ceil(len(teachers) / ITEMS_PER_PAGE)
    
    page = max(0, min(page, total_pages - 1))
    
    start_idx = page * ITEMS_PER_PAGE
    end_idx = start_idx + ITEMS_PER_PAGE
    page_teachers = teachers[start_idx:end_idx]

    keyboard = Keyboard(inline=True)
    
    # 1. Кнопки преподавателей: по 2 в ряд
    for i, (key, info) in enumerate(page_teachers):
        if i > 0 and i % 2 == 0:
            keyboard.row()
        keyboard.add(
            Callback(info["short"], payload={"cmd": "teacher", "teacher_id": key})
        )
    
    # 2. Ряд навигации (ровно 3 кнопки)
    keyboard.row()
    
    if page > 0:
        keyboard.add(Callback("◀", payload={"cmd": "find_page", "page": page - 1}))
    else:
        keyboard.add(Callback("·", payload={"cmd": "ignore"}))
        
    keyboard.add(Callback(f"{page + 1}/{total_pages}", payload={"cmd": "ignore"}))
    
    if page < total_pages - 1:
        keyboard.add(Callback("▶", payload={"cmd": "find_page", "page": page + 1}))
    else:
        keyboard.add(Callback("·", payload={"cmd": "ignore"}))

    return keyboard.get_json()
async def make_answer(target_date: date, group_name: str):
    day = target_date.weekday()
    if day == 6:
        return "Воскресенье - не учебный день!"
    day = WEEK[target_date.weekday()]
    last_update = get_last_update(group_name)
    target_date = target_date.isoformat()
    schedule = await asyncio.to_thread(get_lesson, str(target_date), group_name)
    if not any(schedule.values()):
        return "Вероятно, произошла ошибка, и расписание для этой группы отсутсвует"
    res = await asyncio.to_thread(format_day, schedule, day, group_name, last_update)
    url = await asyncio.to_thread(build_url, target_date, group_name)
    res = res.replace("{{SOURCE}}", url)
    return res

def build_week_keyboard(target_date: date):
    keyboard = Keyboard(inline=True)
    monday = target_date - timedelta(days=target_date.weekday())
    saturday = monday + timedelta(days=5)
    if target_date > monday:
        prev_date: date = target_date - timedelta(days=1)
        keyboard.add(Callback("◀", payload={"cmd": "week", "date": prev_date.isoformat()}))
    if target_date < saturday:
        next_day: date = target_date + timedelta(days=1)
        keyboard.add(Callback("▶", payload={"cmd": "week", "date": next_day.isoformat()}))
    return keyboard.get_json()

# -- Handler command
@bot.on.message(text=["Начать"])
async def cmd_begin(message):
    text = "\n".join([
        "Привет! Этот бот показывает расписание для выбранной группы.",
        "Показ расписания производится на основе данных с сайта БТИ.",
        "Актуализация расписания в боте происходит каждые 6 часов, начиная с полуночи текущего дня."
        "Для начала работы с ботом в ответном сообщении введи свою группу.",
        "Вводи её официальное название, соблюдая регистр, например, ИСТ-61, КТМ-61 и т.д."
    ])
    await message.answer(text)


@bot.on.message(text=["start", "Start"])
async def hello(message):
    await asyncio.to_thread(track_user, message.from_id)
    text = "\n".join([
        "Бот показывает расписание для любых групп Инженерного и Технологического факультетов",
        "======",
        "Today, today, td, Td -> расписание на сегодня",
        "Tomorrow, tomorrow, tm, Tm -> расписание на завтра",
        "Week, week, wk, Wk -> расписание на неделю (при выполнении команды в сб/вс - будет показано расписание на следующую неделю)",
        "Find <фамилия>, find <фамилия> -> поиск пар по преподавателю на текущей неделе (например, Find Дегальцева)",
        "======",
        "Change, change, cg, Cg -> сбросить текущую группу и задать новую",
        "mt, Mt, materials, Materials -> ссылки на учебники и методички"
    ])
    await message.answer(text)

@bot.on.message(text=["Change", "change", "cg", "Cg"])
async def cmd_change(message):
    await asyncio.to_thread(track_user, message.from_id)
    await asyncio.to_thread(reset_user_group, message.from_id)
    await message.answer("Текущая группа сброшена. Напиши название группы, для которой ты хочешь получить расписание")

@bot.on.message(text=["Today", "today", "td", "Td"])
async def cmd_td(message):
    await asyncio.to_thread(track_user, message.from_id)
    target_date = datetime.now().date()
    group_name = await asyncio.to_thread(get_group_by_id, message.from_id)
    if group_name is None:
        await message.answer("Сначала выбери группу")
        return
    res = await make_answer(target_date, group_name) 
    await message.answer(res)

@bot.on.message(text=["Tomorrow", "tomorrow", "tm", "Tm"])
async def cmd_tm(message):
    await asyncio.to_thread(track_user, message.from_id)
    target_date = datetime.now().date() + timedelta(days=1)
    group_name = await asyncio.to_thread(get_group_by_id, message.from_id)
    if group_name is None:
        await message.answer("Сначала выбери группу")
        return
    res = await make_answer(target_date, group_name) 
    await message.answer(res)

@bot.on.message(text=["week", "wk", "Wk", "Week"])
async def cmd_week(message):
    await asyncio.to_thread(track_user, message.from_id)
    today: date = date.today()
    if today.weekday() in (4, 5, 6):
        today = (today - timedelta(days=today.weekday())) + timedelta(days=7)
    else:
        today = today - timedelta(days=today.weekday())
    group_name = await asyncio.to_thread(get_group_by_id, message.from_id)
    if group_name is None:
        await message.answer("Сначала выбери группу")
        return
    text = await make_answer(today, group_name)
    keyboard = build_week_keyboard(today)
    await message.answer(text, keyboard=keyboard)


@bot.on.message(text=["Find", "find", "fd", "Fd"])
async def cmd_find_menu(message):
    await asyncio.to_thread(track_user, message.from_id)
    group_name = await asyncio.to_thread(get_group_by_id, message.from_id)
    if group_name is None:
        await message.answer("Сначала выбери группу (напиши её название)")
        return
    
    keyboard = build_teachers_page_keyboard(0)
    await message.answer("Выбери преподавателя (листай кнопками ◀ ▶):", keyboard=keyboard)

@bot.on.message(text=["Mt", "mt", "materials", "Materials"])
async def cmd_materials(message):
    await asyncio.to_thread(track_user, message.from_id)
    text = []
    for lesson in MATERIALS:
        text.append(": ".join([lesson, MATERIALS[lesson]]))
        text.append("\n")
    await message.answer("".join(text))

# -- Admin command
@bot.on.message(text=["Stat", "stat"])
async def cmd_stat(message):
    if str(message.from_id) == ADMIN_ID:
        info_week = get_active_user(7)
        info_three_days = get_active_user(3)
        info_all = get_active_user(10**6)
        text = "\n".join([f"За последнюю неделю активных пользователей - {len(info_week)}", 
                          f"За последние три дня активных пользователей - {len(info_three_days)}",
                          f"Всего пользовавшихся - {len(info_all)}"])
        await message.answer(text)
    else:
        await message.answer("Данная команда является административной")

# -- Handler event
@bot.on.raw_event(GroupEventType.MESSAGE_EVENT, dataclass=MessageEvent)
async def handle_event(event: MessageEvent):
    cmd = event.payload.get("cmd")
    if cmd == "ignore":
        return
    if cmd == "week":
        await event.ctx_api.messages.send_message_event_answer(
            event_id=event.event_id,
            user_id=event.user_id,
            peer_id=event.peer_id,
        )
        group_name = await asyncio.to_thread(get_group_by_id, event.user_id)
        if group_name is None:
            return
        target_date: date = date.fromisoformat(event.payload.get("date"))
        text = await make_answer(target_date, group_name)
        keyboard = build_week_keyboard(target_date)
        await event.edit_message(text, keyboard=keyboard)
    elif cmd == "find_page":
        await event.ctx_api.messages.send_message_event_answer(
            event_id=event.event_id,
            user_id=event.user_id,
            peer_id=event.peer_id,
        )
        page = event.payload.get("page", 0)
        keyboard = build_teachers_page_keyboard(page)
        await event.edit_message("Выбери преподавателя (листай кнопками ◀ ▶):", keyboard=keyboard)

    elif cmd == "teacher":
        await event.ctx_api.messages.send_message_event_answer(
            event_id=event.event_id,
            user_id=event.user_id,
            peer_id=event.peer_id,
        )
        
        teacher_key = event.payload.get("teacher_id")
        info = TEACHERS.get(teacher_key)
        if not info:
            return

        lessons = await asyncio.to_thread(
            get_lessons_by_teacher, 
            date.today().isoformat(), 
            info["query"]
        )

        schedule_text = await asyncio.to_thread(format_search, lessons, info["query"])

        header = f"👤 {info['name']}\n"
        if info["email"]:
            header += f"📧 {info['email']}\n"
        header += "----\n"
        
        full_text = header + schedule_text

        if len(full_text) > 4000:
            for i in range(0, len(full_text), 4000):
                await event.answer(full_text[i:i+4000])
        else:
            await event.edit_message(full_text, keyboard=None)

@bot.on.message()
async def handler(message):
    if not message.text:
        return
    user_id = message.from_id
    await asyncio.to_thread(track_user, user_id)
    if await asyncio.to_thread(get_group_by_id, user_id):
        return
    else:
        if await asyncio.to_thread(is_group_supported, message.text.strip()):
            group_name = message.text.strip()
            await asyncio.to_thread(set_group_by_id, user_id, group_name)
            await message.answer(f"Записал! Твоя группа - {group_name}. Введи Start или start (без / в начале) для просмотра доступных команд")
        else:
            await message.answer("Такая группа не найдена, либо к тебе ни привязана никакая группа. Попробуй ввести свою группу ещё раз, соблюдая регистр, например, ИСТ-61")

    
    
if __name__ == "__main__":
    setup_logging()
    create_db()
    logger.info("Бот запущен")
    bot.run()