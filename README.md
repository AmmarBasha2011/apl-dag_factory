# مكتبة dag_factory للغة APL

مكتبة dagfactory للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `dagfactory`.

## التثبيت

```
عمار مكتبة تحميل dag_factory
```

أو من داخل مشروعك:

```apl
استورد dagfactory
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `dagfactory`، فلازم تكون متسطبة:

```
pip install dag-factory
```

## الكلمات اللي بتضيفها

**66 عنصراً عربياً** (الدوال: 56، الثوابت: 10).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `داجفاكتوري_بارسيرس_ساف_يفال_فيسيتور` | `dagfactory.parsers.SafeEvalVisitor` | دالة |
| `داجفاكتوري_بارسيرس_ساف_يفال_فيسيتور_جينيريك_فيسيت` | `dagfactory.parsers.SafeEvalVisitor.generic_visit` | دالة |
| `داجفاكتوري_بارسيرس_ساف_يفال_فيسيتور_فيسيت_اسم` | `dagfactory.parsers.SafeEvalVisitor.visit_Name` | دالة |
| `داجفاكتوري_بارسيرس_ساف_يفال_فيسيتور_فيسيت_بين_وب` | `dagfactory.parsers.SafeEvalVisitor.visit_BinOp` | دالة |
| `داجفاكتوري_بارسيرس_ساف_يفال_فيسيتور_فيسيت_كونستانت` | `dagfactory.parsers.SafeEvalVisitor.visit_Constant` | دالة |
| `داجفاكتوري_بارسيرس_ساف_يفال_فيسيتور_فيسيت_يكسبريسيون` | `dagfactory.parsers.SafeEvalVisitor.visit_Expression` | دالة |
| `داجفاكتوري_بارسيرس_ساف_يفال_فيسيتور_يفالوات` | `dagfactory.parsers.SafeEvalVisitor.evaluate` | دالة |
| `داجفاكتوري_بلوجين_داج_فاكتوري_بلوجين` | `dagfactory.plugin.DagFactoryPlugin` | دالة |
| `داجفاكتوري_تيليميتري_شاولد_يميت` | `dagfactory.telemetry.should_emit` | دالة |
| `داجفاكتوري_تيليميتري_كوليكت_ستاندارد_وساج_ميتريكس` | `dagfactory.telemetry.collect_standard_usage_metrics` | دالة |
| `داجفاكتوري_تيليميتري_يميت_وساج_ميتريكس` | `dagfactory.telemetry.emit_usage_metrics` | دالة |
| `داجفاكتوري_تيليميتري_يميت_وساج_ميتريكس_يف_ينابليد` | `dagfactory.telemetry.emit_usage_metrics_if_enabled` | دالة |
| `داجفاكتوري_داجبويلدير_داج_بويلدير` | `dagfactory.dagbuilder.DagBuilder` | دالة |
| `داجفاكتوري_داجبويلدير_داج_بويلدير_ادجوست_جينيرال_تاسك_بارامس` | `dagfactory.dagbuilder.DagBuilder.adjust_general_task_params` | دالة |
| `داجفاكتوري_داجبويلدير_داج_بويلدير_بروسيس_ملف_ويث_داتاسيتس` | `dagfactory.dagbuilder.DagBuilder.process_file_with_datasets` | دالة |
| `داجفاكتوري_داجبويلدير_داج_بويلدير_بويلد` | `dagfactory.dagbuilder.DagBuilder.build` | دالة |
| `داجفاكتوري_داجبويلدير_داج_بويلدير_توبولوجيكال_رتّب_تاسكس` | `dagfactory.dagbuilder.DagBuilder.topological_sort_tasks` | دالة |
| `داجفاكتوري_داجبويلدير_داج_بويلدير_جلب_داج_بارامس` | `dagfactory.dagbuilder.DagBuilder.get_dag_params` | دالة |
| `داجفاكتوري_داجبويلدير_داج_بويلدير_ريبلاك_كوارجس_قيم_اس_تاسكس` | `dagfactory.dagbuilder.DagBuilder.replace_kwargs_values_as_tasks` | دالة |
| `داجفاكتوري_داجبويلدير_داج_بويلدير_ريبلاك_يكسباند_قيم` | `dagfactory.dagbuilder.DagBuilder.replace_expand_values` | دالة |
| `داجفاكتوري_داجبويلدير_داج_بويلدير_ساف_يفال` | `dagfactory.dagbuilder.DagBuilder.safe_eval` | دالة |
| `داجفاكتوري_داجبويلدير_داج_بويلدير_ضبط_ديبيندينسيس` | `dagfactory.dagbuilder.DagBuilder.set_dependencies` | دالة |
| `داجفاكتوري_داجبويلدير_داج_بويلدير_ضبط_رد_نداء` | `dagfactory.dagbuilder.DagBuilder.set_callback` | دالة |
| `داجفاكتوري_داجبويلدير_داج_بويلدير_كونفيجور_ستشيدول` | `dagfactory.dagbuilder.DagBuilder.configure_schedule` | دالة |
| `داجفاكتوري_داجبويلدير_داج_بويلدير_ماك_تاسك` | `dagfactory.dagbuilder.DagBuilder.make_task` | دالة |
| `داجفاكتوري_داجبويلدير_داج_بويلدير_ماك_تاسك_جراوبس` | `dagfactory.dagbuilder.DagBuilder.make_task_groups` | دالة |
| `داجفاكتوري_داجبويلدير_داج_بويلدير_ماك_مزخرف` | `dagfactory.dagbuilder.DagBuilder.make_decorator` | دالة |
| `داجفاكتوري_داجبويلدير_داج_بويلدير_ماك_نيستيد_تاسك_جراوبس` | `dagfactory.dagbuilder.DagBuilder.make_nested_task_groups` | دالة |
| `داجفاكتوري_داجبويلدير_داج_بويلدير_يفالوات_شرط_ويث_داتاسيتس` | `dagfactory.dagbuilder.DagBuilder.evaluate_condition_with_datasets` | دالة |
| `داجفاكتوري_داجفاكتوري_حمّل_يامل_داجس` | `dagfactory.dagfactory.load_yaml_dags` | دالة |
| `داجفاكتوري_سيتينجس_كونفيرت_إلى_بولين` | `dagfactory.settings.convert_to_boolean` | دالة |
| `داجفاكتوري_ليستينيرس_رونتيم_يفينت_عند_داج_شغّل_سوكسيس` | `dagfactory.listeners.runtime_event.on_dag_run_success` | دالة |
| `داجفاكتوري_ليستينيرس_رونتيم_يفينت_عند_داج_شغّل_فيليد` | `dagfactory.listeners.runtime_event.on_dag_run_failed` | دالة |
| `داجفاكتوري_ليستينيرس_رونتيم_يفينت_هل_داجفاكتوري_داج` | `dagfactory.listeners.runtime_event.is_dagfactory_dag` | دالة |
| `داجفاكتوري_ليستينيرس_رونتيم_يفينت_يفينت_ستاتوس` | `dagfactory.listeners.runtime_event.EventStatus` | دالة |
| `داجفاكتوري_وتيلس_بارس_قائمة_داتاسيتس` | `dagfactory.utils.parse_list_datasets` | دالة |
| `داجفاكتوري_وتيلس_تشيك_تيمبلات_سيرتشباث` | `dagfactory.utils.check_template_searchpath` | دالة |
| `داجفاكتوري_وتيلس_تشيك_قاموس_مفتاح` | `dagfactory.utils.check_dict_key` | دالة |
| `داجفاكتوري_وتيلس_جلب_بيثون_كالابل` | `dagfactory.utils.get_python_callable` | دالة |
| `داجفاكتوري_وتيلس_جلب_بيثون_كالابل_لامبدا` | `dagfactory.utils.get_python_callable_lambda` | دالة |
| `داجفاكتوري_وتيلس_جلب_تاريخ_ووقت` | `dagfactory.utils.get_datetime` | دالة |
| `داجفاكتوري_وتيلس_جلب_جسون_سيرياليزيد_كالابل` | `dagfactory.utils.get_json_serialized_callable` | دالة |
| `داجفاكتوري_وتيلس_جلب_داتاسيتس_طبّق_وري_يامل_ملف` | `dagfactory.utils.get_datasets_map_uri_yaml_file` | دالة |
| `داجفاكتوري_وتيلس_جلب_داتاسيتس_وري_يامل_ملف` | `dagfactory.utils.get_datasets_uri_yaml_file` | دالة |
| `داجفاكتوري_وتيلس_جلب_وقت_فرق` | `dagfactory.utils.get_time_delta` | دالة |
| `داجفاكتوري_وتيلس_جلب_يكسباند_بارتيال_كوارجس` | `dagfactory.utils.get_expand_partial_kwargs` | دالة |
| `داجفاكتوري_وتيلس_حدّث_يامل_ستروكتور` | `dagfactory.utils.update_yaml_structure` | دالة |
| `داجفاكتوري_وتيلس_كاست_ويث_نوع` | `dagfactory.utils.cast_with_type` | دالة |
| `داجفاكتوري_وتيلس_كونفيرت_إلى_سناك_كاس` | `dagfactory.utils.convert_to_snake_case` | دالة |
| `داجفاكتوري_وتيلس_ماك_فاليد_فاريابل_اسم` | `dagfactory.utils.make_valid_variable_name` | دالة |
| `داجفاكتوري_وتيلس_ميرج_كونفيجس` | `dagfactory.utils.merge_configs` | دالة |
| `داجفاكتوري_وتيلس_هل_بارتيال_دوبليكاتيد` | `dagfactory.utils.is_partial_duplicated` | دالة |
| `داجفاكتوري_وتيلس_يكستراكت_داتاسيت_ناميس` | `dagfactory.utils.extract_dataset_names` | دالة |
| `داجفاكتوري_وتيلس_يكستراكت_ستوراج_ناميس` | `dagfactory.utils.extract_storage_names` | دالة |
| `داجفاكتوري_يكسيبتيونس_داج_فاكتوري_إعداد_استثناء` | `dagfactory.exceptions.DagFactoryConfigException` | دالة |
| `داجفاكتوري_يكسيبتيونس_داج_فاكتوري_استثناء` | `dagfactory.exceptions.DagFactoryException` | دالة |
| `داجفاكتوري_داجبويلدير_يرفلو3_MAJOR_فيرسيون` | `dagfactory.dagbuilder.AIRFLOW3_MAJOR_VERSION` | ثابت |
| `داجفاكتوري_داجبويلدير_يرفلو_فيرسيون` | `dagfactory.dagbuilder.AIRFLOW_VERSION` | ثابت |
| `داجفاكتوري_كونستانتس_تيليميتري_URL` | `dagfactory.constants.TELEMETRY_URL` | ثابت |
| `داجفاكتوري_كونستانتس_تيليميتري_فيرسيون` | `dagfactory.constants.TELEMETRY_VERSION` | ثابت |
| `داجفاكتوري_كونستانتس_تيليميتري_مهلة` | `dagfactory.constants.TELEMETRY_TIMEOUT` | ثابت |
| `داجفاكتوري_كونستانتس_يرفلو3_MAJOR_فيرسيون` | `dagfactory.constants.AIRFLOW3_MAJOR_VERSION` | ثابت |
| `داجفاكتوري_ليستينيرس_رونتيم_يفينت_DAG_RUN` | `dagfactory.listeners.runtime_event.DAG_RUN` | ثابت |
| `داجفاكتوري_ليستينيرس_رونتيم_يفينت_يرفلو_فيرسيون` | `dagfactory.listeners.runtime_event.AIRFLOW_VERSION` | ثابت |
| `داجفاكتوري_ليستينيرس_رونتيم_يفينت_يفينت_ستاتوس_سوكسيس` | `dagfactory.listeners.runtime_event.EventStatus.SUCCESS` | ثابت |
| `داجفاكتوري_ليستينيرس_رونتيم_يفينت_يفينت_ستاتوس_فيليد` | `dagfactory.listeners.runtime_event.EventStatus.FAILED` | ثابت |
