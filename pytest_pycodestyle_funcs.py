"""مولّد تلقائياً — مكتبة pytest_pycodestyle لـ APL.

مكتبة pytest_pycodestyle للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_pycodestyle، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_PYCODESTYLE_FUNCS = {
    "بيتيست_بيكوديستيل_بي_كود_ستيل_خطأ": "pytest_pycodestyle.PyCodeStyleError",
    "بيتيست_بيكوديستيل_بيتيست_ادوبتيون": "pytest_pycodestyle.pytest_addoption",
    "بيتيست_بيكوديستيل_بيتيست_كوليكت_ملف": "pytest_pycodestyle.pytest_collect_file",
    "بيتيست_بيكوديستيل_بيتيست_كونفيجور": "pytest_pycodestyle.pytest_configure",
    "بيتيست_بيكوديستيل_عنصر": "pytest_pycodestyle.Item",
    "بيتيست_بيكوديستيل_عنصر_رونتيست": "pytest_pycodestyle.Item.runtest",
    "بيتيست_بيكوديستيل_عنصر_ريبر_فيلور": "pytest_pycodestyle.Item.repr_failure",
    "بيتيست_بيكوديستيل_عنصر_ريبورتينفو": "pytest_pycodestyle.Item.reportinfo",
    "بيتيست_بيكوديستيل_عنصر_سيتوب": "pytest_pycodestyle.Item.setup",
    "بيتيست_بيكوديستيل_ملف": "pytest_pycodestyle.File",
    "بيتيست_بيكوديستيل_ملف_فروم_بارينت": "pytest_pycodestyle.File.from_parent",
    "بيتيست_بيكوديستيل_ملف_كوليكت": "pytest_pycodestyle.File.collect",
}

PYTEST_PYCODESTYLE_CONSTS = {
    "بيتيست_بيكوديستيل_عنصر_CACHE_KEY": "pytest_pycodestyle.Item.CACHE_KEY",
}

IMPORT_MODULES = ['pytest_pycodestyle']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_pycodestyle)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_PYCODESTYLE_HELP = [
    "# pytest_pycodestyle - مكتبة pytest_pycodestyle للغة APL",
]

_PYTEST_PYCODESTYLE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_pycodestyle_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_PYCODESTYLE_CONSTS:
        return PYTEST_PYCODESTYLE_CONSTS[word]
    if word in PYTEST_PYCODESTYLE_FUNCS:
        return PYTEST_PYCODESTYLE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_PYCODESTYLE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_PYCODESTYLE_TOKEN.sub(_pytest_pycodestyle_replace, text)
