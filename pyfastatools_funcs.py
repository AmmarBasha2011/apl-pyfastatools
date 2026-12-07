"""مولّد تلقائياً — مكتبة pyfastatools لـ APL.

مكتبة pyfastatools للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyfastatools، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYFASTATOOLS_FUNCS = {
    "بيفاستاتولس_وتيلس_اقرأ_رينام_ملف": "pyfastatools.utils.read_rename_file",
    "بيفاستاتولس_وتيلس_اكتب_فاستا": "pyfastatools.utils.write_fasta",
    "بيفاستاتولس_وتيلس_ديتيكت_كومبريسيون": "pyfastatools.utils.detect_compression",
    "بيفاستاتولس_وتيلس_قسّم_جينوم_اند_ورف": "pyfastatools.utils.split_genome_and_orf",
    "بيفاستاتولس_وتيلس_كومبريسيون": "pyfastatools.utils.Compression",
    "بيفاستاتولس_وتيلس_كومبريسيون_معلومات": "pyfastatools.utils.CompresssionInfo",
}

PYFASTATOOLS_CONSTS = {
}

IMPORT_MODULES = ['pyfastatools', 'pyfastatools.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pyfastatools)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYFASTATOOLS_HELP = [
    "# pyfastatools - مكتبة pyfastatools للغة APL",
]

_PYFASTATOOLS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyfastatools_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYFASTATOOLS_CONSTS:
        return PYFASTATOOLS_CONSTS[word]
    if word in PYFASTATOOLS_FUNCS:
        return PYFASTATOOLS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYFASTATOOLS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYFASTATOOLS_TOKEN.sub(_pyfastatools_replace, text)
