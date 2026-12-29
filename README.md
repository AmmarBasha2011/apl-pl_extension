Last updated: 2026-12-08

# مكتبة pl_extension للغة APL

مكتبة pl_extension للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pl_extension`.

## التثبيت

```
عمار مكتبة تحميل pl_extension
```

أو من داخل مشروعك:

```apl
استورد pl_extension
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pl_extension`، فلازم تكون متسطبة:

```
pip install pl-extension
```

## الكلمات اللي بتضيفها

**19 عنصراً عربياً** (الدوال: 14، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بل_يكستينسيون_لوجيرس_تسجيل_لوجير_تسجيل_لوجير` | `pl_extension.loggers.logging_logger.LoggingLogger` | دالة |
| `بل_يكستينسيون_لوجيرس_تسجيل_لوجير_تسجيل_لوجير_خطأ` | `pl_extension.loggers.logging_logger.LoggingLogger.error` | دالة |
| `بل_يكستينسيون_لوجيرس_تسجيل_لوجير_تسجيل_لوجير_سجل_ميتريكس` | `pl_extension.loggers.logging_logger.LoggingLogger.log_metrics` | دالة |
| `بل_يكستينسيون_لوجيرس_تسجيل_لوجير_تسجيل_لوجير_سجل_هيبيربارامس` | `pl_extension.loggers.logging_logger.LoggingLogger.log_hyperparams` | دالة |
| `بل_يكستينسيون_لوجيرس_تسجيل_لوجير_تسجيل_لوجير_معلومات` | `pl_extension.loggers.logging_logger.LoggingLogger.info` | دالة |
| `بل_يكستينسيون_لوجيرس_تسجيل_لوجير_تسجيل_لوجير_وارنينج` | `pl_extension.loggers.logging_logger.LoggingLogger.warning` | دالة |
| `بل_يكستينسيون_لوجيرس_ملفلو_لوجير_ML_فلو_لوجير` | `pl_extension.loggers.mlflow_logger.MLFlowLogger` | دالة |
| `بل_يكستينسيون_وتيليتيس_إعداد_أضف_خيارات` | `pl_extension.utilities.config.add_options` | دالة |
| `بل_يكستينسيون_وتيليتيس_إعداد_ابلي_خيارات` | `pl_extension.utilities.config.apply_options` | دالة |
| `بل_يكستينسيون_وتيليتيس_إعداد_حدّث_إعداد` | `pl_extension.utilities.config.update_config` | دالة |
| `بل_يكستينسيون_وتيليتيس_راند_وقت_نص` | `pl_extension.utilities.rand.time_string` | دالة |
| `بل_يكستينسيون_وتيليتيس_ملف_يو_افتح_ملف` | `pl_extension.utilities.file_io.open_file` | دالة |
| `بل_يكستينسيون_وتيليتيس_ملف_يو_حمّل_ملف` | `pl_extension.utilities.file_io.load_file` | دالة |
| `بل_يكستينسيون_وتيليتيس_ينف_تشيك_فيرسيون` | `pl_extension.utilities.env.check_version` | دالة |
| `بل_يكستينسيون_وتيليتيس_ملف_يو_HDFS_CACHE` | `pl_extension.utilities.file_io.HDFS_CACHE` | ثابت |
| `بل_يكستينسيون_وتيليتيس_ملف_يو_MMCV_ينستاليد` | `pl_extension.utilities.file_io.MMCV_INSTALLED` | ثابت |
| `بل_يكستينسيون_وتيليتيس_ينف_HDFS_CACHE` | `pl_extension.utilities.env.HDFS_CACHE` | ثابت |
| `بل_يكستينسيون_وتيليتيس_ينف_MMCV_ينستاليد` | `pl_extension.utilities.env.MMCV_INSTALLED` | ثابت |
| `بل_يكستينسيون_وتيليتيس_ينف_PL_يكستينسيون_CACHE` | `pl_extension.utilities.env.PL_EXTENSION_CACHE` | ثابت |
