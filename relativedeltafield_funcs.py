"""مولّد تلقائياً — مكتبة relativedeltafield لـ APL.

مكتبة relativedeltafield للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية relativedeltafield، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RELATIVEDELTAFIELD_FUNCS = {
    "ريلاتيفيديلتافيلد_فورمس_ريلاتيف_فرق_فورم_فيلد": "relativedeltafield.forms.RelativeDeltaFormField",
    "ريلاتيفيديلتافيلد_فورمس_ريلاتيف_فرق_فورم_فيلد_إلى_بيثون": "relativedeltafield.forms.RelativeDeltaFormField.to_python",
    "ريلاتيفيديلتافيلد_فورمس_ريلاتيف_فرق_فورم_فيلد_بريبار_قيمة": "relativedeltafield.forms.RelativeDeltaFormField.prepare_value",
    "ريلاتيفيديلتافيلد_فورمس_ريلاتيف_فرق_فورم_فيلد_كلين": "relativedeltafield.forms.RelativeDeltaFormField.clean",
    "ريلاتيفيديلتافيلد_فيلدس_ريلاتيف_فرق_ديسكريبتور": "relativedeltafield.fields.RelativeDeltaDescriptor",
    "ريلاتيفيديلتافيلد_فيلدس_ريلاتيف_فرق_فيلد": "relativedeltafield.fields.RelativeDeltaField",
    "ريلاتيفيديلتافيلد_فيلدس_ريلاتيف_فرق_فيلد_إلى_بيثون": "relativedeltafield.fields.RelativeDeltaField.to_python",
    "ريلاتيفيديلتافيلد_فيلدس_ريلاتيف_فرق_فيلد_جلب_دب_بريب_ساف": "relativedeltafield.fields.RelativeDeltaField.get_db_prep_save",
    "ريلاتيفيديلتافيلد_فيلدس_ريلاتيف_فرق_فيلد_جلب_دب_بريب_قيمة": "relativedeltafield.fields.RelativeDeltaField.get_db_prep_value",
    "ريلاتيفيديلتافيلد_فيلدس_ريلاتيف_فرق_فيلد_جلب_لوكوب": "relativedeltafield.fields.RelativeDeltaField.get_lookup",
    "ريلاتيفيديلتافيلد_فيلدس_ريلاتيف_فرق_فيلد_دب_نوع": "relativedeltafield.fields.RelativeDeltaField.db_type",
    "ريلاتيفيديلتافيلد_فيلدس_ريلاتيف_فرق_فيلد_سيليكت_فورمات": "relativedeltafield.fields.RelativeDeltaField.select_format",
    "ريلاتيفيديلتافيلد_فيلدس_ريلاتيف_فرق_فيلد_فروم_دب_قيمة": "relativedeltafield.fields.RelativeDeltaField.from_db_value",
    "ريلاتيفيديلتافيلد_فيلدس_ريلاتيف_فرق_فيلد_قيمة_إلى_نص": "relativedeltafield.fields.RelativeDeltaField.value_to_string",
    "ريلاتيفيديلتافيلد_وتيلس_بارس_ريلاتيفيديلتا": "relativedeltafield.utils.parse_relativedelta",
    "ريلاتيفيديلتافيلد_وتيلس_ريلاتيفيديلتا_اس_كسف": "relativedeltafield.utils.relativedelta_as_csv",
    "ريلاتيفيديلتافيلد_وتيلس_فورمات_ريلاتيفيديلتا": "relativedeltafield.utils.format_relativedelta",
}

RELATIVEDELTAFIELD_CONSTS = {
}

IMPORT_MODULES = ['relativedeltafield', 'relativedeltafield.fields', 'relativedeltafield.forms', 'relativedeltafield.utils']
IMPORT_CHECK = r"(?<![\w.])(?:relativedeltafield)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RELATIVEDELTAFIELD_HELP = [
    "# relativedeltafield - مكتبة relativedeltafield للغة APL",
]

_RELATIVEDELTAFIELD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _relativedeltafield_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RELATIVEDELTAFIELD_CONSTS:
        return RELATIVEDELTAFIELD_CONSTS[word]
    if word in RELATIVEDELTAFIELD_FUNCS:
        return RELATIVEDELTAFIELD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RELATIVEDELTAFIELD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RELATIVEDELTAFIELD_TOKEN.sub(_relativedeltafield_replace, text)
