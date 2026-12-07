"""مولّد تلقائياً — مكتبة isbnlib لـ APL.

مكتبة isbnlib للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية isbnlib، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ISBNLIB_FUNCS = {
    "يسبنليب_إعداد_أضف_ابيكي": "isbnlib.config.add_apikey",
    "يسبنليب_إعداد_سيتثريدستيمياوت": "isbnlib.config.setthreadstimeout",
    "يسبنليب_إعداد_سيتلودبلوجينس": "isbnlib.config.setloadplugins",
    "يسبنليب_إعداد_سيتورلوبينتيمياوت": "isbnlib.config.seturlopentimeout",
    "يسبنليب_إعداد_ضبط_خيار": "isbnlib.config.set_option",
    "يسبنليب_ديف_فياس_باراليل": "isbnlib.dev.vias.parallel",
    "يسبنليب_ديف_فياس_سيريال": "isbnlib.dev.vias.serial",
    "يسبنليب_ديف_فياس_مولتي": "isbnlib.dev.vias.multi",
    "يسبنليب_ديف_ويبسيرفيك_WEB_سيرفيك": "isbnlib.dev.webservice.WEBService",
    "يسبنليب_ديف_ويبسيرفيك_WEB_سيرفيك_بيانات": "isbnlib.dev.webservice.WEBService.data",
    "يسبنليب_ديف_ويبسيرفيك_WEB_سيرفيك_ريسبونس": "isbnlib.dev.webservice.WEBService.response",
    "يسبنليب_ديف_ويبسيرفيك_كويري": "isbnlib.dev.webservice.query",
    "يسبنليب_ديف_ويبكويري_WEB_كويري": "isbnlib.dev.webquery.WEBQuery",
    "يسبنليب_ديف_ويبكويري_WEB_كويري_بارس_بيانات": "isbnlib.dev.webquery.WEBQuery.parse_data",
    "يسبنليب_ديف_ويبكويري_WEB_كويري_تشيك_بيانات": "isbnlib.dev.webquery.WEBQuery.check_data",
    "يسبنليب_ديف_ويبكويري_كويري": "isbnlib.dev.webquery.query",
}

ISBNLIB_CONSTS = {
    "يسبنليب_ديف_ويبسيرفيك_UA": "isbnlib.dev.webservice.UA",
    "يسبنليب_ديف_ويبكويري_BOOK_NOT_FOUND": "isbnlib.dev.webquery.BOOK_NOT_FOUND",
    "يسبنليب_ديف_ويبكويري_OUT_OF_سيرفيك": "isbnlib.dev.webquery.OUT_OF_SERVICE",
    "يسبنليب_ديف_ويبكويري_UA": "isbnlib.dev.webquery.UA",
    "يسبنليب_ديف_ويبكويري_ثروتلينج": "isbnlib.dev.webquery.THROTTLING",
    "يسبنليب_ردات": "isbnlib.RDDATE",
}

IMPORT_MODULES = ['isbnlib', 'isbnlib.config', 'isbnlib.dev.vias', 'isbnlib.dev.webquery', 'isbnlib.dev.webservice']
IMPORT_CHECK = r"(?<![\w.])(?:isbnlib)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ISBNLIB_HELP = [
    "# isbnlib - مكتبة isbnlib للغة APL",
]

_ISBNLIB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _isbnlib_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ISBNLIB_CONSTS:
        return ISBNLIB_CONSTS[word]
    if word in ISBNLIB_FUNCS:
        return ISBNLIB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ISBNLIB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ISBNLIB_TOKEN.sub(_isbnlib_replace, text)
