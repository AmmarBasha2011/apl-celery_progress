Last updated: 2026-12-05

# مكتبة celery_progress للغة APL

مكتبة celery_progress للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `celery_progress`.

## التثبيت

```
عمار مكتبة تحميل celery_progress
```

أو من داخل مشروعك:

```apl
استورد celery_progress
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `celery_progress`، فلازم تكون متسطبة:

```
pip install celery-progress
```

## الكلمات اللي بتضيفها

**23 عنصراً عربياً** (الدوال: 22، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سيليري_بروجريس_باكيند_أساس_بروجريس_ريكوردير` | `celery_progress.backend.BaseProgressRecorder` | دالة |
| `سيليري_بروجريس_باكيند_أساس_بروجريس_ريكوردير_ضبط_بروجريس` | `celery_progress.backend.BaseProgressRecorder.set_progress` | دالة |
| `سيليري_بروجريس_باكيند_أساس_بروجريس_ريكوردير_ينكريمينت_بروجريس` | `celery_progress.backend.BaseProgressRecorder.increment_progress` | دالة |
| `سيليري_بروجريس_باكيند_بروجريس` | `celery_progress.backend.Progress` | دالة |
| `سيليري_بروجريس_باكيند_بروجريس_جلب_معلومات` | `celery_progress.backend.Progress.get_info` | دالة |
| `سيليري_بروجريس_باكيند_بروجريس_ريكوردير` | `celery_progress.backend.ProgressRecorder` | دالة |
| `سيليري_بروجريس_باكيند_بروجريس_ريكوردير_ضبط_بروجريس` | `celery_progress.backend.ProgressRecorder.set_progress` | دالة |
| `سيليري_بروجريس_باكيند_جمّع_بروجريس` | `celery_progress.backend.GroupProgress` | دالة |
| `سيليري_بروجريس_باكيند_جمّع_بروجريس_جلب_معلومات` | `celery_progress.backend.GroupProgress.get_info` | دالة |
| `سيليري_بروجريس_باكيند_كنون_نتيجة` | `celery_progress.backend.KnownResult` | دالة |
| `سيليري_بروجريس_باكيند_كنون_نتيجة_ريدي` | `celery_progress.backend.KnownResult.ready` | دالة |
| `سيليري_بروجريس_باكيند_كونسول_بروجريس_ريكوردير` | `celery_progress.backend.ConsoleProgressRecorder` | دالة |
| `سيليري_بروجريس_باكيند_كونسول_بروجريس_ريكوردير_ضبط_بروجريس` | `celery_progress.backend.ConsoleProgressRecorder.set_progress` | دالة |
| `سيليري_بروجريس_باكيند_مجرد_بروجريس_ريكوردير` | `celery_progress.backend.AbstractProgressRecorder` | دالة |
| `سيليري_بروجريس_باكيند_مجرد_بروجريس_ريكوردير_ضبط_بروجريس` | `celery_progress.backend.AbstractProgressRecorder.set_progress` | دالة |
| `سيليري_بروجريس_باكيند_مجرد_بروجريس_ريكوردير_ينكريمينت_بروجريس` | `celery_progress.backend.AbstractProgressRecorder.increment_progress` | دالة |
| `سيليري_بروجريس_عروض_جلب_بروجريس` | `celery_progress.views.get_progress` | دالة |
| `سيليري_بروجريس_عروض_جلب_جمّع_بروجريس` | `celery_progress.views.get_group_progress` | دالة |
| `سيليري_بروجريس_ويبسوكيتس_باكيند_كلوسينج_جمّع_سيند` | `celery_progress.websockets.backend.closing_group_send` | دالة |
| `سيليري_بروجريس_ويبسوكيتس_باكيند_ويب_سوكيت_بروجريس_ريكوردير` | `celery_progress.websockets.backend.WebSocketProgressRecorder` | دالة |
| `سيليري_بروجريس_ويبسوكيتس_باكيند_ويب_سوكيت_بروجريس_ريكوردير_بوش_حدّث` | `celery_progress.websockets.backend.WebSocketProgressRecorder.push_update` | دالة |
| `سيليري_بروجريس_ويبسوكيتس_باكيند_ويب_سوكيت_بروجريس_ريكوردير_ضبط_بروجريس` | `celery_progress.websockets.backend.WebSocketProgressRecorder.set_progress` | دالة |
| `سيليري_بروجريس_باكيند_بروجريس_STATE` | `celery_progress.backend.PROGRESS_STATE` | ثابت |
