"""مولّد تلقائياً — مكتبة strenum لـ APL.

مكتبة strenum للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية strenum، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

STRENUM_FUNCS = {
    "سترينوم_باسكال_سناك_كاس_نص_ينوم": "strenum.PascalSnakeCaseStrEnum",
    "سترينوم_باسكال_كاس_نص_ينوم": "strenum.PascalCaseStrEnum",
    "سترينوم_سبونجيبوب_كاس_نص_ينوم": "strenum.SpongebobCaseStrEnum",
    "سترينوم_سناك_كاس_نص_ينوم": "strenum.SnakeCaseStrEnum",
    "سترينوم_كاميل_سناك_كاس_نص_ينوم": "strenum.CamelSnakeCaseStrEnum",
    "سترينوم_كاميل_كاس_نص_ينوم": "strenum.CamelCaseStrEnum",
    "سترينوم_كوبول_كاس_نص_ينوم": "strenum.CobolCaseStrEnum",
    "سترينوم_كيباب_كاس_نص_ينوم": "strenum.KebabCaseStrEnum",
    "سترينوم_لويركاس_نص_ينوم": "strenum.LowercaseStrEnum",
    "سترينوم_ماكرو_كاس_نص_ينوم": "strenum.MacroCaseStrEnum",
    "سترينوم_ميكسينس_كومبارابل": "strenum.mixins.Comparable",
    "سترينوم_نص_ينوم": "strenum.StrEnum",
    "سترينوم_هتب_هيدير_كاس_نص_ينوم": "strenum.HttpHeaderCaseStrEnum",
    "سترينوم_وبيركاس_نص_ينوم": "strenum.UppercaseStrEnum",
}

STRENUM_CONSTS = {
}

IMPORT_MODULES = ['strenum', 'strenum.mixins']
IMPORT_CHECK = r"(?<![\w.])(?:strenum)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

STRENUM_HELP = [
    "# strenum - مكتبة strenum للغة APL",
]

_STRENUM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _strenum_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in STRENUM_CONSTS:
        return STRENUM_CONSTS[word]
    if word in STRENUM_FUNCS:
        return STRENUM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def STRENUM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _STRENUM_TOKEN.sub(_strenum_replace, text)
