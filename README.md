Last updated: 2026-12-04

# مكتبة yamale للغة APL

مكتبة yamale للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `yamale`.

## التثبيت

```
عمار مكتبة تحميل yamale
```

أو من داخل مشروعك:

```apl
استورد yamale
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `yamale`، فلازم تكون متسطبة:

```
pip install yamale
```

## الكلمات اللي بتضيفها

**66 عنصراً عربياً** (الدوال: 65، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يامال_ريديرس_يامل_ريدير_بارس_يامل` | `yamale.readers.yaml_reader.parse_yaml` | دالة |
| `يامال_ستشيما_داتاباث_بيانات_مسار` | `yamale.schema.datapath.DataPath` | دالة |
| `يامال_ستشيما_ستشيما_ستشيما` | `yamale.schema.schema.Schema` | دالة |
| `يامال_ستشيما_ستشيما_ستشيما_أضف_تضمين` | `yamale.schema.schema.Schema.add_include` | دالة |
| `يامال_ستشيما_ستشيما_ستشيما_فاليدات` | `yamale.schema.schema.Schema.validate` | دالة |
| `يامال_ستشيما_ستشيما_فاتال_فاليداتيون_خطأ` | `yamale.schema.schema.FatalValidationError` | دالة |
| `يامال_ستشيما_فاليداتيونريسولتس_فاليداتيون_نتيجة` | `yamale.schema.validationresults.ValidationResult` | دالة |
| `يامال_ستشيما_فاليداتيونريسولتس_نتيجة` | `yamale.schema.validationresults.Result` | دالة |
| `يامال_ستشيما_فاليداتيونريسولتس_نتيجة_هل_فاليد` | `yamale.schema.validationresults.Result.isValid` | دالة |
| `يامال_سينتاكس_بارسير_بارس` | `yamale.syntax.parser.parse` | دالة |
| `يامال_فاليداتورس_أساس_فاليداتور` | `yamale.validators.base.Validator` | دالة |
| `يامال_فاليداتورس_أساس_فاليداتور_جلب_اسم` | `yamale.validators.base.Validator.get_name` | دالة |
| `يامال_فاليداتورس_أساس_فاليداتور_فاليدات` | `yamale.validators.base.Validator.validate` | دالة |
| `يامال_فاليداتورس_أساس_فاليداتور_فيل` | `yamale.validators.base.Validator.fail` | دالة |
| `يامال_فاليداتورس_أساس_فاليداتور_هل_فاليد` | `yamale.validators.base.Validator.is_valid` | دالة |
| `يامال_فاليداتورس_فاليداتورس_أي` | `yamale.validators.validators.Any` | دالة |
| `يامال_فاليداتورس_فاليداتورس_بولين` | `yamale.validators.validators.Boolean` | دالة |
| `يامال_فاليداتورس_فاليداتورس_تضمين` | `yamale.validators.validators.Include` | دالة |
| `يامال_فاليداتورس_فاليداتورس_تضمين_جلب_اسم` | `yamale.validators.validators.Include.get_name` | دالة |
| `يامال_فاليداتورس_فاليداتورس_تيميستامب` | `yamale.validators.validators.Timestamp` | دالة |
| `يامال_فاليداتورس_فاليداتورس_رقم` | `yamale.validators.validators.Number` | دالة |
| `يامال_فاليداتورس_فاليداتورس_ريجيكس` | `yamale.validators.validators.Regex` | دالة |
| `يامال_فاليداتورس_فاليداتورس_ريجيكس_جلب_اسم` | `yamale.validators.validators.Regex.get_name` | دالة |
| `يامال_فاليداتورس_فاليداتورس_سوبسيت` | `yamale.validators.validators.Subset` | دالة |
| `يامال_فاليداتورس_فاليداتورس_سوبسيت_فيل` | `yamale.validators.validators.Subset.fail` | دالة |
| `يامال_فاليداتورس_فاليداتورس_سيم_فير` | `yamale.validators.validators.SemVer` | دالة |
| `يامال_فاليداتورس_فاليداتورس_طبّق` | `yamale.validators.validators.Map` | دالة |
| `يامال_فاليداتورس_فاليداتورس_قائمة` | `yamale.validators.validators.List` | دالة |
| `يامال_فاليداتورس_فاليداتورس_ماك` | `yamale.validators.validators.Mac` | دالة |
| `يامال_فاليداتورس_فاليداتورس_نص` | `yamale.validators.validators.String` | دالة |
| `يامال_فاليداتورس_فاليداتورس_نول` | `yamale.validators.validators.Null` | دالة |
| `يامال_فاليداتورس_فاليداتورس_يب` | `yamale.validators.validators.Ip` | دالة |
| `يامال_فاليداتورس_فاليداتورس_يب_يب_ادريس` | `yamale.validators.validators.Ip.ip_address` | دالة |
| `يامال_فاليداتورس_فاليداتورس_ينتيجير` | `yamale.validators.validators.Integer` | دالة |
| `يامال_فاليداتورس_فاليداتورس_ينوم` | `yamale.validators.validators.Enum` | دالة |
| `يامال_فاليداتورس_فاليداتورس_ينوم_فيل` | `yamale.validators.validators.Enum.fail` | دالة |
| `يامال_فاليداتورس_فاليداتورس_يوم` | `yamale.validators.validators.Day` | دالة |
| `يامال_فاليداتورس_كونسترينتس_أدنى` | `yamale.validators.constraints.Min` | دالة |
| `يامال_فاليداتورس_كونسترينتس_أقصى` | `yamale.validators.constraints.Max` | دالة |
| `يامال_فاليداتورس_كونسترينتس_تشاراكتير_استثناء` | `yamale.validators.constraints.CharacterExclude` | دالة |
| `يامال_فاليداتورس_كونسترينتس_طول_أدنى` | `yamale.validators.constraints.LengthMin` | دالة |
| `يامال_فاليداتورس_كونسترينتس_طول_أقصى` | `yamale.validators.constraints.LengthMax` | دالة |
| `يامال_فاليداتورس_كونسترينتس_كونسترينت` | `yamale.validators.constraints.Constraint` | دالة |
| `يامال_فاليداتورس_كونسترينتس_كونسترينت_جلب_كوارج` | `yamale.validators.constraints.Constraint.get_kwarg` | دالة |
| `يامال_فاليداتورس_كونسترينتس_كونسترينت_هل_فاليد` | `yamale.validators.constraints.Constraint.is_valid` | دالة |
| `يامال_فاليداتورس_كونسترينتس_مفتاح` | `yamale.validators.constraints.Key` | دالة |
| `يامال_فاليداتورس_كونسترينتس_نص_ستارتس_ويث` | `yamale.validators.constraints.StringStartsWith` | دالة |
| `يامال_فاليداتورس_كونسترينتس_نص_مطابقات` | `yamale.validators.constraints.StringMatches` | دالة |
| `يامال_فاليداتورس_كونسترينتس_نص_نهاية_ويث` | `yamale.validators.constraints.StringEndsWith` | دالة |
| `يامال_فاليداتورس_كونسترينتس_نص_يكوالس` | `yamale.validators.constraints.StringEquals` | دالة |
| `يامال_فاليداتورس_كونسترينتس_يب_فيرسيون` | `yamale.validators.constraints.IpVersion` | دالة |
| `يامال_كوماند_سطر_مين` | `yamale.command_line.main` | دالة |
| `يامال_وتيل_إلى_ونيكود` | `yamale.util.to_unicode` | دالة |
| `يامال_وتيل_جلب_تكرار` | `yamale.util.get_iter` | دالة |
| `يامال_وتيل_جلب_سوبكلاسيس` | `yamale.util.get_subclasses` | دالة |
| `يامال_وتيل_جلب_مفاتيح` | `yamale.util.get_keys` | دالة |
| `يامال_وتيل_هل_طبّق` | `yamale.util.is_map` | دالة |
| `يامال_وتيل_هل_قائمة` | `yamale.util.is_list` | دالة |
| `يامال_وتيل_يستر` | `yamale.util.isstr` | دالة |
| `يامال_يامال_تيستكاس_يامال_تيست_كاس` | `yamale.yamale_testcase.YamaleTestCase` | دالة |
| `يامال_يامال_تيستكاس_يامال_تيست_كاس_فاليدات` | `yamale.yamale_testcase.YamaleTestCase.validate` | دالة |
| `يامال_يامال_خطأ_يامال_خطأ` | `yamale.yamale_error.YamaleError` | دالة |
| `يامال_يامال_فاليدات` | `yamale.yamale.validate` | دالة |
| `يامال_يامال_ماك_بيانات` | `yamale.yamale.make_data` | دالة |
| `يامال_يامال_ماك_ستشيما` | `yamale.yamale.make_schema` | دالة |
| `يامال_فيرسيون_FNAME` | `yamale.version.FNAME` | ثابت |
