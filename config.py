from pathlib import Path
from json import loads
from datetime import date

BELL_TIMES = {
    1: ("8.00-9.30"),
    2: ("9.40-11.10"),
    3: ("11.20-12.50"),
    4: ("13.30-15.00"),
    5: ("15.10-16.40"),
    6: ("16.50-18.20"),
    7: ("18.30-20.00"),
    8: ("20.10-21.40"),
}

WEEK = ["Понедельник", "Вторник", "Среда", "Четверг", "Пятница", "Суббота"]
MONTH = {
    1: "января", 2: "февраля", 3: "марта", 4: "апреля",
    5: "мая", 6: "июня", 7: "июля", 8: "августа",
    9: "сентября", 10: "октября", 11: "ноября", 12: "декабря",
}

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "database" / "database.db"
BASE_URL = "http://db.biysk.secna.ru/schedule/schedule.test_r.timetable_teacher?"

with open(BASE_DIR/"groups.json", encoding="UTF-8") as file:
    GROUP_LIST = loads(file.read().strip())

ROOMS = {
    "01Б", "02Б",
    "101Б", "103Б", "105А", "110Б", "111Б", "117Б", "117/2Б", "119-I-Б",
    "201Б", "216А", "217А", "218А", "219А", "224А", "227А", "222Б",
    "301Б", "303/3Б", "306Б", "307Б", "308Б", "310Б", "312Б", "314-I-Б", 
    "313Б", "315Б", "316-I-Б", "317Б", "324Б", "313(315)Б", "303/1Б", "322Б",
    "325А", "326А", "326Б", "328А", "331А", "334А",
    "401Б", "402Б", "403-I-Б", "403Б", "406Б", "410Б", "411Б",
    "412Б", "413Б", "416Б", "417Б", "418Б", "420Б",
    "436А", "437А", "440А", "442А", "444А", "446А", "447А", "450А", "451А",
    "Спортзал", "317/1Б", "319/1Б", "322/1Б", "404/1Б", "416/1Б", "407/1Б", "104Б", "105Б", "Горная","335А", "411Б,416Б,417Б", "409Б,411Б", "Военно-учебный", "409Б", "313/1Б"
}

SEMESTR_START = date(2026, 8, 31)
MATERIALS = {"Вышмат. Клетеник": "https://lib.ysu.am/disciplines_bk/d108c870d37d60bb70389462b4bfc171.pdf",
             "ОРГ. Методичка": "https://disk.yandex.ru/i/bUOZcjt7SKwrcw",
             "История России. Методичка": "https://disk.yandex.ru/i/f0V2dCNn8rh97g",
             "История России. Учебник": "https://фумо05.рф/edumat/CH/CH01/Petrov_History_Russia.pdf?ysclid=muzpp71i7e495997627",
             "Английский. Учебник Андрианова": "https://disk.yandex.ru/i/JzlBx9Guvvv7mA"}

