"""مولّد تلقائياً — مكتبة flake8_rst_docstrings لـ APL.

مكتبة flake8_rst_docstrings للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية flake8_rst_docstrings، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLAKE8_RST_DOCSTRINGS_FUNCS = {
    "فلاك_8_رست_دوكسترينجس_ري_ستروكتوريد_نص_تشيكير": "flake8_rst_docstrings.reStructuredTextChecker",
    "فلاك_8_رست_دوكسترينجس_ري_ستروكتوريد_نص_تشيكير_أضف_خيارات": "flake8_rst_docstrings.reStructuredTextChecker.add_options",
    "فلاك_8_رست_دوكسترينجس_ري_ستروكتوريد_نص_تشيكير_بارس_خيارات": "flake8_rst_docstrings.reStructuredTextChecker.parse_options",
    "فلاك_8_رست_دوكسترينجس_ري_ستروكتوريد_نص_تشيكير_شغّل": "flake8_rst_docstrings.reStructuredTextChecker.run",
    "فلاك_8_رست_دوكسترينجس_كود_مابينج": "flake8_rst_docstrings.code_mapping",
}

FLAKE8_RST_DOCSTRINGS_CONSTS = {
}

IMPORT_MODULES = ['flake8_rst_docstrings']
IMPORT_CHECK = r"(?<![\w.])(?:flake8_rst_docstrings)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLAKE8_RST_DOCSTRINGS_HELP = [
    "# flake8_rst_docstrings - مكتبة flake8_rst_docstrings للغة APL",
]

_FLAKE8_RST_DOCSTRINGS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _flake8_rst_docstrings_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLAKE8_RST_DOCSTRINGS_CONSTS:
        return FLAKE8_RST_DOCSTRINGS_CONSTS[word]
    if word in FLAKE8_RST_DOCSTRINGS_FUNCS:
        return FLAKE8_RST_DOCSTRINGS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLAKE8_RST_DOCSTRINGS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLAKE8_RST_DOCSTRINGS_TOKEN.sub(_flake8_rst_docstrings_replace, text)
