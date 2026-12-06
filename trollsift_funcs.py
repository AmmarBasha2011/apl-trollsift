"""مولّد تلقائياً — مكتبة trollsift لـ APL.

مكتبة trollsift للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية trollsift، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TROLLSIFT_FUNCS = {
    "ترولسيفت_بارسير_بارس": "trollsift.parser.parse",
    "ترولسيفت_بارسير_بارسير": "trollsift.parser.Parser",
    "ترولسيفت_بارسير_بارسير_بارس": "trollsift.parser.Parser.parse",
    "ترولسيفت_بارسير_بارسير_جلوبيفي": "trollsift.parser.Parser.globify",
    "ترولسيفت_بارسير_بارسير_فاليدات": "trollsift.parser.Parser.validate",
    "ترولسيفت_بارسير_بارسير_فورمات": "trollsift.parser.Parser.format",
    "ترولسيفت_بارسير_بارسير_كومبوس": "trollsift.parser.Parser.compose",
    "ترولسيفت_بارسير_بارسير_مفاتيح": "trollsift.parser.Parser.keys",
    "ترولسيفت_بارسير_بارسير_هل_واحد_2_واحد": "trollsift.parser.Parser.is_one2one",
    "ترولسيفت_بارسير_بورج": "trollsift.parser.purge",
    "ترولسيفت_بارسير_جلوبيفي": "trollsift.parser.globify",
    "ترولسيفت_بارسير_جلوبيفي_فورماتير": "trollsift.parser.GlobifyFormatter",
    "ترولسيفت_بارسير_جلوبيفي_فورماتير_جلب_قيمة": "trollsift.parser.GlobifyFormatter.get_value",
    "ترولسيفت_بارسير_جلوبيفي_فورماتير_فورمات_فيلد": "trollsift.parser.GlobifyFormatter.format_field",
    "ترولسيفت_بارسير_ريجيكس_فورماتير": "trollsift.parser.RegexFormatter",
    "ترولسيفت_بارسير_ريجيكس_فورماتير_بارس": "trollsift.parser.RegexFormatter.parse",
    "ترولسيفت_بارسير_ريجيكس_فورماتير_جلب_قيمة": "trollsift.parser.RegexFormatter.get_value",
    "ترولسيفت_بارسير_ريجيكس_فورماتير_ريجيكس_فيلد": "trollsift.parser.RegexFormatter.regex_field",
    "ترولسيفت_بارسير_ريجيكس_فورماتير_فورمات_فيلد": "trollsift.parser.RegexFormatter.format_field",
    "ترولسيفت_بارسير_فاليدات": "trollsift.parser.validate",
    "ترولسيفت_بارسير_فورمات_سبيك_إلى_ريجيكس": "trollsift.parser.format_spec_to_regex",
    "ترولسيفت_بارسير_كومبوس": "trollsift.parser.compose",
    "ترولسيفت_بارسير_نص_فورماتير": "trollsift.parser.StringFormatter",
    "ترولسيفت_بارسير_نص_فورماتير_كونفيرت_فيلد": "trollsift.parser.StringFormatter.convert_field",
    "ترولسيفت_بارسير_هل_واحد_2_واحد": "trollsift.parser.is_one2one",
    "ترولسيفت_بارسير_يكستراكت_قيم": "trollsift.parser.extract_values",
}

TROLLSIFT_CONSTS = {
    "ترولسيفت_بارسير_جلوبيفي_فورماتير_ونبروفيديد_VALUE": "trollsift.parser.GlobifyFormatter.UNPROVIDED_VALUE",
    "ترولسيفت_بارسير_ريجيكس_فورماتير_ونبروفيديد_VALUE": "trollsift.parser.RegexFormatter.UNPROVIDED_VALUE",
}

IMPORT_MODULES = ['trollsift', 'trollsift.parser']
IMPORT_CHECK = r"(?<![\w.])(?:trollsift)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TROLLSIFT_HELP = [
    "# trollsift - مكتبة trollsift للغة APL",
]

_TROLLSIFT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _trollsift_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TROLLSIFT_CONSTS:
        return TROLLSIFT_CONSTS[word]
    if word in TROLLSIFT_FUNCS:
        return TROLLSIFT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TROLLSIFT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TROLLSIFT_TOKEN.sub(_trollsift_replace, text)
