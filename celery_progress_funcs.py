"""مولّد تلقائياً — مكتبة celery_progress لـ APL.

مكتبة celery_progress للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية celery_progress، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CELERY_PROGRESS_FUNCS = {
    "سيليري_بروجريس_باكيند_أساس_بروجريس_ريكوردير": "celery_progress.backend.BaseProgressRecorder",
    "سيليري_بروجريس_باكيند_أساس_بروجريس_ريكوردير_ضبط_بروجريس": "celery_progress.backend.BaseProgressRecorder.set_progress",
    "سيليري_بروجريس_باكيند_أساس_بروجريس_ريكوردير_ينكريمينت_بروجريس": "celery_progress.backend.BaseProgressRecorder.increment_progress",
    "سيليري_بروجريس_باكيند_بروجريس": "celery_progress.backend.Progress",
    "سيليري_بروجريس_باكيند_بروجريس_جلب_معلومات": "celery_progress.backend.Progress.get_info",
    "سيليري_بروجريس_باكيند_بروجريس_ريكوردير": "celery_progress.backend.ProgressRecorder",
    "سيليري_بروجريس_باكيند_بروجريس_ريكوردير_ضبط_بروجريس": "celery_progress.backend.ProgressRecorder.set_progress",
    "سيليري_بروجريس_باكيند_جمّع_بروجريس": "celery_progress.backend.GroupProgress",
    "سيليري_بروجريس_باكيند_جمّع_بروجريس_جلب_معلومات": "celery_progress.backend.GroupProgress.get_info",
    "سيليري_بروجريس_باكيند_كنون_نتيجة": "celery_progress.backend.KnownResult",
    "سيليري_بروجريس_باكيند_كنون_نتيجة_ريدي": "celery_progress.backend.KnownResult.ready",
    "سيليري_بروجريس_باكيند_كونسول_بروجريس_ريكوردير": "celery_progress.backend.ConsoleProgressRecorder",
    "سيليري_بروجريس_باكيند_كونسول_بروجريس_ريكوردير_ضبط_بروجريس": "celery_progress.backend.ConsoleProgressRecorder.set_progress",
    "سيليري_بروجريس_باكيند_مجرد_بروجريس_ريكوردير": "celery_progress.backend.AbstractProgressRecorder",
    "سيليري_بروجريس_باكيند_مجرد_بروجريس_ريكوردير_ضبط_بروجريس": "celery_progress.backend.AbstractProgressRecorder.set_progress",
    "سيليري_بروجريس_باكيند_مجرد_بروجريس_ريكوردير_ينكريمينت_بروجريس": "celery_progress.backend.AbstractProgressRecorder.increment_progress",
    "سيليري_بروجريس_عروض_جلب_بروجريس": "celery_progress.views.get_progress",
    "سيليري_بروجريس_عروض_جلب_جمّع_بروجريس": "celery_progress.views.get_group_progress",
    "سيليري_بروجريس_ويبسوكيتس_باكيند_كلوسينج_جمّع_سيند": "celery_progress.websockets.backend.closing_group_send",
    "سيليري_بروجريس_ويبسوكيتس_باكيند_ويب_سوكيت_بروجريس_ريكوردير": "celery_progress.websockets.backend.WebSocketProgressRecorder",
    "سيليري_بروجريس_ويبسوكيتس_باكيند_ويب_سوكيت_بروجريس_ريكوردير_بوش_حدّث": "celery_progress.websockets.backend.WebSocketProgressRecorder.push_update",
    "سيليري_بروجريس_ويبسوكيتس_باكيند_ويب_سوكيت_بروجريس_ريكوردير_ضبط_بروجريس": "celery_progress.websockets.backend.WebSocketProgressRecorder.set_progress",
}

CELERY_PROGRESS_CONSTS = {
    "سيليري_بروجريس_باكيند_بروجريس_STATE": "celery_progress.backend.PROGRESS_STATE",
}

IMPORT_MODULES = ['celery_progress', 'celery_progress.backend', 'celery_progress.views', 'celery_progress.websockets.backend']
IMPORT_CHECK = r"(?<![\w.])(?:celery_progress)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CELERY_PROGRESS_HELP = [
    "# celery_progress - مكتبة celery_progress للغة APL",
]

_CELERY_PROGRESS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _celery_progress_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CELERY_PROGRESS_CONSTS:
        return CELERY_PROGRESS_CONSTS[word]
    if word in CELERY_PROGRESS_FUNCS:
        return CELERY_PROGRESS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CELERY_PROGRESS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CELERY_PROGRESS_TOKEN.sub(_celery_progress_replace, text)
