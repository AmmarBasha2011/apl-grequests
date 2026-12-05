"""مولّد تلقائياً — مكتبة grequests لـ APL.

مكتبة grequests للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية grequests، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GREQUESTS_FUNCS = {
    "جريكويستس_اسينك_ريكويست": "grequests.AsyncRequest",
    "جريكويستس_اسينك_ريكويست_سيند": "grequests.AsyncRequest.send",
    "جريكويستس_ريكويست": "grequests.request",
    "جريكويستس_سيند": "grequests.send",
    "جريكويستس_طبّق": "grequests.map",
    "جريكويستس_يماب": "grequests.imap",
    "جريكويستس_يماب_ينوميراتيد": "grequests.imap_enumerated",
}

GREQUESTS_CONSTS = {
}

IMPORT_MODULES = ['grequests']
IMPORT_CHECK = r"(?<![\w.])(?:grequests)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GREQUESTS_HELP = [
    "# grequests - مكتبة grequests للغة APL",
]

_GREQUESTS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _grequests_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GREQUESTS_CONSTS:
        return GREQUESTS_CONSTS[word]
    if word in GREQUESTS_FUNCS:
        return GREQUESTS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GREQUESTS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GREQUESTS_TOKEN.sub(_grequests_replace, text)
