"""مولّد تلقائياً — مكتبة easyino لـ APL.

مكتبة easyino للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية easyino، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

EASYINO_FUNCS = {
    "يسينو_كور_افيلابل_بورتس": "easyino.core.available_ports",
    "يسينو_كور_كوماندس": "easyino.core.commands",
    "يسينو_كور_كونفيجور": "easyino.core.configure",
    "يسينو_كور_يسي_ينو": "easyino.core.EasyIno",
    "يسينو_كور_يسي_ينو_أغلق": "easyino.core.EasyIno.close",
    "يسينو_كور_يسي_ينو_اقرأ": "easyino.core.EasyIno.read",
    "يسينو_كور_يسي_ينو_بينج": "easyino.core.EasyIno.ping",
    "يسينو_كور_يسي_ينو_جلب_ستشيما": "easyino.core.EasyIno.get_schema",
    "يسينو_كور_يسي_ينو_ضبط_جلوبال_يفينت_هاندلير": "easyino.core.EasyIno.set_global_event_handler",
    "يسينو_كور_يسي_ينو_عند_يفينت": "easyino.core.EasyIno.on_event",
    "يسينو_كور_يسي_ينو_ليستين": "easyino.core.EasyIno.listen",
    "يسينو_كور_يسي_ينو_يكسيكوت": "easyino.core.EasyIno.execute",
}

EASYINO_CONSTS = {
}

IMPORT_MODULES = ['easyino', 'easyino.core']
IMPORT_CHECK = r"(?<![\w.])(?:easyino)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

EASYINO_HELP = [
    "# easyino - مكتبة easyino للغة APL",
]

_EASYINO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _easyino_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in EASYINO_CONSTS:
        return EASYINO_CONSTS[word]
    if word in EASYINO_FUNCS:
        return EASYINO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def EASYINO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _EASYINO_TOKEN.sub(_easyino_replace, text)
