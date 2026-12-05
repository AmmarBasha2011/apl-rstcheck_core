"""مولّد تلقائياً — مكتبة rstcheck_core لـ APL.

مكتبة rstcheck_core للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rstcheck_core، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RSTCHECK_CORE_FUNCS = {
    "رستشيك_كور_أنواع_كونستروكت_يجنور_قاموس": "rstcheck_core.types.construct_ignore_dict",
    "رستشيك_كور_أنواع_لينت_خطأ": "rstcheck_core.types.LintError",
    "رستشيك_كور_أنواع_يجنور_قاموس": "rstcheck_core.types.IgnoreDict",
    "رستشيك_كور_أنواع_ينلين_إعداد": "rstcheck_core.types.InlineConfig",
    "رستشيك_كور_أنواع_ينلين_فلو_كونترول": "rstcheck_core.types.InlineFlowControl",
    "رستشيك_كور_إعداد_حمّل_إعداد_ملف": "rstcheck_core.config.load_config_file",
    "رستشيك_كور_إعداد_حمّل_إعداد_ملف_فروم_دير": "rstcheck_core.config.load_config_file_from_dir",
    "رستشيك_كور_إعداد_حمّل_إعداد_ملف_فروم_دير_تري": "rstcheck_core.config.load_config_file_from_dir_tree",
    "رستشيك_كور_إعداد_حمّل_إعداد_ملف_فروم_مسار": "rstcheck_core.config.load_config_file_from_path",
    "رستشيك_كور_إعداد_رستشيك_إعداد": "rstcheck_core.config.RstcheckConfig",
    "رستشيك_كور_إعداد_رستشيك_إعداد_ملف": "rstcheck_core.config.RstcheckConfigFile",
    "رستشيك_كور_إعداد_رستشيك_إعداد_ملف_اربط_ريجيكس_نص": "rstcheck_core.config.RstcheckConfigFile.join_regex_str",
    "رستشيك_كور_إعداد_رستشيك_إعداد_ملف_فاليد_ريبورت_ليفيل": "rstcheck_core.config.RstcheckConfigFile.valid_report_level",
    "رستشيك_كور_إعداد_رستشيك_إعداد_ملف_قسّم_نص": "rstcheck_core.config.RstcheckConfigFile.split_str",
    "رستشيك_كور_إعداد_ريبورت_ليفيل": "rstcheck_core.config.ReportLevel",
    "رستشيك_كور_إعداد_ميرج_كونفيجس": "rstcheck_core.config.merge_configs",
    "رستشيك_كور_تشيكير_تشيك_ساورك": "rstcheck_core.checker.check_source",
    "رستشيك_كور_تشيكير_تشيك_ملف": "rstcheck_core.checker.check_file",
    "رستشيك_كور_تشيكير_كود_بلوك_تشيكير": "rstcheck_core.checker.CodeBlockChecker",
    "رستشيك_كور_تشيكير_كود_بلوك_تشيكير_إنشاء_تشيكير": "rstcheck_core.checker.CodeBlockChecker.create_checker",
    "رستشيك_كور_تشيكير_كود_بلوك_تشيكير_تشيك": "rstcheck_core.checker.CodeBlockChecker.check",
    "رستشيك_كور_تشيكير_كود_بلوك_تشيكير_تشيك_باش": "rstcheck_core.checker.CodeBlockChecker.check_bash",
    "رستشيك_كور_تشيكير_كود_بلوك_تشيكير_تشيك_بيثون": "rstcheck_core.checker.CodeBlockChecker.check_python",
    "رستشيك_كور_تشيكير_كود_بلوك_تشيكير_تشيك_جسون": "rstcheck_core.checker.CodeBlockChecker.check_json",
    "رستشيك_كور_تشيكير_كود_بلوك_تشيكير_تشيك_دوكتيست": "rstcheck_core.checker.CodeBlockChecker.check_doctest",
    "رستشيك_كور_تشيكير_كود_بلوك_تشيكير_تشيك_رست": "rstcheck_core.checker.CodeBlockChecker.check_rst",
    "رستشيك_كور_تشيكير_كود_بلوك_تشيكير_تشيك_ك": "rstcheck_core.checker.CodeBlockChecker.check_c",
    "رستشيك_كور_تشيكير_كود_بلوك_تشيكير_تشيك_كب": "rstcheck_core.checker.CodeBlockChecker.check_cpp",
    "رستشيك_كور_تشيكير_كود_بلوك_تشيكير_تشيك_كسمل": "rstcheck_core.checker.CodeBlockChecker.check_xml",
    "رستشيك_كور_تشيكير_كود_بلوك_تشيكير_تشيك_يامل": "rstcheck_core.checker.CodeBlockChecker.check_yaml",
    "رستشيك_كور_تشيكير_كود_بلوك_تشيكير_لانجواج_هل_سوبورتيد": "rstcheck_core.checker.CodeBlockChecker.language_is_supported",
    "رستشيك_كور_رونير_رستشيك_مين_رونير": "rstcheck_core.runner.RstcheckMainRunner",
    "رستشيك_كور_رونير_رستشيك_مين_رونير_برينت_نتيجة": "rstcheck_core.runner.RstcheckMainRunner.print_result",
    "رستشيك_كور_رونير_رستشيك_مين_رونير_تشيك": "rstcheck_core.runner.RstcheckMainRunner.check",
    "رستشيك_كور_رونير_رستشيك_مين_رونير_حدّث_ملف_قائمة": "rstcheck_core.runner.RstcheckMainRunner.update_file_list",
    "رستشيك_كور_رونير_رستشيك_مين_رونير_حمّل_إعداد_ملف": "rstcheck_core.runner.RstcheckMainRunner.load_config_file",
    "رستشيك_كور_رونير_رستشيك_مين_رونير_شغّل": "rstcheck_core.runner.RstcheckMainRunner.run",
    "رستشيك_كور_ينلين_إعداد_جد_كود_بلوك_يجنور_أسطر": "rstcheck_core.inline_config.find_code_block_ignore_lines",
    "رستشيك_كور_ينلين_إعداد_جد_يجنوريد_ديريكتيفيس": "rstcheck_core.inline_config.find_ignored_directives",
    "رستشيك_كور_ينلين_إعداد_جد_يجنوريد_روليس": "rstcheck_core.inline_config.find_ignored_roles",
    "رستشيك_كور_ينلين_إعداد_جد_يجنوريد_سوبستيتوتيونس": "rstcheck_core.inline_config.find_ignored_substitutions",
    "رستشيك_كور_ينلين_إعداد_جد_يجنوريد_لانجواجيس": "rstcheck_core.inline_config.find_ignored_languages",
}

RSTCHECK_CORE_CONSTS = {
}

IMPORT_MODULES = ['rstcheck_core', 'rstcheck_core.checker', 'rstcheck_core.config', 'rstcheck_core.inline_config', 'rstcheck_core.runner', 'rstcheck_core.types']
IMPORT_CHECK = r"(?<![\w.])(?:rstcheck_core)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RSTCHECK_CORE_HELP = [
    "# rstcheck_core - مكتبة rstcheck_core للغة APL",
]

_RSTCHECK_CORE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rstcheck_core_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RSTCHECK_CORE_CONSTS:
        return RSTCHECK_CORE_CONSTS[word]
    if word in RSTCHECK_CORE_FUNCS:
        return RSTCHECK_CORE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RSTCHECK_CORE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RSTCHECK_CORE_TOKEN.sub(_rstcheck_core_replace, text)
