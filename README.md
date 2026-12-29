Last updated: 2026-12-04

# مكتبة ladybug للغة APL

مكتبة ladybug للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ladybug`.

## التثبيت

```
عمار مكتبة تحميل ladybug
```

أو من داخل مشروعك:

```apl
استورد ladybug
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ladybug`، فلازم تكون متسطبة:

```
pip install ladybug
```

## الكلمات اللي بتضيفها

**83 عنصراً عربياً** (الدوال: 61، الثوابت: 22).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `لاديبوج_أنواع_ارو_ريل_تابل_لياوت` | `ladybug.types.ArrowRelTableLayout` | دالة |
| `لاديبوج_أنواع_نوع` | `ladybug.types.Type` | دالة |
| `لاديبوج_اسينك_كونيكتيون_اسينك_كونيكتيون` | `ladybug.async_connection.AsyncConnection` | دالة |
| `لاديبوج_اسينك_كونيكتيون_اسينك_كونيكتيون_أغلق` | `ladybug.async_connection.AsyncConnection.close` | دالة |
| `لاديبوج_اسينك_كونيكتيون_اسينك_كونيكتيون_اكوير_كونيكتيون` | `ladybug.async_connection.AsyncConnection.acquire_connection` | دالة |
| `لاديبوج_اسينك_كونيكتيون_اسينك_كونيكتيون_بريبار` | `ladybug.async_connection.AsyncConnection.prepare` | دالة |
| `لاديبوج_اسينك_كونيكتيون_اسينك_كونيكتيون_ريليس_كونيكتيون` | `ladybug.async_connection.AsyncConnection.release_connection` | دالة |
| `لاديبوج_اسينك_كونيكتيون_اسينك_كونيكتيون_ضبط_كويري_مهلة` | `ladybug.async_connection.AsyncConnection.set_query_timeout` | دالة |
| `لاديبوج_اسينك_كونيكتيون_اسينك_كونيكتيون_يكسيكوت` | `ladybug.async_connection.AsyncConnection.execute` | دالة |
| `لاديبوج_بريباريد_ستاتيمينت_بريباريد_ستاتيمينت` | `ladybug.prepared_statement.PreparedStatement` | دالة |
| `لاديبوج_بريباريد_ستاتيمينت_بريباريد_ستاتيمينت_أغلق` | `ladybug.prepared_statement.PreparedStatement.close` | دالة |
| `لاديبوج_بريباريد_ستاتيمينت_بريباريد_ستاتيمينت_جلب_خطأ_ميساج` | `ladybug.prepared_statement.PreparedStatement.get_error_message` | دالة |
| `لاديبوج_بريباريد_ستاتيمينت_بريباريد_ستاتيمينت_هل_سوكسيس` | `ladybug.prepared_statement.PreparedStatement.is_success` | دالة |
| `لاديبوج_تورتش_جيوميتريك_نتيجة_كونفيرتير_تورتش_جيوميتريك_نتيجة_كونفيرتير` | `ladybug.torch_geometric_result_converter.TorchGeometricResultConverter` | دالة |
| `لاديبوج_تورتش_جيوميتريك_نتيجة_كونفيرتير_تورتش_جيوميتريك_نتيجة_كونفيرتير_جلب_اس_تورتش_جيوميتريك` | `ladybug.torch_geometric_result_converter.TorchGeometricResultConverter.get_as_torch_geometric` | دالة |
| `لاديبوج_داتاباس_داتاباس` | `ladybug.database.Database` | دالة |
| `لاديبوج_داتاباس_داتاباس_أغلق` | `ladybug.database.Database.close` | دالة |
| `لاديبوج_داتاباس_داتاباس_تشيك_فور_داتاباس_أغلق` | `ladybug.database.Database.check_for_database_close` | دالة |
| `لاديبوج_داتاباس_داتاباس_جلب_تورتش_جيوميتريك_ريموت_باكيند` | `ladybug.database.Database.get_torch_geometric_remote_backend` | دالة |
| `لاديبوج_داتاباس_داتاباس_جلب_ستوراج_فيرسيون` | `ladybug.database.Database.get_storage_version` | دالة |
| `لاديبوج_داتاباس_داتاباس_جلب_فيرسيون` | `ladybug.database.Database.get_version` | دالة |
| `لاديبوج_داتاباس_داتاباس_ينيت_بيبيند_داتاباس` | `ladybug.database.Database.init_pybind_database` | دالة |
| `لاديبوج_داتاباس_داتاباس_ينيت_داتاباس` | `ladybug.database.Database.init_database` | دالة |
| `لاديبوج_كونيكتيون_كونيكتيون` | `ladybug.connection.Connection` | دالة |
| `لاديبوج_كونيكتيون_كونيكتيون_أسقط_ارو_تابل` | `ladybug.connection.Connection.drop_arrow_table` | دالة |
| `لاديبوج_كونيكتيون_كونيكتيون_أغلق` | `ladybug.connection.Connection.close` | دالة |
| `لاديبوج_كونيكتيون_كونيكتيون_إنشاء_ارو_تابل` | `ladybug.connection.Connection.create_arrow_table` | دالة |
| `لاديبوج_كونيكتيون_كونيكتيون_إنشاء_ارو_ريل_تابل` | `ladybug.connection.Connection.create_arrow_rel_table` | دالة |
| `لاديبوج_كونيكتيون_كونيكتيون_إنشاء_فونكتيون` | `ladybug.connection.Connection.create_function` | دالة |
| `لاديبوج_كونيكتيون_كونيكتيون_احذف_فونكتيون` | `ladybug.connection.Connection.remove_function` | دالة |
| `لاديبوج_كونيكتيون_كونيكتيون_بريبار` | `ladybug.connection.Connection.prepare` | دالة |
| `لاديبوج_كونيكتيون_كونيكتيون_ضبط_أقصى_ثريدس_فور_يكسيك` | `ladybug.connection.Connection.set_max_threads_for_exec` | دالة |
| `لاديبوج_كونيكتيون_كونيكتيون_ضبط_كويري_مهلة` | `ladybug.connection.Connection.set_query_timeout` | دالة |
| `لاديبوج_كونيكتيون_كونيكتيون_كويري_اس_ارو` | `ladybug.connection.Connection.query_as_arrow` | دالة |
| `لاديبوج_كونيكتيون_كونيكتيون_يكسيكوت` | `ladybug.connection.Connection.execute` | دالة |
| `لاديبوج_كونيكتيون_كونيكتيون_ينتيروبت` | `ladybug.connection.Connection.interrupt` | دالة |
| `لاديبوج_كونيكتيون_كونيكتيون_ينيت_كونيكتيون` | `ladybug.connection.Connection.init_connection` | دالة |
| `لاديبوج_كويري_نتيجة_CSR_نتيجة` | `ladybug.query_result.CSRResult` | دالة |
| `لاديبوج_كويري_نتيجة_ارو_كويري_نتيجة` | `ladybug.query_result.ArrowQueryResult` | دالة |
| `لاديبوج_كويري_نتيجة_ارو_كويري_نتيجة_جلب_اس_ارو` | `ladybug.query_result.ArrowQueryResult.get_as_arrow` | دالة |
| `لاديبوج_كويري_نتيجة_ارو_كويري_نتيجة_كسر` | `ladybug.query_result.ArrowQueryResult.csr` | دالة |
| `لاديبوج_كويري_نتيجة_كويري_نتيجة` | `ladybug.query_result.QueryResult` | دالة |
| `لاديبوج_كويري_نتيجة_كويري_نتيجة_أغلق` | `ladybug.query_result.QueryResult.close` | دالة |
| `لاديبوج_كويري_نتيجة_كويري_نتيجة_تشيك_فور_كويري_نتيجة_أغلق` | `ladybug.query_result.QueryResult.check_for_query_result_close` | دالة |
| `لاديبوج_كويري_نتيجة_كويري_نتيجة_جلب_اس_ارو` | `ladybug.query_result.QueryResult.get_as_arrow` | دالة |
| `لاديبوج_كويري_نتيجة_كويري_نتيجة_جلب_اس_بل` | `ladybug.query_result.QueryResult.get_as_pl` | دالة |
| `لاديبوج_كويري_نتيجة_كويري_نتيجة_جلب_اس_تورتش_جيوميتريك` | `ladybug.query_result.QueryResult.get_as_torch_geometric` | دالة |
| `لاديبوج_كويري_نتيجة_كويري_نتيجة_جلب_اس_دف` | `ladybug.query_result.QueryResult.get_as_df` | دالة |
| `لاديبوج_كويري_نتيجة_كويري_نتيجة_جلب_اس_نيتوركس` | `ladybug.query_result.QueryResult.get_as_networkx` | دالة |
| `لاديبوج_كويري_نتيجة_كويري_نتيجة_جلب_التالي` | `ladybug.query_result.QueryResult.get_next` | دالة |
| `لاديبوج_كويري_نتيجة_كويري_نتيجة_جلب_ستشيما` | `ladybug.query_result.QueryResult.get_schema` | دالة |
| `لاديبوج_كويري_نتيجة_كويري_نتيجة_جلب_كل` | `ladybug.query_result.QueryResult.get_all` | دالة |
| `لاديبوج_كويري_نتيجة_كويري_نتيجة_جلب_كولومن_بيانات_أنواع` | `ladybug.query_result.QueryResult.get_column_data_types` | دالة |
| `لاديبوج_كويري_نتيجة_كويري_نتيجة_جلب_كولومن_ناميس` | `ladybug.query_result.QueryResult.get_column_names` | دالة |
| `لاديبوج_كويري_نتيجة_كويري_نتيجة_جلب_كومبيلينج_وقت` | `ladybug.query_result.QueryResult.get_compiling_time` | دالة |
| `لاديبوج_كويري_نتيجة_كويري_نتيجة_جلب_ن` | `ladybug.query_result.QueryResult.get_n` | دالة |
| `لاديبوج_كويري_نتيجة_كويري_نتيجة_جلب_نوم_توبليس` | `ladybug.query_result.QueryResult.get_num_tuples` | دالة |
| `لاديبوج_كويري_نتيجة_كويري_نتيجة_جلب_يكسيكوتيون_وقت` | `ladybug.query_result.QueryResult.get_execution_time` | دالة |
| `لاديبوج_كويري_نتيجة_كويري_نتيجة_روس_اس_قاموس` | `ladybug.query_result.QueryResult.rows_as_dict` | دالة |
| `لاديبوج_كويري_نتيجة_كويري_نتيجة_ريسيت_مكرر` | `ladybug.query_result.QueryResult.reset_iterator` | دالة |
| `لاديبوج_كويري_نتيجة_كويري_نتيجة_يملك_التالي` | `ladybug.query_result.QueryResult.has_next` | دالة |
| `لاديبوج_اسينك_كونيكتيون_TYPE_تشيكينج` | `ladybug.async_connection.TYPE_CHECKING` | ثابت |
| `لاديبوج_بريباريد_ستاتيمينت_TYPE_تشيكينج` | `ladybug.prepared_statement.TYPE_CHECKING` | ثابت |
| `لاديبوج_تورتش_جيوميتريك_نتيجة_كونفيرتير_DST` | `ladybug.torch_geometric_result_converter.DST` | ثابت |
| `لاديبوج_تورتش_جيوميتريك_نتيجة_كونفيرتير_ID` | `ladybug.torch_geometric_result_converter.ID` | ثابت |
| `لاديبوج_تورتش_جيوميتريك_نتيجة_كونفيرتير_LABEL` | `ladybug.torch_geometric_result_converter.LABEL` | ثابت |
| `لاديبوج_تورتش_جيوميتريك_نتيجة_كونفيرتير_SRC` | `ladybug.torch_geometric_result_converter.SRC` | ثابت |
| `لاديبوج_تورتش_جيوميتريك_نتيجة_كونفيرتير_TYPE_تشيكينج` | `ladybug.torch_geometric_result_converter.TYPE_CHECKING` | ثابت |
| `لاديبوج_داتاباس_TYPE_تشيكينج` | `ladybug.database.TYPE_CHECKING` | ثابت |
| `لاديبوج_كونستانتس_DST` | `ladybug.constants.DST` | ثابت |
| `لاديبوج_كونستانتس_ID` | `ladybug.constants.ID` | ثابت |
| `لاديبوج_كونستانتس_LABEL` | `ladybug.constants.LABEL` | ثابت |
| `لاديبوج_كونستانتس_NODES` | `ladybug.constants.NODES` | ثابت |
| `لاديبوج_كونستانتس_RELS` | `ladybug.constants.RELS` | ثابت |
| `لاديبوج_كونستانتس_SRC` | `ladybug.constants.SRC` | ثابت |
| `لاديبوج_كونيكتيون_TYPE_تشيكينج` | `ladybug.connection.TYPE_CHECKING` | ثابت |
| `لاديبوج_كويري_نتيجة_DST` | `ladybug.query_result.DST` | ثابت |
| `لاديبوج_كويري_نتيجة_ID` | `ladybug.query_result.ID` | ثابت |
| `لاديبوج_كويري_نتيجة_LABEL` | `ladybug.query_result.LABEL` | ثابت |
| `لاديبوج_كويري_نتيجة_NODES` | `ladybug.query_result.NODES` | ثابت |
| `لاديبوج_كويري_نتيجة_RELS` | `ladybug.query_result.RELS` | ثابت |
| `لاديبوج_كويري_نتيجة_SRC` | `ladybug.query_result.SRC` | ثابت |
| `لاديبوج_كويري_نتيجة_TYPE_تشيكينج` | `ladybug.query_result.TYPE_CHECKING` | ثابت |
