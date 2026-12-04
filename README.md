# مكتبة pygdbmi للغة APL

مكتبة pygdbmi للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pygdbmi`.

## التثبيت

```
عمار مكتبة تحميل pygdbmi
```

أو من داخل مشروعك:

```apl
استورد pygdbmi
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pygdbmi`، فلازم تكون متسطبة:

```
pip install pygdbmi
```

## الكلمات اللي بتضيفها

**32 عنصراً عربياً** (الدوال: 23، الثوابت: 9).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيجدبمي_برينتكولور_برينت_جرين` | `pygdbmi.printcolor.print_green` | دالة |
| `بيجدبمي_برينتكولور_برينت_ريد` | `pygdbmi.printcolor.print_red` | دالة |
| `بيجدبمي_برينتكولور_برينت_سيان` | `pygdbmi.printcolor.print_cyan` | دالة |
| `بيجدبمي_برينتكولور_فمت_جرين` | `pygdbmi.printcolor.fmt_green` | دالة |
| `بيجدبمي_برينتكولور_فمت_سيان` | `pygdbmi.printcolor.fmt_cyan` | دالة |
| `بيجدبمي_جدبكونترولير_جدب_كونترولير` | `pygdbmi.gdbcontroller.GdbController` | دالة |
| `بيجدبمي_جدبكونترولير_جدب_كونترولير_اكتب` | `pygdbmi.gdbcontroller.GdbController.write` | دالة |
| `بيجدبمي_جدبكونترولير_جدب_كونترولير_جلب_جدب_ريسبونس` | `pygdbmi.gdbcontroller.GdbController.get_gdb_response` | دالة |
| `بيجدبمي_جدبكونترولير_جدب_كونترولير_سباون_جديد_جدب_سوبروسيس` | `pygdbmi.gdbcontroller.GdbController.spawn_new_gdb_subprocess` | دالة |
| `بيجدبمي_جدبكونترولير_جدب_كونترولير_يكسيت` | `pygdbmi.gdbcontroller.GdbController.exit` | دالة |
| `بيجدبمي_جدبميبارسير_بارس_ريسبونس` | `pygdbmi.gdbmiparser.parse_response` | دالة |
| `بيجدبمي_جدبميبارسير_ريسبونس_هل_فينيشيد` | `pygdbmi.gdbmiparser.response_is_finished` | دالة |
| `بيجدبمي_جدبيسكابيس_ادفانك_باست_نص_ويث_جدب_يسكابيس` | `pygdbmi.gdbescapes.advance_past_string_with_gdb_escapes` | دالة |
| `بيجدبمي_جدبيسكابيس_ونيسكاب` | `pygdbmi.gdbescapes.unescape` | دالة |
| `بيجدبمي_كونستانتس_جدب_مهلة_خطأ` | `pygdbmi.constants.GdbTimeoutError` | دالة |
| `بيجدبمي_نص_تدفق_نص_تدفق` | `pygdbmi.StringStream.StringStream` | دالة |
| `بيجدبمي_نص_تدفق_نص_تدفق_ابحث` | `pygdbmi.StringStream.StringStream.seek` | دالة |
| `بيجدبمي_نص_تدفق_نص_تدفق_ادفانك_باست_تشارس` | `pygdbmi.StringStream.StringStream.advance_past_chars` | دالة |
| `بيجدبمي_نص_تدفق_نص_تدفق_ادفانك_باست_نص_ويث_جدب_يسكابيس` | `pygdbmi.StringStream.StringStream.advance_past_string_with_gdb_escapes` | دالة |
| `بيجدبمي_نص_تدفق_نص_تدفق_اقرأ` | `pygdbmi.StringStream.StringStream.read` | دالة |
| `بيجدبمي_يو_ماناجير_يو_ماناجير` | `pygdbmi.IoManager.IoManager` | دالة |
| `بيجدبمي_يو_ماناجير_يو_ماناجير_اكتب` | `pygdbmi.IoManager.IoManager.write` | دالة |
| `بيجدبمي_يو_ماناجير_يو_ماناجير_جلب_جدب_ريسبونس` | `pygdbmi.IoManager.IoManager.get_gdb_response` | دالة |
| `بيجدبمي_برينتكولور_USING_نوافذ` | `pygdbmi.printcolor.USING_WINDOWS` | ثابت |
| `بيجدبمي_جدبكونترولير_افتراضي_GDB_مهلة_SEC` | `pygdbmi.gdbcontroller.DEFAULT_GDB_TIMEOUT_SEC` | ثابت |
| `بيجدبمي_جدبكونترولير_افتراضي_TIME_TO_CHECK_FOR_اديتيونال_اوتبوت_SEC` | `pygdbmi.gdbcontroller.DEFAULT_TIME_TO_CHECK_FOR_ADDITIONAL_OUTPUT_SEC` | ثابت |
| `بيجدبمي_كونستانتس_USING_نوافذ` | `pygdbmi.constants.USING_WINDOWS` | ثابت |
| `بيجدبمي_كونستانتس_افتراضي_GDB_مهلة_SEC` | `pygdbmi.constants.DEFAULT_GDB_TIMEOUT_SEC` | ثابت |
| `بيجدبمي_كونستانتس_افتراضي_TIME_TO_CHECK_FOR_اديتيونال_اوتبوت_SEC` | `pygdbmi.constants.DEFAULT_TIME_TO_CHECK_FOR_ADDITIONAL_OUTPUT_SEC` | ثابت |
| `بيجدبمي_يو_ماناجير_USING_نوافذ` | `pygdbmi.IoManager.USING_WINDOWS` | ثابت |
| `بيجدبمي_يو_ماناجير_افتراضي_GDB_مهلة_SEC` | `pygdbmi.IoManager.DEFAULT_GDB_TIMEOUT_SEC` | ثابت |
| `بيجدبمي_يو_ماناجير_افتراضي_TIME_TO_CHECK_FOR_اديتيونال_اوتبوت_SEC` | `pygdbmi.IoManager.DEFAULT_TIME_TO_CHECK_FOR_ADDITIONAL_OUTPUT_SEC` | ثابت |
