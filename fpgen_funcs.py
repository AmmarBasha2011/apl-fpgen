"""مولّد تلقائياً — مكتبة fpgen لـ APL.

مكتبة fpgen للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fpgen، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FPGEN_FUNCS = {
    "فبجين_بكجمان_احذف_موديل": "fpgen.pkgman.remove_model",
    "فبجين_بكجمان_اسيرت_دونلوديد": "fpgen.pkgman.assert_downloaded",
    "فبجين_بكجمان_دونلود_موديل": "fpgen.pkgman.download_model",
    "فبجين_بكجمان_ديكومبريس_موديل": "fpgen.pkgman.decompress_model",
    "فبجين_بكجمان_ريكومبريس_موديل": "fpgen.pkgman.recompress_model",
    "فبجين_بكجمان_فيليس_ار_ريسينت": "fpgen.pkgman.files_are_recent",
    "فبجين_بكجمان_موديل_بولير": "fpgen.pkgman.ModelPuller",
    "فبجين_بكجمان_موديل_بولير_تشيك_اسيت": "fpgen.pkgman.ModelPuller.check_asset",
    "فبجين_بكجمان_موديل_بولير_جلب_اسيت": "fpgen.pkgman.ModelPuller.get_asset",
    "فبجين_بكجمان_موديل_بولير_دونلود": "fpgen.pkgman.ModelPuller.download",
    "فبجين_بكجمان_موديل_بولير_ميسينج_اسيت_خطأ": "fpgen.pkgman.ModelPuller.missing_asset_error",
    "فبجين_بكجمان_يكستراكت_جسون": "fpgen.pkgman.extract_json",
    "فبجين_بيسيان_نيتورك_بيسيان_نود": "fpgen.bayesian_network.BayesianNode",
    "فبجين_بيسيان_نيتورك_بيسيان_نود_جلب_بروبابيليتيس_جيفين_كنون_قيم": "fpgen.bayesian_network.BayesianNode.get_probabilities_given_known_values",
    "فبجين_بيسيان_نيتورك_بيسيان_نيتورك": "fpgen.bayesian_network.BayesianNetwork",
    "فبجين_بيسيان_نيتورك_بيسيان_نيتورك_تراك": "fpgen.bayesian_network.BayesianNetwork.trace",
    "فبجين_بيسيان_نيتورك_بيسيان_نيتورك_جلب_ديستريبوتيون_فور_نود": "fpgen.bayesian_network.BayesianNetwork.get_distribution_for_node",
    "فبجين_بيسيان_نيتورك_بيسيان_نيتورك_جلب_شاريد_بوسيبيليتيس": "fpgen.bayesian_network.BayesianNetwork.get_shared_possibilities",
    "فبجين_بيسيان_نيتورك_بيسيان_نيتورك_جلب_كل_انسيستورس": "fpgen.bayesian_network.BayesianNetwork.get_all_ancestors",
    "فبجين_بيسيان_نيتورك_بيسيان_نيتورك_جينيرات_سيرتين_نوديس": "fpgen.bayesian_network.BayesianNetwork.generate_certain_nodes",
    "فبجين_بيسيان_نيتورك_بيسيان_نيتورك_جينيرات_كونسيستينت_عينة": "fpgen.bayesian_network.BayesianNetwork.generate_consistent_sample",
    "فبجين_بيسيان_نيتورك_بيسيان_نيتورك_عينة_قيمة_فروم_ديستريبوتيون": "fpgen.bayesian_network.BayesianNetwork.sample_value_from_distribution",
    "فبجين_بيسيان_نيتورك_بيسيان_نيتورك_فاليدات_يفيدينك": "fpgen.bayesian_network.BayesianNetwork.validate_evidence",
    "فبجين_بيسيان_نيتورك_كوليكت_بارينتس": "fpgen.bayesian_network.collect_parents",
    "فبجين_جينيراتور_جينيرات": "fpgen.generator.generate",
    "فبجين_جينيراتور_جينيرات_تارجيت": "fpgen.generator.generate_target",
    "فبجين_جينيراتور_جينيراتور": "fpgen.generator.Generator",
    "فبجين_جينيراتور_جينيراتور_تراك": "fpgen.generator.Generator.trace",
    "فبجين_جينيراتور_جينيراتور_جينيرات": "fpgen.generator.Generator.generate",
    "فبجين_جينيراتور_جينيراتور_جينيرات_تارجيت": "fpgen.generator.Generator.generate_target",
    "فبجين_ستروكتس_كاس_ينسينسيتيف_قاموس": "fpgen.structs.CaseInsensitiveDict",
    "فبجين_ستروكتس_كاس_ينسينسيتيف_قاموس_اسحب": "fpgen.structs.CaseInsensitiveDict.pop",
    "فبجين_ستروكتس_كاس_ينسينسيتيف_قاموس_جلب": "fpgen.structs.CaseInsensitiveDict.get",
    "فبجين_ستروكتس_كاس_ينسينسيتيف_قاموس_حدّث": "fpgen.structs.CaseInsensitiveDict.update",
    "فبجين_ستروكتس_كاس_ينسينسيتيف_قاموس_ضبط_افتراضي": "fpgen.structs.CaseInsensitiveDict.setdefault",
    "فبجين_ستروكتس_كاس_ينسينسيتيف_قاموس_يملك_مفتاح": "fpgen.structs.CaseInsensitiveDict.has_key",
    "فبجين_وتيلس_بويلد_يفيدينك": "fpgen.utils.build_evidence",
    "فبجين_وتيلس_كويري": "fpgen.utils.query",
    "فبجين_ونباكير_أساس_85_إلى_صحيح": "fpgen.unpacker.base85_to_int",
    "فبجين_ونباكير_جلب_دات_ملف": "fpgen.unpacker.get_dat_file",
    "فبجين_ونباكير_حمّل_قيم_جسون": "fpgen.unpacker.load_values_json",
    "فبجين_ونباكير_لوكوب_قيمة": "fpgen.unpacker.lookup_value",
    "فبجين_ونباكير_لوكوب_قيمة_قائمة": "fpgen.unpacker.lookup_value_list",
    "فبجين_يكسيبتيونس_ريستريكتيف_كونسترينتس": "fpgen.exceptions.RestrictiveConstraints",
    "فبجين_يكسيبتيونس_كانوت_تراك_لارج_إعداد_سباك": "fpgen.exceptions.CannotTraceLargeConfigSpace",
    "فبجين_يكسيبتيونس_ميسينج_ريليس": "fpgen.exceptions.MissingRelease",
    "فبجين_يكسيبتيونس_نود_مسار_خطأ": "fpgen.exceptions.NodePathError",
    "فبجين_يكسيبتيونس_نيتورك_خطأ": "fpgen.exceptions.NetworkError",
    "فبجين_يكسيبتيونس_ينفاليد_كونسترينتس": "fpgen.exceptions.InvalidConstraints",
    "فبجين_يكسيبتيونس_ينفاليد_نود": "fpgen.exceptions.InvalidNode",
}

FPGEN_CONSTS = {
    "فبجين_بكجمان_جيثوب_REPO": "fpgen.pkgman.GITHUB_REPO",
    "فبجين_بيسيان_نيتورك_BEAM_WIDTH": "fpgen.bayesian_network.BEAM_WIDTH",
}

IMPORT_MODULES = ['fpgen', 'fpgen.bayesian_network', 'fpgen.exceptions', 'fpgen.generator', 'fpgen.pkgman', 'fpgen.structs', 'fpgen.trace', 'fpgen.unpacker', 'fpgen.utils']
IMPORT_CHECK = r"(?<![\w.])(?:fpgen)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FPGEN_HELP = [
    "# fpgen - مكتبة fpgen للغة APL",
]

_FPGEN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fpgen_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FPGEN_CONSTS:
        return FPGEN_CONSTS[word]
    if word in FPGEN_FUNCS:
        return FPGEN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FPGEN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FPGEN_TOKEN.sub(_fpgen_replace, text)
