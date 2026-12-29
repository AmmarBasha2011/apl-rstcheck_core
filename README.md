Last updated: 2026-12-05

# مكتبة rstcheck_core للغة APL

مكتبة rstcheck_core للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `rstcheck_core`.

## التثبيت

```
عمار مكتبة تحميل rstcheck_core
```

أو من داخل مشروعك:

```apl
استورد rstcheck_core
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `rstcheck_core`، فلازم تكون متسطبة:

```
pip install rstcheck-core
```

## الكلمات اللي بتضيفها

**42 عنصراً عربياً** (الدوال: 42، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `رستشيك_كور_أنواع_كونستروكت_يجنور_قاموس` | `rstcheck_core.types.construct_ignore_dict` | دالة |
| `رستشيك_كور_أنواع_لينت_خطأ` | `rstcheck_core.types.LintError` | دالة |
| `رستشيك_كور_أنواع_يجنور_قاموس` | `rstcheck_core.types.IgnoreDict` | دالة |
| `رستشيك_كور_أنواع_ينلين_إعداد` | `rstcheck_core.types.InlineConfig` | دالة |
| `رستشيك_كور_أنواع_ينلين_فلو_كونترول` | `rstcheck_core.types.InlineFlowControl` | دالة |
| `رستشيك_كور_إعداد_حمّل_إعداد_ملف` | `rstcheck_core.config.load_config_file` | دالة |
| `رستشيك_كور_إعداد_حمّل_إعداد_ملف_فروم_دير` | `rstcheck_core.config.load_config_file_from_dir` | دالة |
| `رستشيك_كور_إعداد_حمّل_إعداد_ملف_فروم_دير_تري` | `rstcheck_core.config.load_config_file_from_dir_tree` | دالة |
| `رستشيك_كور_إعداد_حمّل_إعداد_ملف_فروم_مسار` | `rstcheck_core.config.load_config_file_from_path` | دالة |
| `رستشيك_كور_إعداد_رستشيك_إعداد` | `rstcheck_core.config.RstcheckConfig` | دالة |
| `رستشيك_كور_إعداد_رستشيك_إعداد_ملف` | `rstcheck_core.config.RstcheckConfigFile` | دالة |
| `رستشيك_كور_إعداد_رستشيك_إعداد_ملف_اربط_ريجيكس_نص` | `rstcheck_core.config.RstcheckConfigFile.join_regex_str` | دالة |
| `رستشيك_كور_إعداد_رستشيك_إعداد_ملف_فاليد_ريبورت_ليفيل` | `rstcheck_core.config.RstcheckConfigFile.valid_report_level` | دالة |
| `رستشيك_كور_إعداد_رستشيك_إعداد_ملف_قسّم_نص` | `rstcheck_core.config.RstcheckConfigFile.split_str` | دالة |
| `رستشيك_كور_إعداد_ريبورت_ليفيل` | `rstcheck_core.config.ReportLevel` | دالة |
| `رستشيك_كور_إعداد_ميرج_كونفيجس` | `rstcheck_core.config.merge_configs` | دالة |
| `رستشيك_كور_تشيكير_تشيك_ساورك` | `rstcheck_core.checker.check_source` | دالة |
| `رستشيك_كور_تشيكير_تشيك_ملف` | `rstcheck_core.checker.check_file` | دالة |
| `رستشيك_كور_تشيكير_كود_بلوك_تشيكير` | `rstcheck_core.checker.CodeBlockChecker` | دالة |
| `رستشيك_كور_تشيكير_كود_بلوك_تشيكير_إنشاء_تشيكير` | `rstcheck_core.checker.CodeBlockChecker.create_checker` | دالة |
| `رستشيك_كور_تشيكير_كود_بلوك_تشيكير_تشيك` | `rstcheck_core.checker.CodeBlockChecker.check` | دالة |
| `رستشيك_كور_تشيكير_كود_بلوك_تشيكير_تشيك_باش` | `rstcheck_core.checker.CodeBlockChecker.check_bash` | دالة |
| `رستشيك_كور_تشيكير_كود_بلوك_تشيكير_تشيك_بيثون` | `rstcheck_core.checker.CodeBlockChecker.check_python` | دالة |
| `رستشيك_كور_تشيكير_كود_بلوك_تشيكير_تشيك_جسون` | `rstcheck_core.checker.CodeBlockChecker.check_json` | دالة |
| `رستشيك_كور_تشيكير_كود_بلوك_تشيكير_تشيك_دوكتيست` | `rstcheck_core.checker.CodeBlockChecker.check_doctest` | دالة |
| `رستشيك_كور_تشيكير_كود_بلوك_تشيكير_تشيك_رست` | `rstcheck_core.checker.CodeBlockChecker.check_rst` | دالة |
| `رستشيك_كور_تشيكير_كود_بلوك_تشيكير_تشيك_ك` | `rstcheck_core.checker.CodeBlockChecker.check_c` | دالة |
| `رستشيك_كور_تشيكير_كود_بلوك_تشيكير_تشيك_كب` | `rstcheck_core.checker.CodeBlockChecker.check_cpp` | دالة |
| `رستشيك_كور_تشيكير_كود_بلوك_تشيكير_تشيك_كسمل` | `rstcheck_core.checker.CodeBlockChecker.check_xml` | دالة |
| `رستشيك_كور_تشيكير_كود_بلوك_تشيكير_تشيك_يامل` | `rstcheck_core.checker.CodeBlockChecker.check_yaml` | دالة |
| `رستشيك_كور_تشيكير_كود_بلوك_تشيكير_لانجواج_هل_سوبورتيد` | `rstcheck_core.checker.CodeBlockChecker.language_is_supported` | دالة |
| `رستشيك_كور_رونير_رستشيك_مين_رونير` | `rstcheck_core.runner.RstcheckMainRunner` | دالة |
| `رستشيك_كور_رونير_رستشيك_مين_رونير_برينت_نتيجة` | `rstcheck_core.runner.RstcheckMainRunner.print_result` | دالة |
| `رستشيك_كور_رونير_رستشيك_مين_رونير_تشيك` | `rstcheck_core.runner.RstcheckMainRunner.check` | دالة |
| `رستشيك_كور_رونير_رستشيك_مين_رونير_حدّث_ملف_قائمة` | `rstcheck_core.runner.RstcheckMainRunner.update_file_list` | دالة |
| `رستشيك_كور_رونير_رستشيك_مين_رونير_حمّل_إعداد_ملف` | `rstcheck_core.runner.RstcheckMainRunner.load_config_file` | دالة |
| `رستشيك_كور_رونير_رستشيك_مين_رونير_شغّل` | `rstcheck_core.runner.RstcheckMainRunner.run` | دالة |
| `رستشيك_كور_ينلين_إعداد_جد_كود_بلوك_يجنور_أسطر` | `rstcheck_core.inline_config.find_code_block_ignore_lines` | دالة |
| `رستشيك_كور_ينلين_إعداد_جد_يجنوريد_ديريكتيفيس` | `rstcheck_core.inline_config.find_ignored_directives` | دالة |
| `رستشيك_كور_ينلين_إعداد_جد_يجنوريد_روليس` | `rstcheck_core.inline_config.find_ignored_roles` | دالة |
| `رستشيك_كور_ينلين_إعداد_جد_يجنوريد_سوبستيتوتيونس` | `rstcheck_core.inline_config.find_ignored_substitutions` | دالة |
| `رستشيك_كور_ينلين_إعداد_جد_يجنوريد_لانجواجيس` | `rstcheck_core.inline_config.find_ignored_languages` | دالة |
