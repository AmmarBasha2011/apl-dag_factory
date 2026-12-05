"""مولّد تلقائياً — مكتبة dag_factory لـ APL.

مكتبة dagfactory للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dagfactory، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DAG_FACTORY_FUNCS = {
    "داجفاكتوري_بارسيرس_ساف_يفال_فيسيتور": "dagfactory.parsers.SafeEvalVisitor",
    "داجفاكتوري_بارسيرس_ساف_يفال_فيسيتور_جينيريك_فيسيت": "dagfactory.parsers.SafeEvalVisitor.generic_visit",
    "داجفاكتوري_بارسيرس_ساف_يفال_فيسيتور_فيسيت_اسم": "dagfactory.parsers.SafeEvalVisitor.visit_Name",
    "داجفاكتوري_بارسيرس_ساف_يفال_فيسيتور_فيسيت_بين_وب": "dagfactory.parsers.SafeEvalVisitor.visit_BinOp",
    "داجفاكتوري_بارسيرس_ساف_يفال_فيسيتور_فيسيت_كونستانت": "dagfactory.parsers.SafeEvalVisitor.visit_Constant",
    "داجفاكتوري_بارسيرس_ساف_يفال_فيسيتور_فيسيت_يكسبريسيون": "dagfactory.parsers.SafeEvalVisitor.visit_Expression",
    "داجفاكتوري_بارسيرس_ساف_يفال_فيسيتور_يفالوات": "dagfactory.parsers.SafeEvalVisitor.evaluate",
    "داجفاكتوري_بلوجين_داج_فاكتوري_بلوجين": "dagfactory.plugin.DagFactoryPlugin",
    "داجفاكتوري_تيليميتري_شاولد_يميت": "dagfactory.telemetry.should_emit",
    "داجفاكتوري_تيليميتري_كوليكت_ستاندارد_وساج_ميتريكس": "dagfactory.telemetry.collect_standard_usage_metrics",
    "داجفاكتوري_تيليميتري_يميت_وساج_ميتريكس": "dagfactory.telemetry.emit_usage_metrics",
    "داجفاكتوري_تيليميتري_يميت_وساج_ميتريكس_يف_ينابليد": "dagfactory.telemetry.emit_usage_metrics_if_enabled",
    "داجفاكتوري_داجبويلدير_داج_بويلدير": "dagfactory.dagbuilder.DagBuilder",
    "داجفاكتوري_داجبويلدير_داج_بويلدير_ادجوست_جينيرال_تاسك_بارامس": "dagfactory.dagbuilder.DagBuilder.adjust_general_task_params",
    "داجفاكتوري_داجبويلدير_داج_بويلدير_بروسيس_ملف_ويث_داتاسيتس": "dagfactory.dagbuilder.DagBuilder.process_file_with_datasets",
    "داجفاكتوري_داجبويلدير_داج_بويلدير_بويلد": "dagfactory.dagbuilder.DagBuilder.build",
    "داجفاكتوري_داجبويلدير_داج_بويلدير_توبولوجيكال_رتّب_تاسكس": "dagfactory.dagbuilder.DagBuilder.topological_sort_tasks",
    "داجفاكتوري_داجبويلدير_داج_بويلدير_جلب_داج_بارامس": "dagfactory.dagbuilder.DagBuilder.get_dag_params",
    "داجفاكتوري_داجبويلدير_داج_بويلدير_ريبلاك_كوارجس_قيم_اس_تاسكس": "dagfactory.dagbuilder.DagBuilder.replace_kwargs_values_as_tasks",
    "داجفاكتوري_داجبويلدير_داج_بويلدير_ريبلاك_يكسباند_قيم": "dagfactory.dagbuilder.DagBuilder.replace_expand_values",
    "داجفاكتوري_داجبويلدير_داج_بويلدير_ساف_يفال": "dagfactory.dagbuilder.DagBuilder.safe_eval",
    "داجفاكتوري_داجبويلدير_داج_بويلدير_ضبط_ديبيندينسيس": "dagfactory.dagbuilder.DagBuilder.set_dependencies",
    "داجفاكتوري_داجبويلدير_داج_بويلدير_ضبط_رد_نداء": "dagfactory.dagbuilder.DagBuilder.set_callback",
    "داجفاكتوري_داجبويلدير_داج_بويلدير_كونفيجور_ستشيدول": "dagfactory.dagbuilder.DagBuilder.configure_schedule",
    "داجفاكتوري_داجبويلدير_داج_بويلدير_ماك_تاسك": "dagfactory.dagbuilder.DagBuilder.make_task",
    "داجفاكتوري_داجبويلدير_داج_بويلدير_ماك_تاسك_جراوبس": "dagfactory.dagbuilder.DagBuilder.make_task_groups",
    "داجفاكتوري_داجبويلدير_داج_بويلدير_ماك_مزخرف": "dagfactory.dagbuilder.DagBuilder.make_decorator",
    "داجفاكتوري_داجبويلدير_داج_بويلدير_ماك_نيستيد_تاسك_جراوبس": "dagfactory.dagbuilder.DagBuilder.make_nested_task_groups",
    "داجفاكتوري_داجبويلدير_داج_بويلدير_يفالوات_شرط_ويث_داتاسيتس": "dagfactory.dagbuilder.DagBuilder.evaluate_condition_with_datasets",
    "داجفاكتوري_داجفاكتوري_حمّل_يامل_داجس": "dagfactory.dagfactory.load_yaml_dags",
    "داجفاكتوري_سيتينجس_كونفيرت_إلى_بولين": "dagfactory.settings.convert_to_boolean",
    "داجفاكتوري_ليستينيرس_رونتيم_يفينت_عند_داج_شغّل_سوكسيس": "dagfactory.listeners.runtime_event.on_dag_run_success",
    "داجفاكتوري_ليستينيرس_رونتيم_يفينت_عند_داج_شغّل_فيليد": "dagfactory.listeners.runtime_event.on_dag_run_failed",
    "داجفاكتوري_ليستينيرس_رونتيم_يفينت_هل_داجفاكتوري_داج": "dagfactory.listeners.runtime_event.is_dagfactory_dag",
    "داجفاكتوري_ليستينيرس_رونتيم_يفينت_يفينت_ستاتوس": "dagfactory.listeners.runtime_event.EventStatus",
    "داجفاكتوري_وتيلس_بارس_قائمة_داتاسيتس": "dagfactory.utils.parse_list_datasets",
    "داجفاكتوري_وتيلس_تشيك_تيمبلات_سيرتشباث": "dagfactory.utils.check_template_searchpath",
    "داجفاكتوري_وتيلس_تشيك_قاموس_مفتاح": "dagfactory.utils.check_dict_key",
    "داجفاكتوري_وتيلس_جلب_بيثون_كالابل": "dagfactory.utils.get_python_callable",
    "داجفاكتوري_وتيلس_جلب_بيثون_كالابل_لامبدا": "dagfactory.utils.get_python_callable_lambda",
    "داجفاكتوري_وتيلس_جلب_تاريخ_ووقت": "dagfactory.utils.get_datetime",
    "داجفاكتوري_وتيلس_جلب_جسون_سيرياليزيد_كالابل": "dagfactory.utils.get_json_serialized_callable",
    "داجفاكتوري_وتيلس_جلب_داتاسيتس_طبّق_وري_يامل_ملف": "dagfactory.utils.get_datasets_map_uri_yaml_file",
    "داجفاكتوري_وتيلس_جلب_داتاسيتس_وري_يامل_ملف": "dagfactory.utils.get_datasets_uri_yaml_file",
    "داجفاكتوري_وتيلس_جلب_وقت_فرق": "dagfactory.utils.get_time_delta",
    "داجفاكتوري_وتيلس_جلب_يكسباند_بارتيال_كوارجس": "dagfactory.utils.get_expand_partial_kwargs",
    "داجفاكتوري_وتيلس_حدّث_يامل_ستروكتور": "dagfactory.utils.update_yaml_structure",
    "داجفاكتوري_وتيلس_كاست_ويث_نوع": "dagfactory.utils.cast_with_type",
    "داجفاكتوري_وتيلس_كونفيرت_إلى_سناك_كاس": "dagfactory.utils.convert_to_snake_case",
    "داجفاكتوري_وتيلس_ماك_فاليد_فاريابل_اسم": "dagfactory.utils.make_valid_variable_name",
    "داجفاكتوري_وتيلس_ميرج_كونفيجس": "dagfactory.utils.merge_configs",
    "داجفاكتوري_وتيلس_هل_بارتيال_دوبليكاتيد": "dagfactory.utils.is_partial_duplicated",
    "داجفاكتوري_وتيلس_يكستراكت_داتاسيت_ناميس": "dagfactory.utils.extract_dataset_names",
    "داجفاكتوري_وتيلس_يكستراكت_ستوراج_ناميس": "dagfactory.utils.extract_storage_names",
    "داجفاكتوري_يكسيبتيونس_داج_فاكتوري_إعداد_استثناء": "dagfactory.exceptions.DagFactoryConfigException",
    "داجفاكتوري_يكسيبتيونس_داج_فاكتوري_استثناء": "dagfactory.exceptions.DagFactoryException",
}

DAG_FACTORY_CONSTS = {
    "داجفاكتوري_داجبويلدير_يرفلو3_MAJOR_فيرسيون": "dagfactory.dagbuilder.AIRFLOW3_MAJOR_VERSION",
    "داجفاكتوري_داجبويلدير_يرفلو_فيرسيون": "dagfactory.dagbuilder.AIRFLOW_VERSION",
    "داجفاكتوري_كونستانتس_تيليميتري_URL": "dagfactory.constants.TELEMETRY_URL",
    "داجفاكتوري_كونستانتس_تيليميتري_فيرسيون": "dagfactory.constants.TELEMETRY_VERSION",
    "داجفاكتوري_كونستانتس_تيليميتري_مهلة": "dagfactory.constants.TELEMETRY_TIMEOUT",
    "داجفاكتوري_كونستانتس_يرفلو3_MAJOR_فيرسيون": "dagfactory.constants.AIRFLOW3_MAJOR_VERSION",
    "داجفاكتوري_ليستينيرس_رونتيم_يفينت_DAG_RUN": "dagfactory.listeners.runtime_event.DAG_RUN",
    "داجفاكتوري_ليستينيرس_رونتيم_يفينت_يرفلو_فيرسيون": "dagfactory.listeners.runtime_event.AIRFLOW_VERSION",
    "داجفاكتوري_ليستينيرس_رونتيم_يفينت_يفينت_ستاتوس_سوكسيس": "dagfactory.listeners.runtime_event.EventStatus.SUCCESS",
    "داجفاكتوري_ليستينيرس_رونتيم_يفينت_يفينت_ستاتوس_فيليد": "dagfactory.listeners.runtime_event.EventStatus.FAILED",
}

IMPORT_MODULES = ['dagfactory', 'dagfactory.constants', 'dagfactory.dagbuilder', 'dagfactory.dagfactory', 'dagfactory.exceptions', 'dagfactory.listeners.runtime_event', 'dagfactory.parsers', 'dagfactory.plugin', 'dagfactory.settings', 'dagfactory.telemetry', 'dagfactory.utils']
IMPORT_CHECK = r"(?<![\w.])(?:dagfactory)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DAG_FACTORY_HELP = [
    "# dag_factory - مكتبة dagfactory للغة APL",
]

_DAG_FACTORY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dag_factory_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DAG_FACTORY_CONSTS:
        return DAG_FACTORY_CONSTS[word]
    if word in DAG_FACTORY_FUNCS:
        return DAG_FACTORY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DAG_FACTORY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DAG_FACTORY_TOKEN.sub(_dag_factory_replace, text)
