"""مولّد تلقائياً — مكتبة ideasim لـ APL.

مكتبة ideasim للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ideasim، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

IDEASIM_FUNCS = {
    "يديسيم_أنواع_حالة_سنابشوت": "ideasim.types.StateSnapshot",
    "يديسيم_أنواع_ستوتشاستيك_بارامس": "ideasim.types.StochasticParams",
    "يديسيم_أنواع_سيمولاتيون_إعداد": "ideasim.types.SimulationConfig",
    "يديسيم_أنواع_سيمولاتيون_إعداد_يديولوجي_ناميس": "ideasim.types.SimulationConfig.ideology_names",
    "يديسيم_أنواع_سيمولاتيون_نتيجة": "ideasim.types.SimulationResult",
    "يديسيم_أنواع_سيمولاتيون_نتيجة_تيميس": "ideasim.types.SimulationResult.times",
    "يديسيم_أنواع_سيمولاتيون_نتيجة_شار_تيميسيريس": "ideasim.types.SimulationResult.share_timeseries",
    "يديسيم_أنواع_سيمولاتيون_نتيجة_لاتينت_تيميسيريس": "ideasim.types.SimulationResult.latent_timeseries",
    "يديسيم_أنواع_سيمولاتيون_نتيجة_ينتروبي_تيميسيريس": "ideasim.types.SimulationResult.entropy_timeseries",
    "يديسيم_أنواع_سيمولاتيون_نتيجة_ينف_تيميسيريس": "ideasim.types.SimulationResult.env_timeseries",
    "يديسيم_أنواع_سيمولاتيون_يفينت": "ideasim.types.SimulationEvent",
    "يديسيم_أنواع_يديولوجي": "ideasim.types.Ideology",
    "يديسيم_أنواع_ينفيرونمينت_ستشيدول": "ideasim.types.EnvironmentSchedule",
    "يديسيم_ديفاولتس_ماك_افتراضي_إعداد": "ideasim.defaults.make_default_config",
    "يديسيم_ديفاولتس_ماك_افتراضي_يديولوجيس": "ideasim.defaults.make_default_ideologies",
    "يديسيم_سينسيتيفيتي_LHS_سوماري_إحصاءات": "ideasim.sensitivity.LHSSummaryStats",
    "يديسيم_سينسيتيفيتي_LHS_سوماري_إحصاءات_إلى_قاموس": "ideasim.sensitivity.LHSSummaryStats.to_dict",
    "يديسيم_سينسيتيفيتي_OAT_باراميتير_نتيجة": "ideasim.sensitivity.OATParameterResult",
    "يديسيم_سينسيتيفيتي_OAT_باراميتير_نتيجة_إلى_قاموس": "ideasim.sensitivity.OATParameterResult.to_dict",
    "يديسيم_سينسيتيفيتي_سينسيتيفيتي_نتيجة": "ideasim.sensitivity.SensitivityResult",
    "يديسيم_سينسيتيفيتي_سينسيتيفيتي_نتيجة_إلى_قاموس": "ideasim.sensitivity.SensitivityResult.to_dict",
    "يديسيم_سينسيتيفيتي_شغّل_سوماري": "ideasim.sensitivity.RunSummary",
    "يديسيم_سينسيتيفيتي_شغّل_سوماري_إلى_قاموس": "ideasim.sensitivity.RunSummary.to_dict",
    "يديسيم_سينسيتيفيتي_شغّل_سينسيتيفيتي": "ideasim.sensitivity.run_sensitivity",
    "يديسيم_سينسيتيفيتي_شغّل_لهس": "ideasim.sensitivity.run_lhs",
    "يديسيم_سينسيتيفيتي_شغّل_وت": "ideasim.sensitivity.run_oat",
    "يديسيم_فاليداتيون_فاليدات_إعداد": "ideasim.validation.validate_config",
    "يديسيم_فاليداتيون_فاليداتيون_خطأ": "ideasim.validation.ValidationError",
    "يديسيم_فاليداتيون_فاليداتيون_نتيجة": "ideasim.validation.ValidationResult",
    "يديسيم_فاليداتيون_فاليداتيون_نتيجة_أضف_خطأ": "ideasim.validation.ValidationResult.add_error",
    "يديسيم_فاليداتيون_فاليداتيون_نتيجة_أضف_وارنينج": "ideasim.validation.ValidationResult.add_warning",
    "يديسيم_فاليداتيون_فاليداتيون_نتيجة_سوماري": "ideasim.validation.ValidationResult.summary",
    "يديسيم_كلي_مين": "ideasim.cli.main",
    "يديسيم_هيلث_تشيك_هيلث": "ideasim.health.check_health",
    "يديسيم_هيلث_هيلث_تشيك": "ideasim.health.HealthCheck",
    "يديسيم_هيلث_هيلث_ريبورت": "ideasim.health.HealthReport",
    "يديسيم_هيلث_هيلث_ريبورت_إلى_قاموس": "ideasim.health.HealthReport.to_dict",
    "يديسيم_هيلث_هيلث_ريبورت_سوماري": "ideasim.health.HealthReport.summary",
    "يديسيم_يفالواتيون_بارلجوف_بويلد_بارلجوف_داتاسيت": "ideasim.evaluation.parlgov.build_parlgov_dataset",
    "يديسيم_يفالواتيون_بارلجوف_دونلود_اند_بويلد": "ideasim.evaluation.parlgov.download_and_build",
    "يديسيم_يفالواتيون_بارلجوف_دونلود_كسف": "ideasim.evaluation.parlgov.download_csv",
    "يديسيم_يفالواتيون_داتاسيت_حمّل_داتاسيت": "ideasim.evaluation.dataset.load_dataset",
    "يديسيم_يفالواتيون_داتاسيت_ساف_داتاسيت": "ideasim.evaluation.dataset.save_dataset",
    "يديسيم_يفالواتيون_داتاسيت_وبسيرفيد_بيانات_بوينت": "ideasim.evaluation.dataset.ObservedDataPoint",
    "يديسيم_يفالواتيون_داتاسيت_وبسيرفيد_داتاسيت": "ideasim.evaluation.dataset.ObservedDataset",
    "يديسيم_يفالواتيون_داتاسيت_وبسيرفيد_داتاسيت_اس_ماتريكس": "ideasim.evaluation.dataset.ObservedDataset.as_matrix",
    "يديسيم_يفالواتيون_داتاسيت_وبسيرفيد_داتاسيت_شاريس_عند_سنة": "ideasim.evaluation.dataset.ObservedDataset.shares_at_year",
    "يديسيم_يفالواتيون_داتاسيت_وبسيرفيد_داتاسيت_صفّي_يرس": "ideasim.evaluation.dataset.ObservedDataset.filter_years",
    "يديسيم_يفالواتيون_داتاسيت_وبسيرفيد_داتاسيت_صفّي_يرس_يكسكلوسيف_بدء": "ideasim.evaluation.dataset.ObservedDataset.filter_years_exclusive_start",
    "يديسيم_يفالواتيون_رونير_شغّل_يفالواتيون": "ideasim.evaluation.runner.run_evaluation",
    "يديسيم_يفالواتيون_رونير_فولد_نتيجة": "ideasim.evaluation.runner.FoldResult",
    "يديسيم_يفالواتيون_رونير_فولد_نتيجة_إلى_قاموس": "ideasim.evaluation.runner.FoldResult.to_dict",
    "يديسيم_يفالواتيون_رونير_يفالواتيون_نتيجة": "ideasim.evaluation.runner.EvaluationResult",
    "يديسيم_يفالواتيون_رونير_يفالواتيون_نتيجة_إلى_قاموس": "ideasim.evaluation.runner.EvaluationResult.to_dict",
    "يديسيم_يفالواتيون_رونير_يفالواتيون_نتيجة_ساف": "ideasim.evaluation.runner.EvaluationResult.save",
    "يديسيم_يفالواتيون_سبليتس_تيمبورال_ترين_تيست_قسّم": "ideasim.evaluation.splits.temporal_train_test_split",
    "يديسيم_يفالواتيون_سبليتس_تيمبورال_قسّم": "ideasim.evaluation.splits.TemporalSplit",
    "يديسيم_يفالواتيون_سبليتس_تيمبورال_قسّم_قسّم_داتاسيت": "ideasim.evaluation.splits.TemporalSplit.split_dataset",
    "يديسيم_يفالواتيون_سبليتس_تيمبورال_كفولد": "ideasim.evaluation.splits.temporal_kfold",
    "يديسيم_يفالواتيون_فيتينج_بويلد_باراميتير_سبيك": "ideasim.evaluation.fitting.build_parameter_spec",
    "يديسيم_يفالواتيون_فيتينج_فيت_باراميتيرس": "ideasim.evaluation.fitting.fit_parameters",
    "يديسيم_يفالواتيون_فيتينج_فيت_نتيجة": "ideasim.evaluation.fitting.FitResult",
    "يديسيم_يفالواتيون_فيتينج_فيت_نتيجة_إلى_قاموس": "ideasim.evaluation.fitting.FitResult.to_dict",
    "يديسيم_يفالواتيون_فيتينج_فيتابل_باراميتير": "ideasim.evaluation.fitting.FittableParameter",
    "يديسيم_يفالواتيون_ميتريكس_كومبوت_ميتريكس": "ideasim.evaluation.metrics.compute_metrics",
    "يديسيم_يفالواتيون_ميتريكس_يفالواتيون_ميتريكس": "ideasim.evaluation.metrics.EvaluationMetrics",
    "يديسيم_يفالواتيون_ميتريكس_يفالواتيون_ميتريكس_إلى_قاموس": "ideasim.evaluation.metrics.EvaluationMetrics.to_dict",
    "يديسيم_ينجين_سيمولات": "ideasim.engine.simulate",
    "يديسيم_يو_حمّل_إعداد": "ideasim.io.load_config",
    "يديسيم_يو_ساف_إعداد": "ideasim.io.save_config",
    "يديسيم_يو_ساف_نتيجة": "ideasim.io.save_result",
    "يديسيم_يو_نتيجة_إلى_قاموس": "ideasim.io.result_to_dict",
}

IDEASIM_CONSTS = {
    "يديسيم_يفالواتيون_بارلجوف_بارلجوف_PARTY_URL": "ideasim.evaluation.parlgov.PARLGOV_PARTY_URL",
    "يديسيم_يفالواتيون_بارلجوف_بارلجوف_يليكتيون_URL": "ideasim.evaluation.parlgov.PARLGOV_ELECTION_URL",
}

IMPORT_MODULES = ['ideasim', 'ideasim.cli', 'ideasim.defaults', 'ideasim.engine', 'ideasim.evaluation.dataset', 'ideasim.evaluation.fitting', 'ideasim.evaluation.metrics', 'ideasim.evaluation.parlgov', 'ideasim.evaluation.runner', 'ideasim.evaluation.splits', 'ideasim.health', 'ideasim.io', 'ideasim.sensitivity', 'ideasim.types', 'ideasim.validation']
IMPORT_CHECK = r"(?<![\w.])(?:ideasim)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

IDEASIM_HELP = [
    "# ideasim - مكتبة ideasim للغة APL",
]

_IDEASIM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ideasim_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in IDEASIM_CONSTS:
        return IDEASIM_CONSTS[word]
    if word in IDEASIM_FUNCS:
        return IDEASIM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def IDEASIM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _IDEASIM_TOKEN.sub(_ideasim_replace, text)
