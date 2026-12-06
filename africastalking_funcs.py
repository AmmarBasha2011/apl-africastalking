"""مولّد تلقائياً — مكتبة africastalking لـ APL.

مكتبة africastalking للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية africastalking، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AFRICASTALKING_FUNCS = {
    "افريكاستالكينج_سيرفيك_API_سيرفيك": "africastalking.Service.APIService",
    "افريكاستالكينج_سيرفيك_افريكاس_تالكينج_استثناء": "africastalking.Service.AfricasTalkingException",
    "افريكاستالكينج_سيرفيك_سيرفيك": "africastalking.Service.Service",
    "افريكاستالكينج_سيرفيك_فاليدات_اماونت": "africastalking.Service.validate_amount",
    "افريكاستالكينج_سيرفيك_فاليدات_بيانات_فاليديتي": "africastalking.Service.validate_data_validity",
    "افريكاستالكينج_سيرفيك_فاليدات_بيانات_ونيتس": "africastalking.Service.validate_data_units",
    "افريكاستالكينج_سيرفيك_فاليدات_فون": "africastalking.Service.validate_phone",
    "افريكاستالكينج_سيرفيك_فاليدات_كورينسي": "africastalking.Service.validate_currency",
    "افريكاستالكينج_سيرفيك_فاليدات_مفاتيح": "africastalking.Service.validate_keys",
    "افريكاستالكينج_ينيتياليز": "africastalking.initialize",
}

AFRICASTALKING_CONSTS = {
}

IMPORT_MODULES = ['africastalking', 'africastalking.Airtime', 'africastalking.Application', 'africastalking.Insights', 'africastalking.MobileData', 'africastalking.SMS', 'africastalking.Service', 'africastalking.Token', 'africastalking.Voice', 'africastalking.Whatsapp']
IMPORT_CHECK = r"(?<![\w.])(?:africastalking)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AFRICASTALKING_HELP = [
    "# africastalking - مكتبة africastalking للغة APL",
]

_AFRICASTALKING_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _africastalking_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AFRICASTALKING_CONSTS:
        return AFRICASTALKING_CONSTS[word]
    if word in AFRICASTALKING_FUNCS:
        return AFRICASTALKING_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AFRICASTALKING_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AFRICASTALKING_TOKEN.sub(_africastalking_replace, text)