TEACHERS = {
    "pavlova_nv": {
        "short": "Павлова",
        "name": "Павлова Наталья Валерьевна",
        "email": "pnv@bti.secna.ru",
        "query": "Павлова"
    },
    "clueva_vv": {
        "short": "Клюева",
        "name": "Клюева Юлия Викторовна",
        "email": "inyaz@bti.secna.ru",
        "query": "Клюева"
    },
    "elesina_vv": {
        "short": "Елесина",
        "name": "Елесина Виктория Васильевна",
        "email": "viva@bti.secna.ru",
        "query": "Елесина"
    },
    "cyganok_sn": {
        "short": "Цыганок",
        "name": "Цыганок Сергей Николаевич",
        "email": "grey@bti.secna.ru",
        "query": "Цыганок"
    },
    "abramenko_ds": {
        "short": "Абраменко",
        "name": "Абраменко Денис Сергеевич",
        "email": "ades@bti.secna.ru",
        "query": "Абраменко"
    },
    "balakhnina_av": {
        "short": "Балахнина",
        "name": "Балахнина Анастасия Владимировна",
        "email": "balahnina.av@bti.secna.ru",
        "query": "Балахнина"
    },
    "barsukov_ar": {
        "short": "Барсуков А.Р.",
        "name": "Барсуков Александр Романович",
        "email": "barsukov.ar@bti.secna.ru",
        "query": "Барсуков А.Р."
    },
    "barsukov_rv": {
        "short": "Барсуков Р.В.",
        "name": "Барсуков Роман Владиславович",
        "email": "roman@bti.secna.ru",
        "query": "Барсуков Р.В."
    },
    "bubareva_oa": {
        "short": "Бубарева",
        "name": "Бубарева Олеся Александровна",
        "email": "angel@bti.secna.ru",
        "query": "Бубарева"
    },
    "vereshchagin_al": {
        "short": "Верещагин А.Л.",
        "name": "Верещагин Александр Леонидович",
        "email": "val@bti.secna.ru",
        "query": "Верещагин А.Л."
    },
    "degaltseva_ea": {
        "short": "Дегальцева",
        "name": "Дегальцева Екатерина Александровна",
        "email": "katerina3310@yandex.ru",
        "query": "Дегальцева"
    },
    "detyarev_aa": {
        "short": "Дегтярев",
        "name": "Дегтярев Александр Александрович",
        "email": "fvs@bti.secna.ru", 
        "query": "Дегтярев"
    },
    "demin_aa": {
        "short": "Дёмин",
        "name": "Дёмин Андрей Александрович",
        "email": "demin.aa@bti.secna.ru",
        "query": "Дёмин"
    },
    "eremin_am": {
        "short": "Ерёмин",
        "name": "Ерёмин Александр Михайлович",
        "email": "eremin.am@bti.secna.ru",
        "query": "Ерёмин"
    },
    "zhdanov_aa": {
        "short": "Жданов",
        "name": "Жданов Алексей Александрович",
        "email": "",  
        "query": "Жданов"
    },
    "zabirova_ga": {
        "short": "Забирова",
        "name": "Забирова Галина Александровна",
        "email": "", 
        "query": "Забирова"
    },
    "kazantsev_ag": {
        "short": "Казанцев",
        "name": "Казанцев Александр Геннадьевич",
        "email": "", 
        "query": "Казанцев"
    },
    "kitaeva_lv": {
        "short": "Китаева",
        "name": "Китаева Людмила Владимировна",
        "email": "kitaeva.lv@bti.secna.ru",
        "query": "Китаева"
    },
    "korabelnikov_dv": {
        "short": "Корабельников",
        "name": "Корабельников Дмитрий Валерьевич",
        "email": "",  
        "query": "Корабельников"
    },
    "legaev_ai": {
        "short": "Легаев",
        "name": "Легаев Александр Иванович",
        "email": "legaev.ai@bti.secna.ru",
        "query": "Легаев"
    },
    "lenskiy_ma": {
        "short": "Ленский",
        "name": "Ленский Максим Александрович",
        "email": "lenskiy@bti.secna.ru",
        "query": "Ленский"
    },
    "manyakhin_ia": {
        "short": "Маняхин",
        "name": "Маняхин Иван Александрович",
        "email": "maniakhin.ia@bti.secna.ru",
        "query": "Маняхин"
    },
    "medvedev_nn": {
        "short": "Медведев",
        "name": "Медведев Николай Николаевич",
        "email": "medvedev.nn@bti.secna.ru",
        "query": "Медведев"
    },
    "nechaev_iv": {
        "short": "Нечаев",
        "name": "Нечаев Иван Владимирович",
        "email": "nechaev.iv@bti.secna.ru",
        "query": "Нечаев"
    },
    "ovcharenko_ag": {
        "short": "Овчаренко",
        "name": "Овчаренко Александр Григорьевич",
        "email": "shura@bti.secna.ru",
        "query": "Овчаренко"
    },
    "ozhogin_av": {
        "short": "Ожогин",
        "name": "Ожогин Андрей Викторович",
        "email": "ozhogin.av@bti.secna.ru",
        "query": "Ожогин"
    },
    "oshchepkova_ng": {
        "short": "Ощепкова",
        "name": "Ощепкова Наталия Геннадьевна",
        "email": "",  
        "query": "Ощепкова"
    },
    "pavlov_an": {
        "short": "Павлов А.Н.",
        "name": "Павлов Андрей Николаевич",
        "email": "pan@bti.secna.ru",
        "query": "Павлов А.Н."
    },
    "pasedkina_an": {
        "short": "Паседкина",
        "name": "Паседкина Анна Николаевна",
        "email": "pasedkina.an@bti.secna.ru",
        "query": "Паседкина"
    },
    "pivovarov_as": {
        "short": "Пивоваров",
        "name": "Пивоваров Александр Сергеевич",
        "email": "",  
        "query": "Пивоваров"
    },
    "pozdnyakova_tv": {
        "short": "Позднякова",
        "name": "Позднякова Татьяна Валерьевна",
        "email": "",  
        "query": "Позднякова"
    },
    "popov_fa": {
        "short": "Попов",
        "name": "Попов Федор Алексеевич",
        "email": "pfa@bti.secna.ru",
        "query": "Попов"
    },
    "rezanov_kr": {
        "short": "Резанов",
        "name": "Резанов Константин Радиевич",
        "email": "rezanov.kr@bti.secna.ru",
        "query": "Резанов"
    },
    "rozhnev_av": {
        "short": "Рожнев",
        "name": "Рожнев Александр Владимирович",
        "email": "rozhnev.av@bti.secna.ru",
        "query": "Рожнев"
    },
    "rozhnov_ed": {
        "short": "Рожнов",
        "name": "Рожнов Евгений Дмитриевич",
        "email": "red@bti.secna.ru",
        "query": "Рожнов"
    },
    "romashev_an": {
        "short": "Ромашев",
        "name": "Ромашев Александр Николаевич",
        "email": "rma@bti.secna.ru",
        "query": "Ромашев"
    },
    "rukoleev_av": {
        "short": "Руколеев",
        "name": "Руколеев Андрей Владимирович",
        "email": "rukoleev.av@bti.secna.ru",
        "query": "Руколеев"
    },
    "russkikh_gi": {
        "short": "Русских",
        "name": "Русских Геннадий Иванович",
        "email": "", 
        "query": "Русских"
    },
    "semenov_iv": {
        "short": "Семенов",
        "name": "Семенов Илья Владимирович",
        "email": "semenov.iv@bti.secna.ru",
        "query": "Семенов"
    },
    "sidorenko_ai": {
        "short": "Сидоренко",
        "name": "Сидоренко Антон Игоревич",
        "email": "sai@bti.secna.ru",
        "query": "Сидоренко"
    },
    "terentev_sa": {
        "short": "Терентьев",
        "name": "Терентьев Сергей Александрович",
        "email": "sergey@bti.secna.ru",
        "query": "Терентьев"
    },
    "firsov_am": {
        "short": "Фирсов",
        "name": "Фирсов Александр Максимович",
        "email": "firsov.am@bti.secna.ru",
        "query": "Фирсов"
    },
    "tsareva_na": {
        "short": "Царева",
        "name": "Царева Надежда Александровна",
        "email": "careva.na@bti.secna.ru",
        "query": "Царева"
    },
    "shavyrkina_na": {
        "short": "Шавыркина",
        "name": "Шавыркина Надежда Александровна",
        "email": "shavyrkina.na@bti.secna.ru",
        "query": "Шавыркина"
    },
    "shakura_va": {
        "short": "Шакура",
        "name": "Шакура Владислав Анатольевич",
        "email": "",  
        "query": "Шакура"
    },
    "shalunov_av": {
        "short": "Шалунов",
        "name": "Шалунов Андрей Викторович",
        "email": "shalunov@bti.secna.ru",
        "query": "Шалунов"
    },
    "shcheglova_iv": {
        "short": "Щеглова И.В.",
        "name": "Щеглова Ирина Владимировна",
        "email": "shcheglova.iv@bti.secna.ru",
        "query": "Щеглова И.В."
    },
    "shchemelinin_av": {
        "short": "Щемелинин",
        "name": "Щемелинин Александр Владимирович",
        "email": "shchemelinin.av@bti.secna.ru",
        "query": "Щемелинин"
    }
}