"""مولّد تلقائياً — مكتبة yaml_extras لـ APL.

مكتبة yaml_extras للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية yaml_extras، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

YAML_EXTRAS_FUNCS = {
    "يامل_يكستراس_ملف_وتيلس_مسار_باتيرن": "yaml_extras.file_utils.PathPattern",
    "يامل_يكستراس_ملف_وتيلس_مسار_باتيرن_اس_ريجيكس": "yaml_extras.file_utils.PathPattern.as_regex",
    "يامل_يكستراس_ملف_وتيلس_مسار_باتيرن_جلوب_ريسولتس": "yaml_extras.file_utils.PathPattern.glob_results",
    "يامل_يكستراس_ملف_وتيلس_مسار_باتيرن_ريسولتس": "yaml_extras.file_utils.PathPattern.results",
    "يامل_يكستراس_ملف_وتيلس_مسار_ويث_ميتاداتا": "yaml_extras.file_utils.PathWithMetadata",
    "يامل_يكستراس_يامل_يمبورت_جلب_يمبورت_ريلاتيف_دير": "yaml_extras.yaml_import.get_import_relative_dir",
    "يامل_يكستراس_يامل_يمبورت_حمّل_يامل_انتشور": "yaml_extras.yaml_import.load_yaml_anchor",
    "يامل_يكستراس_يامل_يمبورت_ضبط_يمبورت_ريلاتيف_دير": "yaml_extras.yaml_import.set_import_relative_dir",
    "يامل_يكستراس_يامل_يمبورت_يمبورت_انتشور_سبيك": "yaml_extras.yaml_import.ImportAnchorSpec",
    "يامل_يكستراس_يامل_يمبورت_يمبورت_انتشور_سبيك_فروم_نص": "yaml_extras.yaml_import.ImportAnchorSpec.from_str",
    "يامل_يكستراس_يامل_يمبورت_يمبورت_انتشور_كونستروكتور": "yaml_extras.yaml_import.ImportAnchorConstructor",
    "يامل_يكستراس_يامل_يمبورت_يمبورت_انتشور_كونستروكتور_حمّل": "yaml_extras.yaml_import.ImportAnchorConstructor.load",
    "يامل_يكستراس_يامل_يمبورت_يمبورت_سبيك": "yaml_extras.yaml_import.ImportSpec",
    "يامل_يكستراس_يامل_يمبورت_يمبورت_سبيك_فروم_نص": "yaml_extras.yaml_import.ImportSpec.from_str",
    "يامل_يكستراس_يامل_يمبورت_يمبورت_كل_انتشور_سبيك": "yaml_extras.yaml_import.ImportAllAnchorSpec",
    "يامل_يكستراس_يامل_يمبورت_يمبورت_كل_انتشور_سبيك_فروم_نص": "yaml_extras.yaml_import.ImportAllAnchorSpec.from_str",
    "يامل_يكستراس_يامل_يمبورت_يمبورت_كل_انتشور_كونستروكتور": "yaml_extras.yaml_import.ImportAllAnchorConstructor",
    "يامل_يكستراس_يامل_يمبورت_يمبورت_كل_انتشور_كونستروكتور_حمّل": "yaml_extras.yaml_import.ImportAllAnchorConstructor.load",
    "يامل_يكستراس_يامل_يمبورت_يمبورت_كل_باراميتيريزيد_سبيك": "yaml_extras.yaml_import.ImportAllParameterizedSpec",
    "يامل_يكستراس_يامل_يمبورت_يمبورت_كل_باراميتيريزيد_سبيك_فروم_نص": "yaml_extras.yaml_import.ImportAllParameterizedSpec.from_str",
    "يامل_يكستراس_يامل_يمبورت_يمبورت_كل_باراميتيريزيد_كونستروكتور": "yaml_extras.yaml_import.ImportAllParameterizedConstructor",
    "يامل_يكستراس_يامل_يمبورت_يمبورت_كل_باراميتيريزيد_كونستروكتور_حمّل": "yaml_extras.yaml_import.ImportAllParameterizedConstructor.load",
    "يامل_يكستراس_يامل_يمبورت_يمبورت_كل_سبيك": "yaml_extras.yaml_import.ImportAllSpec",
    "يامل_يكستراس_يامل_يمبورت_يمبورت_كل_سبيك_فروم_نص": "yaml_extras.yaml_import.ImportAllSpec.from_str",
    "يامل_يكستراس_يامل_يمبورت_يمبورت_كل_كونستروكتور": "yaml_extras.yaml_import.ImportAllConstructor",
    "يامل_يكستراس_يامل_يمبورت_يمبورت_كل_كونستروكتور_حمّل": "yaml_extras.yaml_import.ImportAllConstructor.load",
    "يامل_يكستراس_يامل_يمبورت_يمبورت_كونستروكتور": "yaml_extras.yaml_import.ImportConstructor",
    "يامل_يكستراس_يامل_يمبورت_يمبورت_كونستروكتور_حمّل": "yaml_extras.yaml_import.ImportConstructor.load",
    "يامل_يكستراس_يكستراس_لودير": "yaml_extras.ExtrasLoader",
    "يامل_يكستراس_يكستراس_لودير_سطّح_مابينج": "yaml_extras.ExtrasLoader.flatten_mapping",
}

YAML_EXTRAS_CONSTS = {
}

IMPORT_MODULES = ['yaml_extras', 'yaml_extras.file_utils', 'yaml_extras.yaml_import']
IMPORT_CHECK = r"(?<![\w.])(?:yaml_extras)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

YAML_EXTRAS_HELP = [
    "# yaml_extras - مكتبة yaml_extras للغة APL",
]

_YAML_EXTRAS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _yaml_extras_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in YAML_EXTRAS_CONSTS:
        return YAML_EXTRAS_CONSTS[word]
    if word in YAML_EXTRAS_FUNCS:
        return YAML_EXTRAS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def YAML_EXTRAS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _YAML_EXTRAS_TOKEN.sub(_yaml_extras_replace, text)
