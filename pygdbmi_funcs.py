"""مولّد تلقائياً — مكتبة pygdbmi لـ APL.

مكتبة pygdbmi للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pygdbmi، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYGDBMI_FUNCS = {
    "بيجدبمي_برينتكولور_برينت_جرين": "pygdbmi.printcolor.print_green",
    "بيجدبمي_برينتكولور_برينت_ريد": "pygdbmi.printcolor.print_red",
    "بيجدبمي_برينتكولور_برينت_سيان": "pygdbmi.printcolor.print_cyan",
    "بيجدبمي_برينتكولور_فمت_جرين": "pygdbmi.printcolor.fmt_green",
    "بيجدبمي_برينتكولور_فمت_سيان": "pygdbmi.printcolor.fmt_cyan",
    "بيجدبمي_جدبكونترولير_جدب_كونترولير": "pygdbmi.gdbcontroller.GdbController",
    "بيجدبمي_جدبكونترولير_جدب_كونترولير_اكتب": "pygdbmi.gdbcontroller.GdbController.write",
    "بيجدبمي_جدبكونترولير_جدب_كونترولير_جلب_جدب_ريسبونس": "pygdbmi.gdbcontroller.GdbController.get_gdb_response",
    "بيجدبمي_جدبكونترولير_جدب_كونترولير_سباون_جديد_جدب_سوبروسيس": "pygdbmi.gdbcontroller.GdbController.spawn_new_gdb_subprocess",
    "بيجدبمي_جدبكونترولير_جدب_كونترولير_يكسيت": "pygdbmi.gdbcontroller.GdbController.exit",
    "بيجدبمي_جدبميبارسير_بارس_ريسبونس": "pygdbmi.gdbmiparser.parse_response",
    "بيجدبمي_جدبميبارسير_ريسبونس_هل_فينيشيد": "pygdbmi.gdbmiparser.response_is_finished",
    "بيجدبمي_جدبيسكابيس_ادفانك_باست_نص_ويث_جدب_يسكابيس": "pygdbmi.gdbescapes.advance_past_string_with_gdb_escapes",
    "بيجدبمي_جدبيسكابيس_ونيسكاب": "pygdbmi.gdbescapes.unescape",
    "بيجدبمي_كونستانتس_جدب_مهلة_خطأ": "pygdbmi.constants.GdbTimeoutError",
    "بيجدبمي_نص_تدفق_نص_تدفق": "pygdbmi.StringStream.StringStream",
    "بيجدبمي_نص_تدفق_نص_تدفق_ابحث": "pygdbmi.StringStream.StringStream.seek",
    "بيجدبمي_نص_تدفق_نص_تدفق_ادفانك_باست_تشارس": "pygdbmi.StringStream.StringStream.advance_past_chars",
    "بيجدبمي_نص_تدفق_نص_تدفق_ادفانك_باست_نص_ويث_جدب_يسكابيس": "pygdbmi.StringStream.StringStream.advance_past_string_with_gdb_escapes",
    "بيجدبمي_نص_تدفق_نص_تدفق_اقرأ": "pygdbmi.StringStream.StringStream.read",
    "بيجدبمي_يو_ماناجير_يو_ماناجير": "pygdbmi.IoManager.IoManager",
    "بيجدبمي_يو_ماناجير_يو_ماناجير_اكتب": "pygdbmi.IoManager.IoManager.write",
    "بيجدبمي_يو_ماناجير_يو_ماناجير_جلب_جدب_ريسبونس": "pygdbmi.IoManager.IoManager.get_gdb_response",
}

PYGDBMI_CONSTS = {
    "بيجدبمي_برينتكولور_USING_نوافذ": "pygdbmi.printcolor.USING_WINDOWS",
    "بيجدبمي_جدبكونترولير_افتراضي_GDB_مهلة_SEC": "pygdbmi.gdbcontroller.DEFAULT_GDB_TIMEOUT_SEC",
    "بيجدبمي_جدبكونترولير_افتراضي_TIME_TO_CHECK_FOR_اديتيونال_اوتبوت_SEC": "pygdbmi.gdbcontroller.DEFAULT_TIME_TO_CHECK_FOR_ADDITIONAL_OUTPUT_SEC",
    "بيجدبمي_كونستانتس_USING_نوافذ": "pygdbmi.constants.USING_WINDOWS",
    "بيجدبمي_كونستانتس_افتراضي_GDB_مهلة_SEC": "pygdbmi.constants.DEFAULT_GDB_TIMEOUT_SEC",
    "بيجدبمي_كونستانتس_افتراضي_TIME_TO_CHECK_FOR_اديتيونال_اوتبوت_SEC": "pygdbmi.constants.DEFAULT_TIME_TO_CHECK_FOR_ADDITIONAL_OUTPUT_SEC",
    "بيجدبمي_يو_ماناجير_USING_نوافذ": "pygdbmi.IoManager.USING_WINDOWS",
    "بيجدبمي_يو_ماناجير_افتراضي_GDB_مهلة_SEC": "pygdbmi.IoManager.DEFAULT_GDB_TIMEOUT_SEC",
    "بيجدبمي_يو_ماناجير_افتراضي_TIME_TO_CHECK_FOR_اديتيونال_اوتبوت_SEC": "pygdbmi.IoManager.DEFAULT_TIME_TO_CHECK_FOR_ADDITIONAL_OUTPUT_SEC",
}

IMPORT_MODULES = ['pygdbmi', 'pygdbmi.IoManager', 'pygdbmi.StringStream', 'pygdbmi.constants', 'pygdbmi.gdbcontroller', 'pygdbmi.gdbescapes', 'pygdbmi.gdbmiparser', 'pygdbmi.printcolor']
IMPORT_CHECK = r"(?<![\w.])(?:pygdbmi)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYGDBMI_HELP = [
    "# pygdbmi - مكتبة pygdbmi للغة APL",
]

_PYGDBMI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pygdbmi_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYGDBMI_CONSTS:
        return PYGDBMI_CONSTS[word]
    if word in PYGDBMI_FUNCS:
        return PYGDBMI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYGDBMI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYGDBMI_TOKEN.sub(_pygdbmi_replace, text)
