# مكتبة fpgen للغة APL

مكتبة fpgen للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `fpgen`.

## التثبيت

```
عمار مكتبة تحميل fpgen
```

أو من داخل مشروعك:

```apl
استورد fpgen
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `fpgen`، فلازم تكون متسطبة:

```
pip install fpgen
```

## الكلمات اللي بتضيفها

**52 عنصراً عربياً** (الدوال: 50، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فبجين_بكجمان_احذف_موديل` | `fpgen.pkgman.remove_model` | دالة |
| `فبجين_بكجمان_اسيرت_دونلوديد` | `fpgen.pkgman.assert_downloaded` | دالة |
| `فبجين_بكجمان_دونلود_موديل` | `fpgen.pkgman.download_model` | دالة |
| `فبجين_بكجمان_ديكومبريس_موديل` | `fpgen.pkgman.decompress_model` | دالة |
| `فبجين_بكجمان_ريكومبريس_موديل` | `fpgen.pkgman.recompress_model` | دالة |
| `فبجين_بكجمان_فيليس_ار_ريسينت` | `fpgen.pkgman.files_are_recent` | دالة |
| `فبجين_بكجمان_موديل_بولير` | `fpgen.pkgman.ModelPuller` | دالة |
| `فبجين_بكجمان_موديل_بولير_تشيك_اسيت` | `fpgen.pkgman.ModelPuller.check_asset` | دالة |
| `فبجين_بكجمان_موديل_بولير_جلب_اسيت` | `fpgen.pkgman.ModelPuller.get_asset` | دالة |
| `فبجين_بكجمان_موديل_بولير_دونلود` | `fpgen.pkgman.ModelPuller.download` | دالة |
| `فبجين_بكجمان_موديل_بولير_ميسينج_اسيت_خطأ` | `fpgen.pkgman.ModelPuller.missing_asset_error` | دالة |
| `فبجين_بكجمان_يكستراكت_جسون` | `fpgen.pkgman.extract_json` | دالة |
| `فبجين_بيسيان_نيتورك_بيسيان_نود` | `fpgen.bayesian_network.BayesianNode` | دالة |
| `فبجين_بيسيان_نيتورك_بيسيان_نود_جلب_بروبابيليتيس_جيفين_كنون_قيم` | `fpgen.bayesian_network.BayesianNode.get_probabilities_given_known_values` | دالة |
| `فبجين_بيسيان_نيتورك_بيسيان_نيتورك` | `fpgen.bayesian_network.BayesianNetwork` | دالة |
| `فبجين_بيسيان_نيتورك_بيسيان_نيتورك_تراك` | `fpgen.bayesian_network.BayesianNetwork.trace` | دالة |
| `فبجين_بيسيان_نيتورك_بيسيان_نيتورك_جلب_ديستريبوتيون_فور_نود` | `fpgen.bayesian_network.BayesianNetwork.get_distribution_for_node` | دالة |
| `فبجين_بيسيان_نيتورك_بيسيان_نيتورك_جلب_شاريد_بوسيبيليتيس` | `fpgen.bayesian_network.BayesianNetwork.get_shared_possibilities` | دالة |
| `فبجين_بيسيان_نيتورك_بيسيان_نيتورك_جلب_كل_انسيستورس` | `fpgen.bayesian_network.BayesianNetwork.get_all_ancestors` | دالة |
| `فبجين_بيسيان_نيتورك_بيسيان_نيتورك_جينيرات_سيرتين_نوديس` | `fpgen.bayesian_network.BayesianNetwork.generate_certain_nodes` | دالة |
| `فبجين_بيسيان_نيتورك_بيسيان_نيتورك_جينيرات_كونسيستينت_عينة` | `fpgen.bayesian_network.BayesianNetwork.generate_consistent_sample` | دالة |
| `فبجين_بيسيان_نيتورك_بيسيان_نيتورك_عينة_قيمة_فروم_ديستريبوتيون` | `fpgen.bayesian_network.BayesianNetwork.sample_value_from_distribution` | دالة |
| `فبجين_بيسيان_نيتورك_بيسيان_نيتورك_فاليدات_يفيدينك` | `fpgen.bayesian_network.BayesianNetwork.validate_evidence` | دالة |
| `فبجين_بيسيان_نيتورك_كوليكت_بارينتس` | `fpgen.bayesian_network.collect_parents` | دالة |
| `فبجين_جينيراتور_جينيرات` | `fpgen.generator.generate` | دالة |
| `فبجين_جينيراتور_جينيرات_تارجيت` | `fpgen.generator.generate_target` | دالة |
| `فبجين_جينيراتور_جينيراتور` | `fpgen.generator.Generator` | دالة |
| `فبجين_جينيراتور_جينيراتور_تراك` | `fpgen.generator.Generator.trace` | دالة |
| `فبجين_جينيراتور_جينيراتور_جينيرات` | `fpgen.generator.Generator.generate` | دالة |
| `فبجين_جينيراتور_جينيراتور_جينيرات_تارجيت` | `fpgen.generator.Generator.generate_target` | دالة |
| `فبجين_ستروكتس_كاس_ينسينسيتيف_قاموس` | `fpgen.structs.CaseInsensitiveDict` | دالة |
| `فبجين_ستروكتس_كاس_ينسينسيتيف_قاموس_اسحب` | `fpgen.structs.CaseInsensitiveDict.pop` | دالة |
| `فبجين_ستروكتس_كاس_ينسينسيتيف_قاموس_جلب` | `fpgen.structs.CaseInsensitiveDict.get` | دالة |
| `فبجين_ستروكتس_كاس_ينسينسيتيف_قاموس_حدّث` | `fpgen.structs.CaseInsensitiveDict.update` | دالة |
| `فبجين_ستروكتس_كاس_ينسينسيتيف_قاموس_ضبط_افتراضي` | `fpgen.structs.CaseInsensitiveDict.setdefault` | دالة |
| `فبجين_ستروكتس_كاس_ينسينسيتيف_قاموس_يملك_مفتاح` | `fpgen.structs.CaseInsensitiveDict.has_key` | دالة |
| `فبجين_وتيلس_بويلد_يفيدينك` | `fpgen.utils.build_evidence` | دالة |
| `فبجين_وتيلس_كويري` | `fpgen.utils.query` | دالة |
| `فبجين_ونباكير_أساس_85_إلى_صحيح` | `fpgen.unpacker.base85_to_int` | دالة |
| `فبجين_ونباكير_جلب_دات_ملف` | `fpgen.unpacker.get_dat_file` | دالة |
| `فبجين_ونباكير_حمّل_قيم_جسون` | `fpgen.unpacker.load_values_json` | دالة |
| `فبجين_ونباكير_لوكوب_قيمة` | `fpgen.unpacker.lookup_value` | دالة |
| `فبجين_ونباكير_لوكوب_قيمة_قائمة` | `fpgen.unpacker.lookup_value_list` | دالة |
| `فبجين_يكسيبتيونس_ريستريكتيف_كونسترينتس` | `fpgen.exceptions.RestrictiveConstraints` | دالة |
| `فبجين_يكسيبتيونس_كانوت_تراك_لارج_إعداد_سباك` | `fpgen.exceptions.CannotTraceLargeConfigSpace` | دالة |
| `فبجين_يكسيبتيونس_ميسينج_ريليس` | `fpgen.exceptions.MissingRelease` | دالة |
| `فبجين_يكسيبتيونس_نود_مسار_خطأ` | `fpgen.exceptions.NodePathError` | دالة |
| `فبجين_يكسيبتيونس_نيتورك_خطأ` | `fpgen.exceptions.NetworkError` | دالة |
| `فبجين_يكسيبتيونس_ينفاليد_كونسترينتس` | `fpgen.exceptions.InvalidConstraints` | دالة |
| `فبجين_يكسيبتيونس_ينفاليد_نود` | `fpgen.exceptions.InvalidNode` | دالة |
| `فبجين_بكجمان_جيثوب_REPO` | `fpgen.pkgman.GITHUB_REPO` | ثابت |
| `فبجين_بيسيان_نيتورك_BEAM_WIDTH` | `fpgen.bayesian_network.BEAM_WIDTH` | ثابت |
