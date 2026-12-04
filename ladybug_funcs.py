"""مولّد تلقائياً — مكتبة ladybug لـ APL.

مكتبة ladybug للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ladybug، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LADYBUG_FUNCS = {
    "لاديبوج_أنواع_ارو_ريل_تابل_لياوت": "ladybug.types.ArrowRelTableLayout",
    "لاديبوج_أنواع_نوع": "ladybug.types.Type",
    "لاديبوج_اسينك_كونيكتيون_اسينك_كونيكتيون": "ladybug.async_connection.AsyncConnection",
    "لاديبوج_اسينك_كونيكتيون_اسينك_كونيكتيون_أغلق": "ladybug.async_connection.AsyncConnection.close",
    "لاديبوج_اسينك_كونيكتيون_اسينك_كونيكتيون_اكوير_كونيكتيون": "ladybug.async_connection.AsyncConnection.acquire_connection",
    "لاديبوج_اسينك_كونيكتيون_اسينك_كونيكتيون_بريبار": "ladybug.async_connection.AsyncConnection.prepare",
    "لاديبوج_اسينك_كونيكتيون_اسينك_كونيكتيون_ريليس_كونيكتيون": "ladybug.async_connection.AsyncConnection.release_connection",
    "لاديبوج_اسينك_كونيكتيون_اسينك_كونيكتيون_ضبط_كويري_مهلة": "ladybug.async_connection.AsyncConnection.set_query_timeout",
    "لاديبوج_اسينك_كونيكتيون_اسينك_كونيكتيون_يكسيكوت": "ladybug.async_connection.AsyncConnection.execute",
    "لاديبوج_بريباريد_ستاتيمينت_بريباريد_ستاتيمينت": "ladybug.prepared_statement.PreparedStatement",
    "لاديبوج_بريباريد_ستاتيمينت_بريباريد_ستاتيمينت_أغلق": "ladybug.prepared_statement.PreparedStatement.close",
    "لاديبوج_بريباريد_ستاتيمينت_بريباريد_ستاتيمينت_جلب_خطأ_ميساج": "ladybug.prepared_statement.PreparedStatement.get_error_message",
    "لاديبوج_بريباريد_ستاتيمينت_بريباريد_ستاتيمينت_هل_سوكسيس": "ladybug.prepared_statement.PreparedStatement.is_success",
    "لاديبوج_تورتش_جيوميتريك_نتيجة_كونفيرتير_تورتش_جيوميتريك_نتيجة_كونفيرتير": "ladybug.torch_geometric_result_converter.TorchGeometricResultConverter",
    "لاديبوج_تورتش_جيوميتريك_نتيجة_كونفيرتير_تورتش_جيوميتريك_نتيجة_كونفيرتير_جلب_اس_تورتش_جيوميتريك": "ladybug.torch_geometric_result_converter.TorchGeometricResultConverter.get_as_torch_geometric",
    "لاديبوج_داتاباس_داتاباس": "ladybug.database.Database",
    "لاديبوج_داتاباس_داتاباس_أغلق": "ladybug.database.Database.close",
    "لاديبوج_داتاباس_داتاباس_تشيك_فور_داتاباس_أغلق": "ladybug.database.Database.check_for_database_close",
    "لاديبوج_داتاباس_داتاباس_جلب_تورتش_جيوميتريك_ريموت_باكيند": "ladybug.database.Database.get_torch_geometric_remote_backend",
    "لاديبوج_داتاباس_داتاباس_جلب_ستوراج_فيرسيون": "ladybug.database.Database.get_storage_version",
    "لاديبوج_داتاباس_داتاباس_جلب_فيرسيون": "ladybug.database.Database.get_version",
    "لاديبوج_داتاباس_داتاباس_ينيت_بيبيند_داتاباس": "ladybug.database.Database.init_pybind_database",
    "لاديبوج_داتاباس_داتاباس_ينيت_داتاباس": "ladybug.database.Database.init_database",
    "لاديبوج_كونيكتيون_كونيكتيون": "ladybug.connection.Connection",
    "لاديبوج_كونيكتيون_كونيكتيون_أسقط_ارو_تابل": "ladybug.connection.Connection.drop_arrow_table",
    "لاديبوج_كونيكتيون_كونيكتيون_أغلق": "ladybug.connection.Connection.close",
    "لاديبوج_كونيكتيون_كونيكتيون_إنشاء_ارو_تابل": "ladybug.connection.Connection.create_arrow_table",
    "لاديبوج_كونيكتيون_كونيكتيون_إنشاء_ارو_ريل_تابل": "ladybug.connection.Connection.create_arrow_rel_table",
    "لاديبوج_كونيكتيون_كونيكتيون_إنشاء_فونكتيون": "ladybug.connection.Connection.create_function",
    "لاديبوج_كونيكتيون_كونيكتيون_احذف_فونكتيون": "ladybug.connection.Connection.remove_function",
    "لاديبوج_كونيكتيون_كونيكتيون_بريبار": "ladybug.connection.Connection.prepare",
    "لاديبوج_كونيكتيون_كونيكتيون_ضبط_أقصى_ثريدس_فور_يكسيك": "ladybug.connection.Connection.set_max_threads_for_exec",
    "لاديبوج_كونيكتيون_كونيكتيون_ضبط_كويري_مهلة": "ladybug.connection.Connection.set_query_timeout",
    "لاديبوج_كونيكتيون_كونيكتيون_كويري_اس_ارو": "ladybug.connection.Connection.query_as_arrow",
    "لاديبوج_كونيكتيون_كونيكتيون_يكسيكوت": "ladybug.connection.Connection.execute",
    "لاديبوج_كونيكتيون_كونيكتيون_ينتيروبت": "ladybug.connection.Connection.interrupt",
    "لاديبوج_كونيكتيون_كونيكتيون_ينيت_كونيكتيون": "ladybug.connection.Connection.init_connection",
    "لاديبوج_كويري_نتيجة_CSR_نتيجة": "ladybug.query_result.CSRResult",
    "لاديبوج_كويري_نتيجة_ارو_كويري_نتيجة": "ladybug.query_result.ArrowQueryResult",
    "لاديبوج_كويري_نتيجة_ارو_كويري_نتيجة_جلب_اس_ارو": "ladybug.query_result.ArrowQueryResult.get_as_arrow",
    "لاديبوج_كويري_نتيجة_ارو_كويري_نتيجة_كسر": "ladybug.query_result.ArrowQueryResult.csr",
    "لاديبوج_كويري_نتيجة_كويري_نتيجة": "ladybug.query_result.QueryResult",
    "لاديبوج_كويري_نتيجة_كويري_نتيجة_أغلق": "ladybug.query_result.QueryResult.close",
    "لاديبوج_كويري_نتيجة_كويري_نتيجة_تشيك_فور_كويري_نتيجة_أغلق": "ladybug.query_result.QueryResult.check_for_query_result_close",
    "لاديبوج_كويري_نتيجة_كويري_نتيجة_جلب_اس_ارو": "ladybug.query_result.QueryResult.get_as_arrow",
    "لاديبوج_كويري_نتيجة_كويري_نتيجة_جلب_اس_بل": "ladybug.query_result.QueryResult.get_as_pl",
    "لاديبوج_كويري_نتيجة_كويري_نتيجة_جلب_اس_تورتش_جيوميتريك": "ladybug.query_result.QueryResult.get_as_torch_geometric",
    "لاديبوج_كويري_نتيجة_كويري_نتيجة_جلب_اس_دف": "ladybug.query_result.QueryResult.get_as_df",
    "لاديبوج_كويري_نتيجة_كويري_نتيجة_جلب_اس_نيتوركس": "ladybug.query_result.QueryResult.get_as_networkx",
    "لاديبوج_كويري_نتيجة_كويري_نتيجة_جلب_التالي": "ladybug.query_result.QueryResult.get_next",
    "لاديبوج_كويري_نتيجة_كويري_نتيجة_جلب_ستشيما": "ladybug.query_result.QueryResult.get_schema",
    "لاديبوج_كويري_نتيجة_كويري_نتيجة_جلب_كل": "ladybug.query_result.QueryResult.get_all",
    "لاديبوج_كويري_نتيجة_كويري_نتيجة_جلب_كولومن_بيانات_أنواع": "ladybug.query_result.QueryResult.get_column_data_types",
    "لاديبوج_كويري_نتيجة_كويري_نتيجة_جلب_كولومن_ناميس": "ladybug.query_result.QueryResult.get_column_names",
    "لاديبوج_كويري_نتيجة_كويري_نتيجة_جلب_كومبيلينج_وقت": "ladybug.query_result.QueryResult.get_compiling_time",
    "لاديبوج_كويري_نتيجة_كويري_نتيجة_جلب_ن": "ladybug.query_result.QueryResult.get_n",
    "لاديبوج_كويري_نتيجة_كويري_نتيجة_جلب_نوم_توبليس": "ladybug.query_result.QueryResult.get_num_tuples",
    "لاديبوج_كويري_نتيجة_كويري_نتيجة_جلب_يكسيكوتيون_وقت": "ladybug.query_result.QueryResult.get_execution_time",
    "لاديبوج_كويري_نتيجة_كويري_نتيجة_روس_اس_قاموس": "ladybug.query_result.QueryResult.rows_as_dict",
    "لاديبوج_كويري_نتيجة_كويري_نتيجة_ريسيت_مكرر": "ladybug.query_result.QueryResult.reset_iterator",
    "لاديبوج_كويري_نتيجة_كويري_نتيجة_يملك_التالي": "ladybug.query_result.QueryResult.has_next",
}

LADYBUG_CONSTS = {
    "لاديبوج_اسينك_كونيكتيون_TYPE_تشيكينج": "ladybug.async_connection.TYPE_CHECKING",
    "لاديبوج_بريباريد_ستاتيمينت_TYPE_تشيكينج": "ladybug.prepared_statement.TYPE_CHECKING",
    "لاديبوج_تورتش_جيوميتريك_نتيجة_كونفيرتير_DST": "ladybug.torch_geometric_result_converter.DST",
    "لاديبوج_تورتش_جيوميتريك_نتيجة_كونفيرتير_ID": "ladybug.torch_geometric_result_converter.ID",
    "لاديبوج_تورتش_جيوميتريك_نتيجة_كونفيرتير_LABEL": "ladybug.torch_geometric_result_converter.LABEL",
    "لاديبوج_تورتش_جيوميتريك_نتيجة_كونفيرتير_SRC": "ladybug.torch_geometric_result_converter.SRC",
    "لاديبوج_تورتش_جيوميتريك_نتيجة_كونفيرتير_TYPE_تشيكينج": "ladybug.torch_geometric_result_converter.TYPE_CHECKING",
    "لاديبوج_داتاباس_TYPE_تشيكينج": "ladybug.database.TYPE_CHECKING",
    "لاديبوج_كونستانتس_DST": "ladybug.constants.DST",
    "لاديبوج_كونستانتس_ID": "ladybug.constants.ID",
    "لاديبوج_كونستانتس_LABEL": "ladybug.constants.LABEL",
    "لاديبوج_كونستانتس_NODES": "ladybug.constants.NODES",
    "لاديبوج_كونستانتس_RELS": "ladybug.constants.RELS",
    "لاديبوج_كونستانتس_SRC": "ladybug.constants.SRC",
    "لاديبوج_كونيكتيون_TYPE_تشيكينج": "ladybug.connection.TYPE_CHECKING",
    "لاديبوج_كويري_نتيجة_DST": "ladybug.query_result.DST",
    "لاديبوج_كويري_نتيجة_ID": "ladybug.query_result.ID",
    "لاديبوج_كويري_نتيجة_LABEL": "ladybug.query_result.LABEL",
    "لاديبوج_كويري_نتيجة_NODES": "ladybug.query_result.NODES",
    "لاديبوج_كويري_نتيجة_RELS": "ladybug.query_result.RELS",
    "لاديبوج_كويري_نتيجة_SRC": "ladybug.query_result.SRC",
    "لاديبوج_كويري_نتيجة_TYPE_تشيكينج": "ladybug.query_result.TYPE_CHECKING",
}

IMPORT_MODULES = ['ladybug', 'ladybug.async_connection', 'ladybug.connection', 'ladybug.constants', 'ladybug.database', 'ladybug.prepared_statement', 'ladybug.query_result', 'ladybug.torch_geometric_result_converter', 'ladybug.types']
IMPORT_CHECK = r"(?<![\w.])(?:ladybug)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LADYBUG_HELP = [
    "# ladybug - مكتبة ladybug للغة APL",
]

_LADYBUG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ladybug_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LADYBUG_CONSTS:
        return LADYBUG_CONSTS[word]
    if word in LADYBUG_FUNCS:
        return LADYBUG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LADYBUG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LADYBUG_TOKEN.sub(_ladybug_replace, text)
