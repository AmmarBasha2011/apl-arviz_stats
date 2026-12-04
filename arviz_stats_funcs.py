"""مولّد تلقائياً — مكتبة arviz_stats لـ APL.

مكتبة arviz_stats للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية arviz_stats، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ARVIZ_STATS_FUNCS = {
    "ارفيز_إحصاءات_أساس_إحصاءات_وتيلس_حدّث_دوكسترينج": "arviz_stats.base.stats_utils.update_docstring",
    "ارفيز_إحصاءات_أساس_إحصاءات_وتيلس_راوند_نوم": "arviz_stats.base.stats_utils.round_num",
    "ارفيز_إحصاءات_أساس_إحصاءات_وتيلس_كالكولات_خات_بين_يدجيس": "arviz_stats.base.stats_utils.calculate_khat_bin_edges",
    "ارفيز_إحصاءات_أساس_إحصاءات_وتيلس_لوجسوميكسب": "arviz_stats.base.stats_utils.logsumexp",
    "ارفيز_إحصاءات_أساس_إحصاءات_وتيلس_ماك_وفونك": "arviz_stats.base.stats_utils.make_ufunc",
    "ارفيز_إحصاءات_أساس_إحصاءات_وتيلس_نوت_فاليد": "arviz_stats.base.stats_utils.not_valid",
    "ارفيز_إحصاءات_أساس_اري_أساس_اري": "arviz_stats.base.array.BaseArray",
    "ارفيز_إحصاءات_أساس_اري_أساس_اري_باريتو_أدنى_س": "arviz_stats.base.array.BaseArray.pareto_min_ss",
    "ارفيز_إحصاءات_أساس_اري_أساس_اري_باريتو_خات": "arviz_stats.base.array.BaseArray.pareto_khat",
    "ارفيز_إحصاءات_أساس_اري_أساس_اري_بسيسلو": "arviz_stats.base.array.BaseArray.psislw",
    "ارفيز_إحصاءات_أساس_اري_أساس_اري_بفمي": "arviz_stats.base.array.BaseArray.bfmi",
    "ارفيز_إحصاءات_أساس_اري_أساس_اري_بوير_سكال_سينس": "arviz_stats.base.array.BaseArray.power_scale_sense",
    "ارفيز_إحصاءات_أساس_اري_أساس_اري_بوير_سكال_لو": "arviz_stats.base.array.BaseArray.power_scale_lw",
    "ارفيز_إحصاءات_أساس_اري_أساس_اري_بيسيان_ر_2": "arviz_stats.base.array.BaseArray.bayesian_r2",
    "ارفيز_إحصاءات_أساس_اري_أساس_اري_ثين": "arviz_stats.base.array.BaseArray.thin",
    "ارفيز_إحصاءات_أساس_اري_أساس_اري_ثين_عامل": "arviz_stats.base.array.BaseArray.thin_factor",
    "ارفيز_إحصاءات_أساس_اري_أساس_اري_جلب_بينس": "arviz_stats.base.array.BaseArray.get_bins",
    "ارفيز_إحصاءات_أساس_اري_أساس_اري_رهات": "arviz_stats.base.array.BaseArray.rhat",
    "ارفيز_إحصاءات_أساس_اري_أساس_اري_رهات_نيستيد": "arviz_stats.base.array.BaseArray.rhat_nested",
    "ارفيز_إحصاءات_أساس_اري_أساس_اري_ريسيدوال_ر_2": "arviz_stats.base.array.BaseArray.residual_r2",
    "ارفيز_إحصاءات_أساس_اري_أساس_اري_قدس": "arviz_stats.base.array.BaseArray.qds",
    "ارفيز_إحصاءات_أساس_اري_أساس_اري_كد": "arviz_stats.base.array.BaseArray.kde",
    "ارفيز_إحصاءات_أساس_اري_أساس_اري_كومبوت_رانكس": "arviz_stats.base.array.BaseArray.compute_ranks",
    "ارفيز_إحصاءات_أساس_اري_أساس_اري_لو": "arviz_stats.base.array.BaseArray.loo",
    "ارفيز_إحصاءات_أساس_اري_أساس_اري_لو_ابروكسيمات_بوستيريور": "arviz_stats.base.array.BaseArray.loo_approximate_posterior",
    "ارفيز_إحصاءات_أساس_اري_أساس_اري_لو_بيت": "arviz_stats.base.array.BaseArray.loo_pit",
    "ارفيز_إحصاءات_أساس_اري_أساس_اري_لو_ر_2": "arviz_stats.base.array.BaseArray.loo_r2",
    "ارفيز_إحصاءات_أساس_اري_أساس_اري_لو_سكور": "arviz_stats.base.array.BaseArray.loo_score",
    "ارفيز_إحصاءات_أساس_اري_أساس_اري_لو_سوماري": "arviz_stats.base.array.BaseArray.loo_summary",
    "ارفيز_إحصاءات_أساس_اري_أساس_اري_لو_كوانتيل": "arviz_stats.base.array.BaseArray.loo_quantile",
    "ارفيز_إحصاءات_أساس_اري_أساس_اري_لو_ميكستور": "arviz_stats.base.array.BaseArray.loo_mixture",
    "ارفيز_إحصاءات_أساس_اري_أساس_اري_لو_يكسبيكتاتيون": "arviz_stats.base.array.BaseArray.loo_expectation",
    "ارفيز_إحصاءات_أساس_اري_أساس_اري_متوسط": "arviz_stats.base.array.BaseArray.mean",
    "ارفيز_إحصاءات_أساس_اري_أساس_اري_مكس": "arviz_stats.base.array.BaseArray.mcse",
    "ارفيز_إحصاءات_أساس_اري_أساس_اري_ميتريكس": "arviz_stats.base.array.BaseArray.metrics",
    "ارفيز_إحصاءات_أساس_اري_أساس_اري_نمط": "arviz_stats.base.array.BaseArray.mode",
    "ارفيز_إحصاءات_أساس_اري_أساس_اري_هدي": "arviz_stats.base.array.BaseArray.hdi",
    "ارفيز_إحصاءات_أساس_اري_أساس_اري_هيستوجرام": "arviz_stats.base.array.BaseArray.histogram",
    "ارفيز_إحصاءات_أساس_اري_أساس_اري_وسيط": "arviz_stats.base.array.BaseArray.median",
    "ارفيز_إحصاءات_أساس_اري_أساس_اري_يس": "arviz_stats.base.array.BaseArray.ess",
    "ارفيز_إحصاءات_أساس_اري_أساس_اري_يكدف": "arviz_stats.base.array.BaseArray.ecdf",
    "ارفيز_إحصاءات_أساس_اري_بروسيس_اري_اكسيس": "arviz_stats.base.array.process_ary_axes",
    "ارفيز_إحصاءات_أساس_اري_بروسيس_سلسلة_لاشيء": "arviz_stats.base.array.process_chain_none",
    "ارفيز_إحصاءات_أساس_اري_بروسيس_سلسلة_لاشيء_مولتي": "arviz_stats.base.array.process_chain_none_multi",
    "ارفيز_إحصاءات_أساس_سيركولار_وتيلس_سيركولار_ديف": "arviz_stats.base.circular_utils.circular_diff",
    "ارفيز_إحصاءات_أساس_سيركولار_وتيلس_سيركولار_سد": "arviz_stats.base.circular_utils.circular_sd",
    "ارفيز_إحصاءات_أساس_سيركولار_وتيلس_سيركولار_فار": "arviz_stats.base.circular_utils.circular_var",
    "ارفيز_إحصاءات_أساس_سيركولار_وتيلس_سيركولار_متوسط": "arviz_stats.base.circular_utils.circular_mean",
    "ارفيز_إحصاءات_أساس_سيركولار_وتيلس_متوسط_ريسولتانت_طول": "arviz_stats.base.circular_utils.mean_resultant_length",
    "ارفيز_إحصاءات_نومبا_اري_بروسيس_اري_اكسيس": "arviz_stats.numba.array.process_ary_axes",
    "ارفيز_إحصاءات_نومبا_اري_نومبا_اري": "arviz_stats.numba.array.NumbaArray",
    "ارفيز_إحصاءات_نومبا_اري_نومبا_اري_كد": "arviz_stats.numba.array.NumbaArray.kde",
    "ارفيز_إحصاءات_نومبا_اري_نومبا_اري_كوانتيل": "arviz_stats.numba.array.NumbaArray.quantile",
}

ARVIZ_STATS_CONSTS = {
}

IMPORT_MODULES = ['arviz_stats', 'arviz_stats.base.array', 'arviz_stats.base.circular_utils', 'arviz_stats.base.stats_utils', 'arviz_stats.numba.array']
IMPORT_CHECK = r"(?<![\w.])(?:arviz_stats)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ARVIZ_STATS_HELP = [
    "# arviz_stats - مكتبة arviz_stats للغة APL",
]

_ARVIZ_STATS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _arviz_stats_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ARVIZ_STATS_CONSTS:
        return ARVIZ_STATS_CONSTS[word]
    if word in ARVIZ_STATS_FUNCS:
        return ARVIZ_STATS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ARVIZ_STATS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ARVIZ_STATS_TOKEN.sub(_arviz_stats_replace, text)
