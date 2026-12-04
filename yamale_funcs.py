"""مولّد تلقائياً — مكتبة yamale لـ APL.

مكتبة yamale للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية yamale، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

YAMALE_FUNCS = {
    "يامال_ريديرس_يامل_ريدير_بارس_يامل": "yamale.readers.yaml_reader.parse_yaml",
    "يامال_ستشيما_داتاباث_بيانات_مسار": "yamale.schema.datapath.DataPath",
    "يامال_ستشيما_ستشيما_ستشيما": "yamale.schema.schema.Schema",
    "يامال_ستشيما_ستشيما_ستشيما_أضف_تضمين": "yamale.schema.schema.Schema.add_include",
    "يامال_ستشيما_ستشيما_ستشيما_فاليدات": "yamale.schema.schema.Schema.validate",
    "يامال_ستشيما_ستشيما_فاتال_فاليداتيون_خطأ": "yamale.schema.schema.FatalValidationError",
    "يامال_ستشيما_فاليداتيونريسولتس_فاليداتيون_نتيجة": "yamale.schema.validationresults.ValidationResult",
    "يامال_ستشيما_فاليداتيونريسولتس_نتيجة": "yamale.schema.validationresults.Result",
    "يامال_ستشيما_فاليداتيونريسولتس_نتيجة_هل_فاليد": "yamale.schema.validationresults.Result.isValid",
    "يامال_سينتاكس_بارسير_بارس": "yamale.syntax.parser.parse",
    "يامال_فاليداتورس_أساس_فاليداتور": "yamale.validators.base.Validator",
    "يامال_فاليداتورس_أساس_فاليداتور_جلب_اسم": "yamale.validators.base.Validator.get_name",
    "يامال_فاليداتورس_أساس_فاليداتور_فاليدات": "yamale.validators.base.Validator.validate",
    "يامال_فاليداتورس_أساس_فاليداتور_فيل": "yamale.validators.base.Validator.fail",
    "يامال_فاليداتورس_أساس_فاليداتور_هل_فاليد": "yamale.validators.base.Validator.is_valid",
    "يامال_فاليداتورس_فاليداتورس_أي": "yamale.validators.validators.Any",
    "يامال_فاليداتورس_فاليداتورس_بولين": "yamale.validators.validators.Boolean",
    "يامال_فاليداتورس_فاليداتورس_تضمين": "yamale.validators.validators.Include",
    "يامال_فاليداتورس_فاليداتورس_تضمين_جلب_اسم": "yamale.validators.validators.Include.get_name",
    "يامال_فاليداتورس_فاليداتورس_تيميستامب": "yamale.validators.validators.Timestamp",
    "يامال_فاليداتورس_فاليداتورس_رقم": "yamale.validators.validators.Number",
    "يامال_فاليداتورس_فاليداتورس_ريجيكس": "yamale.validators.validators.Regex",
    "يامال_فاليداتورس_فاليداتورس_ريجيكس_جلب_اسم": "yamale.validators.validators.Regex.get_name",
    "يامال_فاليداتورس_فاليداتورس_سوبسيت": "yamale.validators.validators.Subset",
    "يامال_فاليداتورس_فاليداتورس_سوبسيت_فيل": "yamale.validators.validators.Subset.fail",
    "يامال_فاليداتورس_فاليداتورس_سيم_فير": "yamale.validators.validators.SemVer",
    "يامال_فاليداتورس_فاليداتورس_طبّق": "yamale.validators.validators.Map",
    "يامال_فاليداتورس_فاليداتورس_قائمة": "yamale.validators.validators.List",
    "يامال_فاليداتورس_فاليداتورس_ماك": "yamale.validators.validators.Mac",
    "يامال_فاليداتورس_فاليداتورس_نص": "yamale.validators.validators.String",
    "يامال_فاليداتورس_فاليداتورس_نول": "yamale.validators.validators.Null",
    "يامال_فاليداتورس_فاليداتورس_يب": "yamale.validators.validators.Ip",
    "يامال_فاليداتورس_فاليداتورس_يب_يب_ادريس": "yamale.validators.validators.Ip.ip_address",
    "يامال_فاليداتورس_فاليداتورس_ينتيجير": "yamale.validators.validators.Integer",
    "يامال_فاليداتورس_فاليداتورس_ينوم": "yamale.validators.validators.Enum",
    "يامال_فاليداتورس_فاليداتورس_ينوم_فيل": "yamale.validators.validators.Enum.fail",
    "يامال_فاليداتورس_فاليداتورس_يوم": "yamale.validators.validators.Day",
    "يامال_فاليداتورس_كونسترينتس_أدنى": "yamale.validators.constraints.Min",
    "يامال_فاليداتورس_كونسترينتس_أقصى": "yamale.validators.constraints.Max",
    "يامال_فاليداتورس_كونسترينتس_تشاراكتير_استثناء": "yamale.validators.constraints.CharacterExclude",
    "يامال_فاليداتورس_كونسترينتس_طول_أدنى": "yamale.validators.constraints.LengthMin",
    "يامال_فاليداتورس_كونسترينتس_طول_أقصى": "yamale.validators.constraints.LengthMax",
    "يامال_فاليداتورس_كونسترينتس_كونسترينت": "yamale.validators.constraints.Constraint",
    "يامال_فاليداتورس_كونسترينتس_كونسترينت_جلب_كوارج": "yamale.validators.constraints.Constraint.get_kwarg",
    "يامال_فاليداتورس_كونسترينتس_كونسترينت_هل_فاليد": "yamale.validators.constraints.Constraint.is_valid",
    "يامال_فاليداتورس_كونسترينتس_مفتاح": "yamale.validators.constraints.Key",
    "يامال_فاليداتورس_كونسترينتس_نص_ستارتس_ويث": "yamale.validators.constraints.StringStartsWith",
    "يامال_فاليداتورس_كونسترينتس_نص_مطابقات": "yamale.validators.constraints.StringMatches",
    "يامال_فاليداتورس_كونسترينتس_نص_نهاية_ويث": "yamale.validators.constraints.StringEndsWith",
    "يامال_فاليداتورس_كونسترينتس_نص_يكوالس": "yamale.validators.constraints.StringEquals",
    "يامال_فاليداتورس_كونسترينتس_يب_فيرسيون": "yamale.validators.constraints.IpVersion",
    "يامال_كوماند_سطر_مين": "yamale.command_line.main",
    "يامال_وتيل_إلى_ونيكود": "yamale.util.to_unicode",
    "يامال_وتيل_جلب_تكرار": "yamale.util.get_iter",
    "يامال_وتيل_جلب_سوبكلاسيس": "yamale.util.get_subclasses",
    "يامال_وتيل_جلب_مفاتيح": "yamale.util.get_keys",
    "يامال_وتيل_هل_طبّق": "yamale.util.is_map",
    "يامال_وتيل_هل_قائمة": "yamale.util.is_list",
    "يامال_وتيل_يستر": "yamale.util.isstr",
    "يامال_يامال_تيستكاس_يامال_تيست_كاس": "yamale.yamale_testcase.YamaleTestCase",
    "يامال_يامال_تيستكاس_يامال_تيست_كاس_فاليدات": "yamale.yamale_testcase.YamaleTestCase.validate",
    "يامال_يامال_خطأ_يامال_خطأ": "yamale.yamale_error.YamaleError",
    "يامال_يامال_فاليدات": "yamale.yamale.validate",
    "يامال_يامال_ماك_بيانات": "yamale.yamale.make_data",
    "يامال_يامال_ماك_ستشيما": "yamale.yamale.make_schema",
}

YAMALE_CONSTS = {
    "يامال_فيرسيون_FNAME": "yamale.version.FNAME",
}

IMPORT_MODULES = ['yamale', 'yamale.command_line', 'yamale.readers.yaml_reader', 'yamale.schema.datapath', 'yamale.schema.schema', 'yamale.schema.validationresults', 'yamale.syntax.parser', 'yamale.util', 'yamale.validators.base', 'yamale.validators.constraints', 'yamale.validators.validators', 'yamale.version', 'yamale.yamale', 'yamale.yamale_error', 'yamale.yamale_testcase']
IMPORT_CHECK = r"(?<![\w.])(?:yamale)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

YAMALE_HELP = [
    "# yamale - مكتبة yamale للغة APL",
]

_YAMALE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _yamale_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in YAMALE_CONSTS:
        return YAMALE_CONSTS[word]
    if word in YAMALE_FUNCS:
        return YAMALE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def YAMALE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _YAMALE_TOKEN.sub(_yamale_replace, text)
