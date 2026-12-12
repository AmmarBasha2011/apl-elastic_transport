"""مولّد تلقائياً — مكتبة elastic_transport لـ APL.

مكتبة elastic_transport للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية elastic_transport، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ELASTIC_TRANSPORT_FUNCS = {
    "يلاستيك_ترانسبورت_أساس_اسينك_نود": "elastic_transport.BaseAsyncNode",
    "يلاستيك_ترانسبورت_أساس_اسينك_نود_أغلق": "elastic_transport.BaseAsyncNode.close",
    "يلاستيك_ترانسبورت_أساس_اسينك_نود_بيرفورم_ريكويست": "elastic_transport.BaseAsyncNode.perform_request",
    "يلاستيك_ترانسبورت_أساس_نود": "elastic_transport.BaseNode",
    "يلاستيك_ترانسبورت_أساس_نود_أغلق": "elastic_transport.BaseNode.close",
    "يلاستيك_ترانسبورت_أساس_نود_بيرفورم_ريكويست": "elastic_transport.BaseNode.perform_request",
    "يلاستيك_ترانسبورت_ابي_خطأ": "elastic_transport.ApiError",
    "يلاستيك_ترانسبورت_ابي_ريسبونس": "elastic_transport.ApiResponse",
    "يلاستيك_ترانسبورت_ابي_ريسبونس_ميتا": "elastic_transport.ApiResponseMeta",
    "يلاستيك_ترانسبورت_اسينك_ترانسبورت": "elastic_transport.AsyncTransport",
    "يلاستيك_ترانسبورت_اسينك_ترانسبورت_أغلق": "elastic_transport.AsyncTransport.close",
    "يلاستيك_ترانسبورت_اسينك_ترانسبورت_بيرفورم_ريكويست": "elastic_transport.AsyncTransport.perform_request",
    "يلاستيك_ترانسبورت_اسينك_ترانسبورت_سنيف": "elastic_transport.AsyncTransport.sniff",
    "يلاستيك_ترانسبورت_افتح_تيليميتري_سبان": "elastic_transport.OpenTelemetrySpan",
    "يلاستيك_ترانسبورت_افتح_تيليميتري_سبان_ضبط_دب_ريسبونس": "elastic_transport.OpenTelemetrySpan.set_db_response",
    "يلاستيك_ترانسبورت_افتح_تيليميتري_سبان_ضبط_دب_ستاتيمينت": "elastic_transport.OpenTelemetrySpan.set_db_statement",
    "يلاستيك_ترانسبورت_افتح_تيليميتري_سبان_ضبط_نود_ميتاداتا": "elastic_transport.OpenTelemetrySpan.set_node_metadata",
    "يلاستيك_ترانسبورت_افتح_تيليميتري_سبان_ضبط_يلاستيك_كلاود_ميتاداتا": "elastic_transport.OpenTelemetrySpan.set_elastic_cloud_metadata",
    "يلاستيك_ترانسبورت_بيناري_ابي_ريسبونس": "elastic_transport.BinaryApiResponse",
    "يلاستيك_ترانسبورت_ترانسبورت": "elastic_transport.Transport",
    "يلاستيك_ترانسبورت_ترانسبورت_أغلق": "elastic_transport.Transport.close",
    "يلاستيك_ترانسبورت_ترانسبورت_ابي_ريسبونس": "elastic_transport.TransportApiResponse",
    "يلاستيك_ترانسبورت_ترانسبورت_بيرفورم_ريكويست": "elastic_transport.Transport.perform_request",
    "يلاستيك_ترانسبورت_ترانسبورت_خطأ": "elastic_transport.TransportError",
    "يلاستيك_ترانسبورت_ترانسبورت_سنيف": "elastic_transport.Transport.sniff",
    "يلاستيك_ترانسبورت_ترانسبورت_وارنينج": "elastic_transport.TransportWarning",
    "يلاستيك_ترانسبورت_تلس_خطأ": "elastic_transport.TlsError",
    "يلاستيك_ترانسبورت_جسون_سيرياليزير": "elastic_transport.JsonSerializer",
    "يلاستيك_ترانسبورت_جسون_سيرياليزير_افتراضي": "elastic_transport.JsonSerializer.default",
    "يلاستيك_ترانسبورت_جسون_سيرياليزير_جسون_دومبس": "elastic_transport.JsonSerializer.json_dumps",
    "يلاستيك_ترانسبورت_جسون_سيرياليزير_جسون_لودس": "elastic_transport.JsonSerializer.json_loads",
    "يلاستيك_ترانسبورت_جسون_سيرياليزير_دومبس": "elastic_transport.JsonSerializer.dumps",
    "يلاستيك_ترانسبورت_جسون_سيرياليزير_لودس": "elastic_transport.JsonSerializer.loads",
    "يلاستيك_ترانسبورت_ديبوج_تسجيل": "elastic_transport.debug_logging",
    "يلاستيك_ترانسبورت_رأس_ابي_ريسبونس": "elastic_transport.HeadApiResponse",
    "يلاستيك_ترانسبورت_راوند_روبين_سيليكتور": "elastic_transport.RoundRobinSelector",
    "يلاستيك_ترانسبورت_راوند_روبين_سيليكتور_سيليكت": "elastic_transport.RoundRobinSelector.select",
    "يلاستيك_ترانسبورت_ريكويستس_هتب_نود": "elastic_transport.RequestsHttpNode",
    "يلاستيك_ترانسبورت_ريكويستس_هتب_نود_أغلق": "elastic_transport.RequestsHttpNode.close",
    "يلاستيك_ترانسبورت_ريكويستس_هتب_نود_بيرفورم_ريكويست": "elastic_transport.RequestsHttpNode.perform_request",
    "يلاستيك_ترانسبورت_سنيف_خيارات": "elastic_transport.SniffOptions",
    "يلاستيك_ترانسبورت_سنيفينج_خطأ": "elastic_transport.SniffingError",
    "يلاستيك_ترانسبورت_سيرياليزاتيون_خطأ": "elastic_transport.SerializationError",
    "يلاستيك_ترانسبورت_سيرياليزير": "elastic_transport.Serializer",
    "يلاستيك_ترانسبورت_سيرياليزير_دومبس": "elastic_transport.Serializer.dumps",
    "يلاستيك_ترانسبورت_سيرياليزير_كوليكتيون": "elastic_transport.SerializerCollection",
    "يلاستيك_ترانسبورت_سيرياليزير_كوليكتيون_جلب_سيرياليزير": "elastic_transport.SerializerCollection.get_serializer",
    "يلاستيك_ترانسبورت_سيرياليزير_كوليكتيون_دومبس": "elastic_transport.SerializerCollection.dumps",
    "يلاستيك_ترانسبورت_سيرياليزير_كوليكتيون_لودس": "elastic_transport.SerializerCollection.loads",
    "يلاستيك_ترانسبورت_سيرياليزير_لودس": "elastic_transport.Serializer.loads",
    "يلاستيك_ترانسبورت_سيكوريتي_وارنينج": "elastic_transport.SecurityWarning",
    "يلاستيك_ترانسبورت_عشوائي_سيليكتور": "elastic_transport.RandomSelector",
    "يلاستيك_ترانسبورت_عشوائي_سيليكتور_سيليكت": "elastic_transport.RandomSelector.select",
    "يلاستيك_ترانسبورت_قائمة_ابي_ريسبونس": "elastic_transport.ListApiResponse",
    "يلاستيك_ترانسبورت_كلينت_وتيلس_إلى_بايتات": "elastic_transport.client_utils.to_bytes",
    "يلاستيك_ترانسبورت_كلينت_وتيلس_إلى_نص": "elastic_transport.client_utils.to_str",
    "يلاستيك_ترانسبورت_كلينت_وتيلس_إنشاء_وسير_اجينت": "elastic_transport.client_utils.create_user_agent",
    "يلاستيك_ترانسبورت_كلينت_وتيلس_افتراضي_نوع": "elastic_transport.client_utils.DefaultType",
    "يلاستيك_ترانسبورت_كلينت_وتيلس_بارس_كلاود_يد": "elastic_transport.client_utils.parse_cloud_id",
    "يلاستيك_ترانسبورت_كلينت_وتيلس_باسيك_اوث_إلى_هيدير": "elastic_transport.client_utils.basic_auth_to_header",
    "يلاستيك_ترانسبورت_كلينت_وتيلس_بيرسينت_ينكود": "elastic_transport.client_utils.percent_encode",
    "يلاستيك_ترانسبورت_كلينت_وتيلس_ريسولف_افتراضي": "elastic_transport.client_utils.resolve_default",
    "يلاستيك_ترانسبورت_كلينت_وتيلس_كلاود_يد": "elastic_transport.client_utils.CloudId",
    "يلاستيك_ترانسبورت_كلينت_وتيلس_كلينت_ميتا_فيرسيون": "elastic_transport.client_utils.client_meta_version",
    "يلاستيك_ترانسبورت_كلينت_وتيلس_ورل_إلى_نود_إعداد": "elastic_transport.client_utils.url_to_node_config",
    "يلاستيك_ترانسبورت_كونيكتيون_خطأ": "elastic_transport.ConnectionError",
    "يلاستيك_ترانسبورت_كونيكتيون_مهلة": "elastic_transport.ConnectionTimeout",
    "يلاستيك_ترانسبورت_ندجسون_سيرياليزير": "elastic_transport.NdjsonSerializer",
    "يلاستيك_ترانسبورت_ندجسون_سيرياليزير_دومبس": "elastic_transport.NdjsonSerializer.dumps",
    "يلاستيك_ترانسبورت_ندجسون_سيرياليزير_لودس": "elastic_transport.NdjsonSerializer.loads",
    "يلاستيك_ترانسبورت_نص_ابي_ريسبونس": "elastic_transport.TextApiResponse",
    "يلاستيك_ترانسبورت_نص_سيرياليزير": "elastic_transport.TextSerializer",
    "يلاستيك_ترانسبورت_نص_سيرياليزير_دومبس": "elastic_transport.TextSerializer.dumps",
    "يلاستيك_ترانسبورت_نص_سيرياليزير_لودس": "elastic_transport.TextSerializer.loads",
    "يلاستيك_ترانسبورت_نود_إعداد": "elastic_transport.NodeConfig",
    "يلاستيك_ترانسبورت_نود_إعداد_ريبلاك": "elastic_transport.NodeConfig.replace",
    "يلاستيك_ترانسبورت_نود_بول": "elastic_transport.NodePool",
    "يلاستيك_ترانسبورت_نود_بول_أضف": "elastic_transport.NodePool.add",
    "يلاستيك_ترانسبورت_نود_بول_احذف": "elastic_transport.NodePool.remove",
    "يلاستيك_ترانسبورت_نود_بول_جلب": "elastic_transport.NodePool.get",
    "يلاستيك_ترانسبورت_نود_بول_ريسوريكت": "elastic_transport.NodePool.resurrect",
    "يلاستيك_ترانسبورت_نود_بول_كل": "elastic_transport.NodePool.all",
    "يلاستيك_ترانسبورت_نود_بول_مارك_ديد": "elastic_transport.NodePool.mark_dead",
    "يلاستيك_ترانسبورت_نود_بول_مارك_ليف": "elastic_transport.NodePool.mark_live",
    "يلاستيك_ترانسبورت_نود_سيليكتور": "elastic_transport.NodeSelector",
    "يلاستيك_ترانسبورت_نود_سيليكتور_سيليكت": "elastic_transport.NodeSelector.select",
    "يلاستيك_ترانسبورت_هتب_هيديرس": "elastic_transport.HttpHeaders",
    "يلاستيك_ترانسبورت_هتب_هيديرس_انسخ": "elastic_transport.HttpHeaders.copy",
    "يلاستيك_ترانسبورت_هتب_هيديرس_جلب": "elastic_transport.HttpHeaders.get",
    "يلاستيك_ترانسبورت_هتب_هيديرس_عناصر": "elastic_transport.HttpHeaders.items",
    "يلاستيك_ترانسبورت_هتب_هيديرس_فريز": "elastic_transport.HttpHeaders.freeze",
    "يلاستيك_ترانسبورت_هتب_هيديرس_قيم": "elastic_transport.HttpHeaders.values",
    "يلاستيك_ترانسبورت_هتب_هيديرس_مفاتيح": "elastic_transport.HttpHeaders.keys",
    "يلاستيك_ترانسبورت_هتبكس_اسينك_هتب_نود": "elastic_transport.HttpxAsyncHttpNode",
    "يلاستيك_ترانسبورت_هتبكس_اسينك_هتب_نود_أغلق": "elastic_transport.HttpxAsyncHttpNode.close",
    "يلاستيك_ترانسبورت_هتبكس_اسينك_هتب_نود_بيرفورم_ريكويست": "elastic_transport.HttpxAsyncHttpNode.perform_request",
    "يلاستيك_ترانسبورت_هتبكس_هتب_نود": "elastic_transport.HttpxHttpNode",
    "يلاستيك_ترانسبورت_هتبكس_هتب_نود_أغلق": "elastic_transport.HttpxHttpNode.close",
    "يلاستيك_ترانسبورت_هتبكس_هتب_نود_بيرفورم_ريكويست": "elastic_transport.HttpxHttpNode.perform_request",
    "يلاستيك_ترانسبورت_وبجيكت_ابي_ريسبونس": "elastic_transport.ObjectApiResponse",
    "يلاستيك_ترانسبورت_ورليب_3_هتب_نود": "elastic_transport.Urllib3HttpNode",
    "يلاستيك_ترانسبورت_ورليب_3_هتب_نود_أغلق": "elastic_transport.Urllib3HttpNode.close",
    "يلاستيك_ترانسبورت_ورليب_3_هتب_نود_بيرفورم_ريكويست": "elastic_transport.Urllib3HttpNode.perform_request",
    "يلاستيك_ترانسبورت_يوهتب_هتب_نود": "elastic_transport.AiohttpHttpNode",
    "يلاستيك_ترانسبورت_يوهتب_هتب_نود_أغلق": "elastic_transport.AiohttpHttpNode.close",
    "يلاستيك_ترانسبورت_يوهتب_هتب_نود_بيرفورم_ريكويست": "elastic_transport.AiohttpHttpNode.perform_request",
}

ELASTIC_TRANSPORT_CONSTS = {
}

IMPORT_MODULES = ['elastic_transport', 'elastic_transport.client_utils']
IMPORT_CHECK = r"(?<![\w.])(?:elastic_transport)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ELASTIC_TRANSPORT_HELP = [
    "# elastic_transport - مكتبة elastic_transport للغة APL",
]

_ELASTIC_TRANSPORT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _elastic_transport_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ELASTIC_TRANSPORT_CONSTS:
        return ELASTIC_TRANSPORT_CONSTS[word]
    if word in ELASTIC_TRANSPORT_FUNCS:
        return ELASTIC_TRANSPORT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ELASTIC_TRANSPORT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ELASTIC_TRANSPORT_TOKEN.sub(_elastic_transport_replace, text)
