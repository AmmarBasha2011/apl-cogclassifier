"""مولّد تلقائياً — مكتبة cogclassifier لـ APL.

مكتبة cogclassifier للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cogclassifier، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

COGCLASSIFIER_FUNCS = {
    "كوجكلاسيفير_بلاست_بلاست_اليجنمينت": "cogclassifier.blast.BlastAlignment",
    "كوجكلاسيفير_بلاست_بلاست_اليجنمينت_ريكورد": "cogclassifier.blast.BlastAlignmentRecord",
    "كوجكلاسيفير_بلاست_بلاست_اليجنمينت_ريكورد_توب_هيت_اليجنمينتس": "cogclassifier.blast.BlastAlignmentRecord.top_hit_alignments",
    "كوجكلاسيفير_بلاست_ربس_بلاست": "cogclassifier.blast.RpsBlast",
    "كوجكلاسيفير_بلاست_ربس_بلاست_تشيك_ينستالاتيون": "cogclassifier.blast.RpsBlast.check_installation",
    "كوجكلاسيفير_بلاست_ربس_بلاست_جلب_بيناري_اسم": "cogclassifier.blast.RpsBlast.get_binary_name",
    "كوجكلاسيفير_بلاست_ربس_بلاست_جلب_فيرسيون": "cogclassifier.blast.RpsBlast.get_version",
    "كوجكلاسيفير_بلاست_ربس_بلاست_شغّل": "cogclassifier.blast.RpsBlast.run",
    "كوجكلاسيفير_بلوت_بلوت_كوج_عدد_بارتشارت": "cogclassifier.plot.plot_cog_count_barchart",
    "كوجكلاسيفير_بلوت_بلوت_كوج_عدد_بيتشارت": "cogclassifier.plot.plot_cog_count_piechart",
    "كوجكلاسيفير_سكريبتس_بلوت_كوج_عدد_بارتشارت_كلي": "cogclassifier.scripts.plot_cog_count_barchart.cli",
    "كوجكلاسيفير_سكريبتس_بلوت_كوج_عدد_بيتشارت_كلي": "cogclassifier.scripts.plot_cog_count_piechart.cli",
    "كوجكلاسيفير_سكريبتس_كوجكلاسيفير_فيرسيون_رد_نداء": "cogclassifier.scripts.cogclassifier.version_callback",
    "كوجكلاسيفير_سكريبتس_كوجكلاسيفير_كلي": "cogclassifier.scripts.cogclassifier.cli",
    "كوجكلاسيفير_كوج_كوج_ديفينيتيون": "cogclassifier.cog.CogDefinition",
    "كوجكلاسيفير_كوج_كوج_ديفينيتيون_ريكورد": "cogclassifier.cog.CogDefinitionRecord",
    "كوجكلاسيفير_كوج_كوج_ديفينيتيون_ريكورد_جلب": "cogclassifier.cog.CogDefinitionRecord.get",
    "كوجكلاسيفير_كوج_كوج_ديفينيتيون_ريكورد_جلب_كل": "cogclassifier.cog.CogDefinitionRecord.get_all",
    "كوجكلاسيفير_كوج_كوج_ديفينيتيون_ريكورد_جلب_يد_قائمة": "cogclassifier.cog.CogDefinitionRecord.get_id_list",
    "كوجكلاسيفير_كوج_كوج_فونك_كاتيجوري": "cogclassifier.cog.CogFuncCategory",
    "كوجكلاسيفير_كوج_كوج_فونك_كاتيجوري_ريكورد": "cogclassifier.cog.CogFuncCategoryRecord",
    "كوجكلاسيفير_كوج_كوج_فونك_كاتيجوري_ريكورد_جلب": "cogclassifier.cog.CogFuncCategoryRecord.get",
    "كوجكلاسيفير_كوج_كوج_فونك_كاتيجوري_ريكورد_جلب_كل": "cogclassifier.cog.CogFuncCategoryRecord.get_all",
    "كوجكلاسيفير_كوج_كوج_فونك_كاتيجوري_ريكورد_جلب_ليتيرس": "cogclassifier.cog.CogFuncCategoryRecord.get_letters",
    "كوجكلاسيفير_كوج_كوج_كد_يد_تابل": "cogclassifier.cog.CogCddIdTable",
    "كوجكلاسيفير_كوج_كوج_كد_يد_تابل_إلى_كد_يد": "cogclassifier.cog.CogCddIdTable.to_cdd_id",
    "كوجكلاسيفير_كوج_كوج_كد_يد_تابل_إلى_كوج_يد": "cogclassifier.cog.CogCddIdTable.to_cog_id",
    "كوجكلاسيفير_كوج_كوج_كلاسيفي_إحصاءات": "cogclassifier.cog.CogClassifyStats",
    "كوجكلاسيفير_كوج_كوج_كلاسيفي_إحصاءات_عدد_سوماري_دف": "cogclassifier.cog.CogClassifyStats.count_summary_df",
    "كوجكلاسيفير_كوج_كوج_كلاسيفي_إحصاءات_كلاسيفي_راتيو": "cogclassifier.cog.CogClassifyStats.classify_ratio",
    "كوجكلاسيفير_كوج_كوج_كلاسيفي_إحصاءات_كلاسيفي_عدد": "cogclassifier.cog.CogClassifyStats.classify_count",
    "كوجكلاسيفير_كوج_كوج_كلاسيفي_إحصاءات_كويري_عدد": "cogclassifier.cog.CogClassifyStats.query_count",
    "كوجكلاسيفير_كوج_كوج_كلاسيفي_إحصاءات_كويري_كلاسيفي_دف": "cogclassifier.cog.CogClassifyStats.query_classify_df",
    "كوجكلاسيفير_لوجير_ينيت_لوجير": "cogclassifier.logger.init_logger",
    "كوجكلاسيفير_لوجير_ينيت_نول_لوجير": "cogclassifier.logger.init_null_logger",
    "كوجكلاسيفير_مين_كوج_كلاسيفير": "cogclassifier.main.CogClassifier",
    "كوجكلاسيفير_مين_كوج_كلاسيفير_شغّل": "cogclassifier.main.CogClassifier.run",
    "كوجكلاسيفير_وتيلس_تسجيل_تيميت": "cogclassifier.utils.logging_timeit",
    "كوجكلاسيفير_وتيلس_فتب_دونلود": "cogclassifier.utils.ftp_download",
    "كوجكلاسيفير_وتيلس_يكسيت_هاندلير": "cogclassifier.utils.exit_handler",
}

COGCLASSIFIER_CONSTS = {
    "كوجكلاسيفير_كونست_CDDID_TBL_FTP": "cogclassifier.const.CDDID_TBL_FTP",
    "كوجكلاسيفير_كونست_COG_DEF_FTP": "cogclassifier.const.COG_DEF_FTP",
    "كوجكلاسيفير_كونست_COG_FUN_FTP": "cogclassifier.const.COG_FUN_FTP",
    "كوجكلاسيفير_كونست_COG_LE_FTP": "cogclassifier.const.COG_LE_FTP",
    "كوجكلاسيفير_كونست_MAX_CPU": "cogclassifier.const.MAX_CPU",
    "كوجكلاسيفير_كونست_MIN_CPU": "cogclassifier.const.MIN_CPU",
    "كوجكلاسيفير_كونست_افتراضي_CPU": "cogclassifier.const.DEFAULT_CPU",
    "كوجكلاسيفير_كونست_ونكنون_فيرسيون": "cogclassifier.const.UNKNOWN_VERSION",
}

IMPORT_MODULES = ['cogclassifier', 'cogclassifier.blast', 'cogclassifier.cog', 'cogclassifier.const', 'cogclassifier.logger', 'cogclassifier.main', 'cogclassifier.plot', 'cogclassifier.scripts.cogclassifier', 'cogclassifier.scripts.plot_cog_count_barchart', 'cogclassifier.scripts.plot_cog_count_piechart', 'cogclassifier.utils']
IMPORT_CHECK = r"(?<![\w.])(?:cogclassifier)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

COGCLASSIFIER_HELP = [
    "# cogclassifier - مكتبة cogclassifier للغة APL",
]

_COGCLASSIFIER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cogclassifier_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in COGCLASSIFIER_CONSTS:
        return COGCLASSIFIER_CONSTS[word]
    if word in COGCLASSIFIER_FUNCS:
        return COGCLASSIFIER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def COGCLASSIFIER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _COGCLASSIFIER_TOKEN.sub(_cogclassifier_replace, text)
