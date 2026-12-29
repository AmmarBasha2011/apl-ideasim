Last updated: 2026-12-08

# مكتبة ideasim للغة APL

مكتبة ideasim للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ideasim`.

## التثبيت

```
عمار مكتبة تحميل ideasim
```

أو من داخل مشروعك:

```apl
استورد ideasim
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ideasim`، فلازم تكون متسطبة:

```
pip install ideasim
```

## الكلمات اللي بتضيفها

**74 عنصراً عربياً** (الدوال: 72، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يديسيم_أنواع_حالة_سنابشوت` | `ideasim.types.StateSnapshot` | دالة |
| `يديسيم_أنواع_ستوتشاستيك_بارامس` | `ideasim.types.StochasticParams` | دالة |
| `يديسيم_أنواع_سيمولاتيون_إعداد` | `ideasim.types.SimulationConfig` | دالة |
| `يديسيم_أنواع_سيمولاتيون_إعداد_يديولوجي_ناميس` | `ideasim.types.SimulationConfig.ideology_names` | دالة |
| `يديسيم_أنواع_سيمولاتيون_نتيجة` | `ideasim.types.SimulationResult` | دالة |
| `يديسيم_أنواع_سيمولاتيون_نتيجة_تيميس` | `ideasim.types.SimulationResult.times` | دالة |
| `يديسيم_أنواع_سيمولاتيون_نتيجة_شار_تيميسيريس` | `ideasim.types.SimulationResult.share_timeseries` | دالة |
| `يديسيم_أنواع_سيمولاتيون_نتيجة_لاتينت_تيميسيريس` | `ideasim.types.SimulationResult.latent_timeseries` | دالة |
| `يديسيم_أنواع_سيمولاتيون_نتيجة_ينتروبي_تيميسيريس` | `ideasim.types.SimulationResult.entropy_timeseries` | دالة |
| `يديسيم_أنواع_سيمولاتيون_نتيجة_ينف_تيميسيريس` | `ideasim.types.SimulationResult.env_timeseries` | دالة |
| `يديسيم_أنواع_سيمولاتيون_يفينت` | `ideasim.types.SimulationEvent` | دالة |
| `يديسيم_أنواع_يديولوجي` | `ideasim.types.Ideology` | دالة |
| `يديسيم_أنواع_ينفيرونمينت_ستشيدول` | `ideasim.types.EnvironmentSchedule` | دالة |
| `يديسيم_ديفاولتس_ماك_افتراضي_إعداد` | `ideasim.defaults.make_default_config` | دالة |
| `يديسيم_ديفاولتس_ماك_افتراضي_يديولوجيس` | `ideasim.defaults.make_default_ideologies` | دالة |
| `يديسيم_سينسيتيفيتي_LHS_سوماري_إحصاءات` | `ideasim.sensitivity.LHSSummaryStats` | دالة |
| `يديسيم_سينسيتيفيتي_LHS_سوماري_إحصاءات_إلى_قاموس` | `ideasim.sensitivity.LHSSummaryStats.to_dict` | دالة |
| `يديسيم_سينسيتيفيتي_OAT_باراميتير_نتيجة` | `ideasim.sensitivity.OATParameterResult` | دالة |
| `يديسيم_سينسيتيفيتي_OAT_باراميتير_نتيجة_إلى_قاموس` | `ideasim.sensitivity.OATParameterResult.to_dict` | دالة |
| `يديسيم_سينسيتيفيتي_سينسيتيفيتي_نتيجة` | `ideasim.sensitivity.SensitivityResult` | دالة |
| `يديسيم_سينسيتيفيتي_سينسيتيفيتي_نتيجة_إلى_قاموس` | `ideasim.sensitivity.SensitivityResult.to_dict` | دالة |
| `يديسيم_سينسيتيفيتي_شغّل_سوماري` | `ideasim.sensitivity.RunSummary` | دالة |
| `يديسيم_سينسيتيفيتي_شغّل_سوماري_إلى_قاموس` | `ideasim.sensitivity.RunSummary.to_dict` | دالة |
| `يديسيم_سينسيتيفيتي_شغّل_سينسيتيفيتي` | `ideasim.sensitivity.run_sensitivity` | دالة |
| `يديسيم_سينسيتيفيتي_شغّل_لهس` | `ideasim.sensitivity.run_lhs` | دالة |
| `يديسيم_سينسيتيفيتي_شغّل_وت` | `ideasim.sensitivity.run_oat` | دالة |
| `يديسيم_فاليداتيون_فاليدات_إعداد` | `ideasim.validation.validate_config` | دالة |
| `يديسيم_فاليداتيون_فاليداتيون_خطأ` | `ideasim.validation.ValidationError` | دالة |
| `يديسيم_فاليداتيون_فاليداتيون_نتيجة` | `ideasim.validation.ValidationResult` | دالة |
| `يديسيم_فاليداتيون_فاليداتيون_نتيجة_أضف_خطأ` | `ideasim.validation.ValidationResult.add_error` | دالة |
| `يديسيم_فاليداتيون_فاليداتيون_نتيجة_أضف_وارنينج` | `ideasim.validation.ValidationResult.add_warning` | دالة |
| `يديسيم_فاليداتيون_فاليداتيون_نتيجة_سوماري` | `ideasim.validation.ValidationResult.summary` | دالة |
| `يديسيم_كلي_مين` | `ideasim.cli.main` | دالة |
| `يديسيم_هيلث_تشيك_هيلث` | `ideasim.health.check_health` | دالة |
| `يديسيم_هيلث_هيلث_تشيك` | `ideasim.health.HealthCheck` | دالة |
| `يديسيم_هيلث_هيلث_ريبورت` | `ideasim.health.HealthReport` | دالة |
| `يديسيم_هيلث_هيلث_ريبورت_إلى_قاموس` | `ideasim.health.HealthReport.to_dict` | دالة |
| `يديسيم_هيلث_هيلث_ريبورت_سوماري` | `ideasim.health.HealthReport.summary` | دالة |
| `يديسيم_يفالواتيون_بارلجوف_بويلد_بارلجوف_داتاسيت` | `ideasim.evaluation.parlgov.build_parlgov_dataset` | دالة |
| `يديسيم_يفالواتيون_بارلجوف_دونلود_اند_بويلد` | `ideasim.evaluation.parlgov.download_and_build` | دالة |
| `يديسيم_يفالواتيون_بارلجوف_دونلود_كسف` | `ideasim.evaluation.parlgov.download_csv` | دالة |
| `يديسيم_يفالواتيون_داتاسيت_حمّل_داتاسيت` | `ideasim.evaluation.dataset.load_dataset` | دالة |
| `يديسيم_يفالواتيون_داتاسيت_ساف_داتاسيت` | `ideasim.evaluation.dataset.save_dataset` | دالة |
| `يديسيم_يفالواتيون_داتاسيت_وبسيرفيد_بيانات_بوينت` | `ideasim.evaluation.dataset.ObservedDataPoint` | دالة |
| `يديسيم_يفالواتيون_داتاسيت_وبسيرفيد_داتاسيت` | `ideasim.evaluation.dataset.ObservedDataset` | دالة |
| `يديسيم_يفالواتيون_داتاسيت_وبسيرفيد_داتاسيت_اس_ماتريكس` | `ideasim.evaluation.dataset.ObservedDataset.as_matrix` | دالة |
| `يديسيم_يفالواتيون_داتاسيت_وبسيرفيد_داتاسيت_شاريس_عند_سنة` | `ideasim.evaluation.dataset.ObservedDataset.shares_at_year` | دالة |
| `يديسيم_يفالواتيون_داتاسيت_وبسيرفيد_داتاسيت_صفّي_يرس` | `ideasim.evaluation.dataset.ObservedDataset.filter_years` | دالة |
| `يديسيم_يفالواتيون_داتاسيت_وبسيرفيد_داتاسيت_صفّي_يرس_يكسكلوسيف_بدء` | `ideasim.evaluation.dataset.ObservedDataset.filter_years_exclusive_start` | دالة |
| `يديسيم_يفالواتيون_رونير_شغّل_يفالواتيون` | `ideasim.evaluation.runner.run_evaluation` | دالة |
| `يديسيم_يفالواتيون_رونير_فولد_نتيجة` | `ideasim.evaluation.runner.FoldResult` | دالة |
| `يديسيم_يفالواتيون_رونير_فولد_نتيجة_إلى_قاموس` | `ideasim.evaluation.runner.FoldResult.to_dict` | دالة |
| `يديسيم_يفالواتيون_رونير_يفالواتيون_نتيجة` | `ideasim.evaluation.runner.EvaluationResult` | دالة |
| `يديسيم_يفالواتيون_رونير_يفالواتيون_نتيجة_إلى_قاموس` | `ideasim.evaluation.runner.EvaluationResult.to_dict` | دالة |
| `يديسيم_يفالواتيون_رونير_يفالواتيون_نتيجة_ساف` | `ideasim.evaluation.runner.EvaluationResult.save` | دالة |
| `يديسيم_يفالواتيون_سبليتس_تيمبورال_ترين_تيست_قسّم` | `ideasim.evaluation.splits.temporal_train_test_split` | دالة |
| `يديسيم_يفالواتيون_سبليتس_تيمبورال_قسّم` | `ideasim.evaluation.splits.TemporalSplit` | دالة |
| `يديسيم_يفالواتيون_سبليتس_تيمبورال_قسّم_قسّم_داتاسيت` | `ideasim.evaluation.splits.TemporalSplit.split_dataset` | دالة |
| `يديسيم_يفالواتيون_سبليتس_تيمبورال_كفولد` | `ideasim.evaluation.splits.temporal_kfold` | دالة |
| `يديسيم_يفالواتيون_فيتينج_بويلد_باراميتير_سبيك` | `ideasim.evaluation.fitting.build_parameter_spec` | دالة |
| `يديسيم_يفالواتيون_فيتينج_فيت_باراميتيرس` | `ideasim.evaluation.fitting.fit_parameters` | دالة |
| `يديسيم_يفالواتيون_فيتينج_فيت_نتيجة` | `ideasim.evaluation.fitting.FitResult` | دالة |
| `يديسيم_يفالواتيون_فيتينج_فيت_نتيجة_إلى_قاموس` | `ideasim.evaluation.fitting.FitResult.to_dict` | دالة |
| `يديسيم_يفالواتيون_فيتينج_فيتابل_باراميتير` | `ideasim.evaluation.fitting.FittableParameter` | دالة |
| `يديسيم_يفالواتيون_ميتريكس_كومبوت_ميتريكس` | `ideasim.evaluation.metrics.compute_metrics` | دالة |
| `يديسيم_يفالواتيون_ميتريكس_يفالواتيون_ميتريكس` | `ideasim.evaluation.metrics.EvaluationMetrics` | دالة |
| `يديسيم_يفالواتيون_ميتريكس_يفالواتيون_ميتريكس_إلى_قاموس` | `ideasim.evaluation.metrics.EvaluationMetrics.to_dict` | دالة |
| `يديسيم_ينجين_سيمولات` | `ideasim.engine.simulate` | دالة |
| `يديسيم_يو_حمّل_إعداد` | `ideasim.io.load_config` | دالة |
| `يديسيم_يو_ساف_إعداد` | `ideasim.io.save_config` | دالة |
| `يديسيم_يو_ساف_نتيجة` | `ideasim.io.save_result` | دالة |
| `يديسيم_يو_نتيجة_إلى_قاموس` | `ideasim.io.result_to_dict` | دالة |
| `يديسيم_يفالواتيون_بارلجوف_بارلجوف_PARTY_URL` | `ideasim.evaluation.parlgov.PARLGOV_PARTY_URL` | ثابت |
| `يديسيم_يفالواتيون_بارلجوف_بارلجوف_يليكتيون_URL` | `ideasim.evaluation.parlgov.PARLGOV_ELECTION_URL` | ثابت |
