"""مولّد تلقائياً — مكتبة pl_extension لـ APL.

مكتبة pl_extension للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pl_extension، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PL_EXTENSION_FUNCS = {
    "بل_يكستينسيون_لوجيرس_تسجيل_لوجير_تسجيل_لوجير": "pl_extension.loggers.logging_logger.LoggingLogger",
    "بل_يكستينسيون_لوجيرس_تسجيل_لوجير_تسجيل_لوجير_خطأ": "pl_extension.loggers.logging_logger.LoggingLogger.error",
    "بل_يكستينسيون_لوجيرس_تسجيل_لوجير_تسجيل_لوجير_سجل_ميتريكس": "pl_extension.loggers.logging_logger.LoggingLogger.log_metrics",
    "بل_يكستينسيون_لوجيرس_تسجيل_لوجير_تسجيل_لوجير_سجل_هيبيربارامس": "pl_extension.loggers.logging_logger.LoggingLogger.log_hyperparams",
    "بل_يكستينسيون_لوجيرس_تسجيل_لوجير_تسجيل_لوجير_معلومات": "pl_extension.loggers.logging_logger.LoggingLogger.info",
    "بل_يكستينسيون_لوجيرس_تسجيل_لوجير_تسجيل_لوجير_وارنينج": "pl_extension.loggers.logging_logger.LoggingLogger.warning",
    "بل_يكستينسيون_لوجيرس_ملفلو_لوجير_ML_فلو_لوجير": "pl_extension.loggers.mlflow_logger.MLFlowLogger",
    "بل_يكستينسيون_وتيليتيس_إعداد_أضف_خيارات": "pl_extension.utilities.config.add_options",
    "بل_يكستينسيون_وتيليتيس_إعداد_ابلي_خيارات": "pl_extension.utilities.config.apply_options",
    "بل_يكستينسيون_وتيليتيس_إعداد_حدّث_إعداد": "pl_extension.utilities.config.update_config",
    "بل_يكستينسيون_وتيليتيس_راند_وقت_نص": "pl_extension.utilities.rand.time_string",
    "بل_يكستينسيون_وتيليتيس_ملف_يو_افتح_ملف": "pl_extension.utilities.file_io.open_file",
    "بل_يكستينسيون_وتيليتيس_ملف_يو_حمّل_ملف": "pl_extension.utilities.file_io.load_file",
    "بل_يكستينسيون_وتيليتيس_ينف_تشيك_فيرسيون": "pl_extension.utilities.env.check_version",
}

PL_EXTENSION_CONSTS = {
    "بل_يكستينسيون_وتيليتيس_ملف_يو_HDFS_CACHE": "pl_extension.utilities.file_io.HDFS_CACHE",
    "بل_يكستينسيون_وتيليتيس_ملف_يو_MMCV_ينستاليد": "pl_extension.utilities.file_io.MMCV_INSTALLED",
    "بل_يكستينسيون_وتيليتيس_ينف_HDFS_CACHE": "pl_extension.utilities.env.HDFS_CACHE",
    "بل_يكستينسيون_وتيليتيس_ينف_MMCV_ينستاليد": "pl_extension.utilities.env.MMCV_INSTALLED",
    "بل_يكستينسيون_وتيليتيس_ينف_PL_يكستينسيون_CACHE": "pl_extension.utilities.env.PL_EXTENSION_CACHE",
}

IMPORT_MODULES = ['pl_extension', 'pl_extension.loggers.logging_logger', 'pl_extension.loggers.mlflow_logger', 'pl_extension.utilities.config', 'pl_extension.utilities.env', 'pl_extension.utilities.file_io', 'pl_extension.utilities.rand']
IMPORT_CHECK = r"(?<![\w.])(?:pl_extension)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PL_EXTENSION_HELP = [
    "# pl_extension - مكتبة pl_extension للغة APL",
]

_PL_EXTENSION_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pl_extension_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PL_EXTENSION_CONSTS:
        return PL_EXTENSION_CONSTS[word]
    if word in PL_EXTENSION_FUNCS:
        return PL_EXTENSION_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PL_EXTENSION_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PL_EXTENSION_TOKEN.sub(_pl_extension_replace, text)
