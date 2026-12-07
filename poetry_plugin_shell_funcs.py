"""مولّد تلقائياً — مكتبة poetry_plugin_shell لـ APL.

مكتبة poetry_plugin_shell للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية poetry_plugin_shell، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

POETRY_PLUGIN_SHELL_FUNCS = {
    "بويتري_بلوجين_شيل_بلوجينس_شيل_ابليكاتيون_بلوجين": "poetry_plugin_shell.plugins.ShellApplicationPlugin",
    "بويتري_بلوجين_شيل_شيل_شيل": "poetry_plugin_shell.shell.Shell",
    "بويتري_بلوجين_شيل_شيل_شيل_جلب": "poetry_plugin_shell.shell.Shell.get",
    "بويتري_بلوجين_شيل_شيل_شيل_فعّل": "poetry_plugin_shell.shell.Shell.activate",
    "بويتري_بلوجين_شيل_كوماند_شيل_كوماند": "poetry_plugin_shell.command.ShellCommand",
    "بويتري_بلوجين_شيل_كوماند_شيل_كوماند_هاندل": "poetry_plugin_shell.command.ShellCommand.handle",
}

POETRY_PLUGIN_SHELL_CONSTS = {
    "بويتري_بلوجين_شيل_بلوجينس_TYPE_تشيكينج": "poetry_plugin_shell.plugins.TYPE_CHECKING",
    "بويتري_بلوجين_شيل_شيل_TYPE_تشيكينج": "poetry_plugin_shell.shell.TYPE_CHECKING",
    "بويتري_بلوجين_شيل_شيل_نوافذ": "poetry_plugin_shell.shell.WINDOWS",
    "بويتري_بلوجين_شيل_كوماند_TYPE_تشيكينج": "poetry_plugin_shell.command.TYPE_CHECKING",
}

IMPORT_MODULES = ['poetry_plugin_shell', 'poetry_plugin_shell.command', 'poetry_plugin_shell.plugins', 'poetry_plugin_shell.shell']
IMPORT_CHECK = r"(?<![\w.])(?:poetry_plugin_shell)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

POETRY_PLUGIN_SHELL_HELP = [
    "# poetry_plugin_shell - مكتبة poetry_plugin_shell للغة APL",
]

_POETRY_PLUGIN_SHELL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _poetry_plugin_shell_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in POETRY_PLUGIN_SHELL_CONSTS:
        return POETRY_PLUGIN_SHELL_CONSTS[word]
    if word in POETRY_PLUGIN_SHELL_FUNCS:
        return POETRY_PLUGIN_SHELL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def POETRY_PLUGIN_SHELL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _POETRY_PLUGIN_SHELL_TOKEN.sub(_poetry_plugin_shell_replace, text)
