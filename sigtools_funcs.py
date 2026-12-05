"""مولّد تلقائياً — مكتبة sigtools لـ APL.

مكتبة sigtools للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sigtools، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SIGTOOLS_FUNCS = {
    "سيجتولس_سبيسيفيرس_ضبط_سيجناتور_فورجير": "sigtools.specifiers.set_signature_forger",
    "سيجتولس_سبيسيفيرس_فورجير_فونكتيون": "sigtools.specifiers.forger_function",
    "سيجتولس_سبيسيفيرس_فورواردس": "sigtools.specifiers.forwards",
    "سيجتولس_سوبورت_اسيرت_فونك_سيج_كوهيرينت": "sigtools.support.assert_func_sig_coherent",
    "سيجتولس_سوبورت_اقرأ_سيج": "sigtools.support.read_sig",
    "سيجتولس_سوبورت_بيند_كالسيج": "sigtools.support.bind_callsig",
    "سيجتولس_سوبورت_رتّب_كالسيجس": "sigtools.support.sort_callsigs",
    "سيجتولس_سوبورت_س": "sigtools.support.s",
    "سيجتولس_سوبورت_ف": "sigtools.support.f",
    "سيجتولس_سوبورت_فونك_فروم_سيج": "sigtools.support.func_from_sig",
    "سيجتولس_سوبورت_فونك_كود": "sigtools.support.func_code",
    "سيجتولس_سوبورت_ماك_فونك": "sigtools.support.make_func",
    "سيجتولس_سوبورت_ماك_وب_كالسيجس": "sigtools.support.make_up_callsigs",
    "سيجتولس_موديفيرس_انوتات": "sigtools.modifiers.annotate",
    "سيجتولس_ورابيرس_غلاف_مزخرف": "sigtools.wrappers.wrapper_decorator",
    "سيجتولس_ورابيرس_كومبيناتيون": "sigtools.wrappers.Combination",
    "سيجتولس_ورابيرس_كومبيناتيون_جلب_سيجناتور": "sigtools.wrappers.Combination.get_signature",
    "سيجتولس_ورابيرس_مزخرف": "sigtools.wrappers.decorator",
    "سيجتولس_ورابيرس_ورابيرس": "sigtools.wrappers.wrappers",
}

SIGTOOLS_CONSTS = {
    "سيجتولس_سوبورت_DEBUG_ستدليب": "sigtools.support.DEBUG_STDLIB",
}

IMPORT_MODULES = ['sigtools', 'sigtools.modifiers', 'sigtools.specifiers', 'sigtools.support', 'sigtools.wrappers']
IMPORT_CHECK = r"(?<![\w.])(?:sigtools)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SIGTOOLS_HELP = [
    "# sigtools - مكتبة sigtools للغة APL",
]

_SIGTOOLS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sigtools_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SIGTOOLS_CONSTS:
        return SIGTOOLS_CONSTS[word]
    if word in SIGTOOLS_FUNCS:
        return SIGTOOLS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SIGTOOLS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SIGTOOLS_TOKEN.sub(_sigtools_replace, text)
