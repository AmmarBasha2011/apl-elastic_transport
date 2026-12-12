# مكتبة elastic_transport للغة APL

مكتبة elastic_transport للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `elastic_transport`.

## التثبيت

```
عمار مكتبة تحميل elastic_transport
```

أو من داخل مشروعك:

```apl
استورد elastic_transport
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `elastic_transport`، فلازم تكون متسطبة:

```
pip install elastic-transport
```

## الكلمات اللي بتضيفها

**106 عنصراً عربياً** (الدوال: 106، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يلاستيك_ترانسبورت_أساس_اسينك_نود` | `elastic_transport.BaseAsyncNode` | دالة |
| `يلاستيك_ترانسبورت_أساس_اسينك_نود_أغلق` | `elastic_transport.BaseAsyncNode.close` | دالة |
| `يلاستيك_ترانسبورت_أساس_اسينك_نود_بيرفورم_ريكويست` | `elastic_transport.BaseAsyncNode.perform_request` | دالة |
| `يلاستيك_ترانسبورت_أساس_نود` | `elastic_transport.BaseNode` | دالة |
| `يلاستيك_ترانسبورت_أساس_نود_أغلق` | `elastic_transport.BaseNode.close` | دالة |
| `يلاستيك_ترانسبورت_أساس_نود_بيرفورم_ريكويست` | `elastic_transport.BaseNode.perform_request` | دالة |
| `يلاستيك_ترانسبورت_ابي_خطأ` | `elastic_transport.ApiError` | دالة |
| `يلاستيك_ترانسبورت_ابي_ريسبونس` | `elastic_transport.ApiResponse` | دالة |
| `يلاستيك_ترانسبورت_ابي_ريسبونس_ميتا` | `elastic_transport.ApiResponseMeta` | دالة |
| `يلاستيك_ترانسبورت_اسينك_ترانسبورت` | `elastic_transport.AsyncTransport` | دالة |
| `يلاستيك_ترانسبورت_اسينك_ترانسبورت_أغلق` | `elastic_transport.AsyncTransport.close` | دالة |
| `يلاستيك_ترانسبورت_اسينك_ترانسبورت_بيرفورم_ريكويست` | `elastic_transport.AsyncTransport.perform_request` | دالة |
| `يلاستيك_ترانسبورت_اسينك_ترانسبورت_سنيف` | `elastic_transport.AsyncTransport.sniff` | دالة |
| `يلاستيك_ترانسبورت_افتح_تيليميتري_سبان` | `elastic_transport.OpenTelemetrySpan` | دالة |
| `يلاستيك_ترانسبورت_افتح_تيليميتري_سبان_ضبط_دب_ريسبونس` | `elastic_transport.OpenTelemetrySpan.set_db_response` | دالة |
| `يلاستيك_ترانسبورت_افتح_تيليميتري_سبان_ضبط_دب_ستاتيمينت` | `elastic_transport.OpenTelemetrySpan.set_db_statement` | دالة |
| `يلاستيك_ترانسبورت_افتح_تيليميتري_سبان_ضبط_نود_ميتاداتا` | `elastic_transport.OpenTelemetrySpan.set_node_metadata` | دالة |
| `يلاستيك_ترانسبورت_افتح_تيليميتري_سبان_ضبط_يلاستيك_كلاود_ميتاداتا` | `elastic_transport.OpenTelemetrySpan.set_elastic_cloud_metadata` | دالة |
| `يلاستيك_ترانسبورت_بيناري_ابي_ريسبونس` | `elastic_transport.BinaryApiResponse` | دالة |
| `يلاستيك_ترانسبورت_ترانسبورت` | `elastic_transport.Transport` | دالة |
| `يلاستيك_ترانسبورت_ترانسبورت_أغلق` | `elastic_transport.Transport.close` | دالة |
| `يلاستيك_ترانسبورت_ترانسبورت_ابي_ريسبونس` | `elastic_transport.TransportApiResponse` | دالة |
| `يلاستيك_ترانسبورت_ترانسبورت_بيرفورم_ريكويست` | `elastic_transport.Transport.perform_request` | دالة |
| `يلاستيك_ترانسبورت_ترانسبورت_خطأ` | `elastic_transport.TransportError` | دالة |
| `يلاستيك_ترانسبورت_ترانسبورت_سنيف` | `elastic_transport.Transport.sniff` | دالة |
| `يلاستيك_ترانسبورت_ترانسبورت_وارنينج` | `elastic_transport.TransportWarning` | دالة |
| `يلاستيك_ترانسبورت_تلس_خطأ` | `elastic_transport.TlsError` | دالة |
| `يلاستيك_ترانسبورت_جسون_سيرياليزير` | `elastic_transport.JsonSerializer` | دالة |
| `يلاستيك_ترانسبورت_جسون_سيرياليزير_افتراضي` | `elastic_transport.JsonSerializer.default` | دالة |
| `يلاستيك_ترانسبورت_جسون_سيرياليزير_جسون_دومبس` | `elastic_transport.JsonSerializer.json_dumps` | دالة |
| `يلاستيك_ترانسبورت_جسون_سيرياليزير_جسون_لودس` | `elastic_transport.JsonSerializer.json_loads` | دالة |
| `يلاستيك_ترانسبورت_جسون_سيرياليزير_دومبس` | `elastic_transport.JsonSerializer.dumps` | دالة |
| `يلاستيك_ترانسبورت_جسون_سيرياليزير_لودس` | `elastic_transport.JsonSerializer.loads` | دالة |
| `يلاستيك_ترانسبورت_ديبوج_تسجيل` | `elastic_transport.debug_logging` | دالة |
| `يلاستيك_ترانسبورت_رأس_ابي_ريسبونس` | `elastic_transport.HeadApiResponse` | دالة |
| `يلاستيك_ترانسبورت_راوند_روبين_سيليكتور` | `elastic_transport.RoundRobinSelector` | دالة |
| `يلاستيك_ترانسبورت_راوند_روبين_سيليكتور_سيليكت` | `elastic_transport.RoundRobinSelector.select` | دالة |
| `يلاستيك_ترانسبورت_ريكويستس_هتب_نود` | `elastic_transport.RequestsHttpNode` | دالة |
| `يلاستيك_ترانسبورت_ريكويستس_هتب_نود_أغلق` | `elastic_transport.RequestsHttpNode.close` | دالة |
| `يلاستيك_ترانسبورت_ريكويستس_هتب_نود_بيرفورم_ريكويست` | `elastic_transport.RequestsHttpNode.perform_request` | دالة |
| `يلاستيك_ترانسبورت_سنيف_خيارات` | `elastic_transport.SniffOptions` | دالة |
| `يلاستيك_ترانسبورت_سنيفينج_خطأ` | `elastic_transport.SniffingError` | دالة |
| `يلاستيك_ترانسبورت_سيرياليزاتيون_خطأ` | `elastic_transport.SerializationError` | دالة |
| `يلاستيك_ترانسبورت_سيرياليزير` | `elastic_transport.Serializer` | دالة |
| `يلاستيك_ترانسبورت_سيرياليزير_دومبس` | `elastic_transport.Serializer.dumps` | دالة |
| `يلاستيك_ترانسبورت_سيرياليزير_كوليكتيون` | `elastic_transport.SerializerCollection` | دالة |
| `يلاستيك_ترانسبورت_سيرياليزير_كوليكتيون_جلب_سيرياليزير` | `elastic_transport.SerializerCollection.get_serializer` | دالة |
| `يلاستيك_ترانسبورت_سيرياليزير_كوليكتيون_دومبس` | `elastic_transport.SerializerCollection.dumps` | دالة |
| `يلاستيك_ترانسبورت_سيرياليزير_كوليكتيون_لودس` | `elastic_transport.SerializerCollection.loads` | دالة |
| `يلاستيك_ترانسبورت_سيرياليزير_لودس` | `elastic_transport.Serializer.loads` | دالة |
| `يلاستيك_ترانسبورت_سيكوريتي_وارنينج` | `elastic_transport.SecurityWarning` | دالة |
| `يلاستيك_ترانسبورت_عشوائي_سيليكتور` | `elastic_transport.RandomSelector` | دالة |
| `يلاستيك_ترانسبورت_عشوائي_سيليكتور_سيليكت` | `elastic_transport.RandomSelector.select` | دالة |
| `يلاستيك_ترانسبورت_قائمة_ابي_ريسبونس` | `elastic_transport.ListApiResponse` | دالة |
| `يلاستيك_ترانسبورت_كلينت_وتيلس_إلى_بايتات` | `elastic_transport.client_utils.to_bytes` | دالة |
| `يلاستيك_ترانسبورت_كلينت_وتيلس_إلى_نص` | `elastic_transport.client_utils.to_str` | دالة |
| `يلاستيك_ترانسبورت_كلينت_وتيلس_إنشاء_وسير_اجينت` | `elastic_transport.client_utils.create_user_agent` | دالة |
| `يلاستيك_ترانسبورت_كلينت_وتيلس_افتراضي_نوع` | `elastic_transport.client_utils.DefaultType` | دالة |
| `يلاستيك_ترانسبورت_كلينت_وتيلس_بارس_كلاود_يد` | `elastic_transport.client_utils.parse_cloud_id` | دالة |
| `يلاستيك_ترانسبورت_كلينت_وتيلس_باسيك_اوث_إلى_هيدير` | `elastic_transport.client_utils.basic_auth_to_header` | دالة |
| `يلاستيك_ترانسبورت_كلينت_وتيلس_بيرسينت_ينكود` | `elastic_transport.client_utils.percent_encode` | دالة |
| `يلاستيك_ترانسبورت_كلينت_وتيلس_ريسولف_افتراضي` | `elastic_transport.client_utils.resolve_default` | دالة |
| `يلاستيك_ترانسبورت_كلينت_وتيلس_كلاود_يد` | `elastic_transport.client_utils.CloudId` | دالة |
| `يلاستيك_ترانسبورت_كلينت_وتيلس_كلينت_ميتا_فيرسيون` | `elastic_transport.client_utils.client_meta_version` | دالة |
| `يلاستيك_ترانسبورت_كلينت_وتيلس_ورل_إلى_نود_إعداد` | `elastic_transport.client_utils.url_to_node_config` | دالة |
| `يلاستيك_ترانسبورت_كونيكتيون_خطأ` | `elastic_transport.ConnectionError` | دالة |
| `يلاستيك_ترانسبورت_كونيكتيون_مهلة` | `elastic_transport.ConnectionTimeout` | دالة |
| `يلاستيك_ترانسبورت_ندجسون_سيرياليزير` | `elastic_transport.NdjsonSerializer` | دالة |
| `يلاستيك_ترانسبورت_ندجسون_سيرياليزير_دومبس` | `elastic_transport.NdjsonSerializer.dumps` | دالة |
| `يلاستيك_ترانسبورت_ندجسون_سيرياليزير_لودس` | `elastic_transport.NdjsonSerializer.loads` | دالة |
| `يلاستيك_ترانسبورت_نص_ابي_ريسبونس` | `elastic_transport.TextApiResponse` | دالة |
| `يلاستيك_ترانسبورت_نص_سيرياليزير` | `elastic_transport.TextSerializer` | دالة |
| `يلاستيك_ترانسبورت_نص_سيرياليزير_دومبس` | `elastic_transport.TextSerializer.dumps` | دالة |
| `يلاستيك_ترانسبورت_نص_سيرياليزير_لودس` | `elastic_transport.TextSerializer.loads` | دالة |
| `يلاستيك_ترانسبورت_نود_إعداد` | `elastic_transport.NodeConfig` | دالة |
| `يلاستيك_ترانسبورت_نود_إعداد_ريبلاك` | `elastic_transport.NodeConfig.replace` | دالة |
| `يلاستيك_ترانسبورت_نود_بول` | `elastic_transport.NodePool` | دالة |
| `يلاستيك_ترانسبورت_نود_بول_أضف` | `elastic_transport.NodePool.add` | دالة |
| `يلاستيك_ترانسبورت_نود_بول_احذف` | `elastic_transport.NodePool.remove` | دالة |
| `يلاستيك_ترانسبورت_نود_بول_جلب` | `elastic_transport.NodePool.get` | دالة |
| `يلاستيك_ترانسبورت_نود_بول_ريسوريكت` | `elastic_transport.NodePool.resurrect` | دالة |
| `يلاستيك_ترانسبورت_نود_بول_كل` | `elastic_transport.NodePool.all` | دالة |
| `يلاستيك_ترانسبورت_نود_بول_مارك_ديد` | `elastic_transport.NodePool.mark_dead` | دالة |
| `يلاستيك_ترانسبورت_نود_بول_مارك_ليف` | `elastic_transport.NodePool.mark_live` | دالة |
| `يلاستيك_ترانسبورت_نود_سيليكتور` | `elastic_transport.NodeSelector` | دالة |
| `يلاستيك_ترانسبورت_نود_سيليكتور_سيليكت` | `elastic_transport.NodeSelector.select` | دالة |
| `يلاستيك_ترانسبورت_هتب_هيديرس` | `elastic_transport.HttpHeaders` | دالة |
| `يلاستيك_ترانسبورت_هتب_هيديرس_انسخ` | `elastic_transport.HttpHeaders.copy` | دالة |
| `يلاستيك_ترانسبورت_هتب_هيديرس_جلب` | `elastic_transport.HttpHeaders.get` | دالة |
| `يلاستيك_ترانسبورت_هتب_هيديرس_عناصر` | `elastic_transport.HttpHeaders.items` | دالة |
| `يلاستيك_ترانسبورت_هتب_هيديرس_فريز` | `elastic_transport.HttpHeaders.freeze` | دالة |
| `يلاستيك_ترانسبورت_هتب_هيديرس_قيم` | `elastic_transport.HttpHeaders.values` | دالة |
| `يلاستيك_ترانسبورت_هتب_هيديرس_مفاتيح` | `elastic_transport.HttpHeaders.keys` | دالة |
| `يلاستيك_ترانسبورت_هتبكس_اسينك_هتب_نود` | `elastic_transport.HttpxAsyncHttpNode` | دالة |
| `يلاستيك_ترانسبورت_هتبكس_اسينك_هتب_نود_أغلق` | `elastic_transport.HttpxAsyncHttpNode.close` | دالة |
| `يلاستيك_ترانسبورت_هتبكس_اسينك_هتب_نود_بيرفورم_ريكويست` | `elastic_transport.HttpxAsyncHttpNode.perform_request` | دالة |
| `يلاستيك_ترانسبورت_هتبكس_هتب_نود` | `elastic_transport.HttpxHttpNode` | دالة |
| `يلاستيك_ترانسبورت_هتبكس_هتب_نود_أغلق` | `elastic_transport.HttpxHttpNode.close` | دالة |
| `يلاستيك_ترانسبورت_هتبكس_هتب_نود_بيرفورم_ريكويست` | `elastic_transport.HttpxHttpNode.perform_request` | دالة |
| `يلاستيك_ترانسبورت_وبجيكت_ابي_ريسبونس` | `elastic_transport.ObjectApiResponse` | دالة |
| `يلاستيك_ترانسبورت_ورليب_3_هتب_نود` | `elastic_transport.Urllib3HttpNode` | دالة |
| `يلاستيك_ترانسبورت_ورليب_3_هتب_نود_أغلق` | `elastic_transport.Urllib3HttpNode.close` | دالة |
| `يلاستيك_ترانسبورت_ورليب_3_هتب_نود_بيرفورم_ريكويست` | `elastic_transport.Urllib3HttpNode.perform_request` | دالة |
| `يلاستيك_ترانسبورت_يوهتب_هتب_نود` | `elastic_transport.AiohttpHttpNode` | دالة |
| `يلاستيك_ترانسبورت_يوهتب_هتب_نود_أغلق` | `elastic_transport.AiohttpHttpNode.close` | دالة |
| `يلاستيك_ترانسبورت_يوهتب_هتب_نود_بيرفورم_ريكويست` | `elastic_transport.AiohttpHttpNode.perform_request` | دالة |
