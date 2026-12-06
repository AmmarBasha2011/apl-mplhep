"""مولّد تلقائياً — مكتبة mplhep لـ APL.

مكتبة mplhep للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mplhep، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MPLHEP_FUNCS = {
    "مبلهيب_بلوت_خطأ_بار_ارتيستس": "mplhep.plot.ErrorBarArtists",
    "مبلهيب_بلوت_ستيرس_ارتيستس": "mplhep.plot.StairsArtists",
    "مبلهيب_بلوت_سوفت_حدّث_كوارجس": "mplhep.plot.soft_update_kwargs",
    "مبلهيب_بلوت_فونكبلوت": "mplhep.plot.funcplot",
    "مبلهيب_بلوت_كولورميش_ارتيستس": "mplhep.plot.ColormeshArtists",
    "مبلهيب_بلوت_موديل": "mplhep.plot.model",
    "مبلهيب_بلوت_هيست": "mplhep.plot.hist",
    "مبلهيب_بلوت_هيست_2_دبلوت": "mplhep.plot.hist2dplot",
    "مبلهيب_بلوت_هيستبلوت": "mplhep.plot.histplot",
    "مبلهيب_بليند_لوك": "mplhep.blind.loc",
    "مبلهيب_خطأ_يستيماتيون_بويسون_ينتيرفال": "mplhep.error_estimation.poisson_interval",
    "مبلهيب_ستيليس_ضبط_ستيل": "mplhep.styles.set_style",
    "مبلهيب_ستيليس_وس": "mplhep.styles.use",
    "مبلهيب_كومباريسون_بلوتيرس_بيانات_موديل": "mplhep.comparison_plotters.data_model",
    "مبلهيب_كومباريسون_بلوتيرس_كومباريسون": "mplhep.comparison_plotters.comparison",
    "مبلهيب_كومباريسون_بلوتيرس_هيستس": "mplhep.comparison_plotters.hists",
    "مبلهيب_كومباريسون_فونكتيونس_جلب_اسيميتري": "mplhep.comparison_functions.get_asymmetry",
    "مبلهيب_كومباريسون_فونكتيونس_جلب_بول": "mplhep.comparison_functions.get_pull",
    "مبلهيب_كومباريسون_فونكتيونس_جلب_راتيو": "mplhep.comparison_functions.get_ratio",
    "مبلهيب_كومباريسون_فونكتيونس_جلب_راتيو_فاريانسيس": "mplhep.comparison_functions.get_ratio_variances",
    "مبلهيب_كومباريسون_فونكتيونس_جلب_فرق": "mplhep.comparison_functions.get_difference",
    "مبلهيب_كومباريسون_فونكتيونس_جلب_كومباريسون": "mplhep.comparison_functions.get_comparison",
    "مبلهيب_كومباريسون_فونكتيونس_جلب_يفيسينسي": "mplhep.comparison_functions.get_efficiency",
    "مبلهيب_لابيل_أضف_نص": "mplhep.label.add_text",
    "مبلهيب_لابيل_ألحق_نص": "mplhep.label.append_text",
    "مبلهيب_لابيل_ساف_فارياتيونس": "mplhep.label.save_variations",
    "مبلهيب_لابيل_سافيلابيلس": "mplhep.label.savelabels",
    "مبلهيب_لابيل_سوب_نص": "mplhep.label.SuppText",
    "مبلهيب_لابيل_سوب_نص_ضبط": "mplhep.label.SuppText.set",
    "مبلهيب_لابيل_لومي_نص": "mplhep.label.LumiText",
    "مبلهيب_لابيل_لومي_نص_ضبط": "mplhep.label.LumiText.set",
    "مبلهيب_لابيل_يكسب_لابيل": "mplhep.label.ExpLabel",
    "مبلهيب_لابيل_يكسب_لابيل_2": "mplhep.label.exp_label",
    "مبلهيب_لابيل_يكسب_لابيل_ضبط": "mplhep.label.ExpLabel.set",
    "مبلهيب_لابيل_يكسب_نص": "mplhep.label.ExpText",
    "مبلهيب_لابيل_يكسب_نص_2": "mplhep.label.exp_text",
    "مبلهيب_لابيل_يكسب_نص_ضبط": "mplhep.label.ExpText.set",
    "مبلهيب_وتيلس_ألحق_اكسيس": "mplhep.utils.append_axes",
    "مبلهيب_وتيلس_بوكس_اسبيكت": "mplhep.utils.box_aspect",
    "مبلهيب_وتيلس_رتّب_ليجيند": "mplhep.utils.sort_legend",
    "مبلهيب_وتيلس_ريسكال_إلى_اكسيسيز": "mplhep.utils.rescale_to_axessize",
    "مبلهيب_وتيلس_ريميندير_ثابت": "mplhep.utils.RemainderFixed",
    "مبلهيب_وتيلس_ريميندير_ثابت_جلب_حجم": "mplhep.utils.RemainderFixed.get_size",
    "مبلهيب_وتيلس_سوبلوتس": "mplhep.utils.subplots",
    "مبلهيب_وتيلس_ضبط_فيتينج_يلابيل_فونتسيز": "mplhep.utils.set_fitting_ylabel_fontsize",
    "مبلهيب_وتيلس_ضبط_يلو": "mplhep.utils.set_ylow",
    "مبلهيب_وتيلس_كسلابيل_سي_ادجوست": "mplhep.utils.xlabel_sci_adjust",
    "مبلهيب_وتيلس_ماك_سكوار_أضف_كبار": "mplhep.utils.make_square_add_cbar",
    "مبلهيب_وتيلس_مبل_ماجيك": "mplhep.utils.mpl_magic",
    "مبلهيب_وتيلس_ميرج_ليجيند_هاندليس_لابيلس": "mplhep.utils.merge_legend_handles_labels",
    "مبلهيب_وتيلس_يسكال_انتشوريد_نص": "mplhep.utils.yscale_anchored_text",
    "مبلهيب_وتيلس_يسكال_ليجيند": "mplhep.utils.yscale_legend",
    "مبلهيب_يكسب_اتلاس_ضبط_كسلابيل": "mplhep.exp_atlas.set_xlabel",
    "مبلهيب_يكسب_اتلاس_ضبط_يلابيل": "mplhep.exp_atlas.set_ylabel",
    "مبلهيب_يكسب_اتلاس_لابيل": "mplhep.exp_atlas.label",
    "مبلهيب_يكسب_اتلاس_نص": "mplhep.exp_atlas.text",
    "مبلهيب_يكسب_اليك_لابيل": "mplhep.exp_alice.label",
    "مبلهيب_يكسب_اليك_نص": "mplhep.exp_alice.text",
    "مبلهيب_يكسب_دون_لابيل": "mplhep.exp_dune.label",
    "مبلهيب_يكسب_دون_نص": "mplhep.exp_dune.text",
    "مبلهيب_يكسب_كمس_لابيل": "mplhep.exp_cms.label",
    "مبلهيب_يكسب_كمس_نص": "mplhep.exp_cms.text",
    "مبلهيب_يكسب_لهكب_لابيل": "mplhep.exp_lhcb.label",
    "مبلهيب_يكسب_لهكب_نص": "mplhep.exp_lhcb.text",
}

MPLHEP_CONSTS = {
    "مبلهيب_بلوت_TYPE_تشيكينج": "mplhep.plot.TYPE_CHECKING",
    "مبلهيب_لابيل_FONT_SIZE_SCALE_EXP": "mplhep.label.FONT_SIZE_SCALE_EXP",
    "مبلهيب_لابيل_FONT_SIZE_SCALE_LUMI": "mplhep.label.FONT_SIZE_SCALE_LUMI",
    "مبلهيب_لابيل_FONT_SIZE_SCALE_SUPP": "mplhep.label.FONT_SIZE_SCALE_SUPP",
    "مبلهيب_لابيل_FONT_WIDTH_كوريكتيون_عامل": "mplhep.label.FONT_WIDTH_CORRECTION_FACTOR",
    "مبلهيب_لابيل_FONT_هيغت_كوريكتيون_عامل": "mplhep.label.FONT_HEIGHT_CORRECTION_FACTOR",
    "مبلهيب_لابيل_TYPE_تشيكينج": "mplhep.label.TYPE_CHECKING",
    "مبلهيب_لابيل_افتراضي_PAD_بيرسينتاج": "mplhep.label.DEFAULT_PAD_PERCENTAGE",
    "مبلهيب_لابيل_بوتوم_مارجين_وفسيت": "mplhep.label.BOTTOM_MARGIN_OFFSET",
    "مبلهيب_وتيلس_TYPE_تشيكينج": "mplhep.utils.TYPE_CHECKING",
}

IMPORT_MODULES = ['mplhep', 'mplhep.blind', 'mplhep.comparison_functions', 'mplhep.comparison_plotters', 'mplhep.error_estimation', 'mplhep.exp_alice', 'mplhep.exp_atlas', 'mplhep.exp_cms', 'mplhep.exp_dune', 'mplhep.exp_lhcb', 'mplhep.label', 'mplhep.plot', 'mplhep.styles', 'mplhep.utils']
IMPORT_CHECK = r"(?<![\w.])(?:mplhep)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MPLHEP_HELP = [
    "# mplhep - مكتبة mplhep للغة APL",
]

_MPLHEP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mplhep_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MPLHEP_CONSTS:
        return MPLHEP_CONSTS[word]
    if word in MPLHEP_FUNCS:
        return MPLHEP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MPLHEP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MPLHEP_TOKEN.sub(_mplhep_replace, text)
