"""مولّد تلقائياً — مكتبة boto3_extensions لـ APL.

مكتبة boto3_extensions للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية boto3_extensions، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BOTO3_EXTENSIONS_FUNCS = {
    "بوتو_3_يكستينسيونس_ارن_باتش_باتش_إنشاء_ريكويست_باراميتيرس": "boto3_extensions.arn_patch.patch_create_request_parameters",
    "بوتو_3_يكستينسيونس_ارن_باتش_باتش_ريساورك_فاكتوري": "boto3_extensions.arn_patch.patch_resource_factory",
    "بوتو_3_يكستينسيونس_ارن_باتش_باتش_ريساورك_ميتا": "boto3_extensions.arn_patch.patch_resource_meta",
    "بوتو_3_يكستينسيونس_ارن_باتش_باتش_سيرفيك_كونتيكست": "boto3_extensions.arn_patch.patch_service_context",
    "بوتو_3_يكستينسيونس_ارن_باتش_باتش_سيسيون": "boto3_extensions.arn_patch.patch_session",
    "بوتو_3_يكستينسيونس_ارن_باتش_باتشيد_ريساورك_فاكتوري": "boto3_extensions.arn_patch.PatchedResourceFactory",
    "بوتو_3_يكستينسيونس_ارن_باتش_باتشيد_ريساورك_فاكتوري_حمّل_فروم_ديفينيتيون": "boto3_extensions.arn_patch.PatchedResourceFactory.load_from_definition",
    "بوتو_3_يكستينسيونس_ارن_باتش_باتشيد_ريساورك_ميتا": "boto3_extensions.arn_patch.PatchedResourceMeta",
    "بوتو_3_يكستينسيونس_ارن_باتش_بوتو_3": "boto3_extensions.arn_patch_boto3",
    "بوتو_3_يكستينسيونس_ارن_باتش_سيرفيك_كونتيكست": "boto3_extensions.arn_patch.ServiceContext",
    "بوتو_3_يكستينسيونس_جلب_رول_سيسيون": "boto3_extensions.get_role_session",
    "بوتو_3_يكستينسيونس_ذاكرة_مؤقتة": "boto3_extensions.Cache",
    "بوتو_3_يكستينسيونس_ذاكرة_مؤقتة_جلب": "boto3_extensions.Cache.get",
    "بوتو_3_يكستينسيونس_ذاكرة_مؤقتة_ضبط": "boto3_extensions.Cache.set",
    "بوتو_3_يكستينسيونس_كونيكتيون_ماناجير": "boto3_extensions.ConnectionManager",
    "بوتو_3_يكستينسيونس_كونيكتيون_ماناجير_جلب_سيسيون": "boto3_extensions.ConnectionManager.get_session",
    "بوتو_3_يكستينسيونس_يكسيبتيونس_ينفاليد_رول_ارن_استثناء": "boto3_extensions.exceptions.InvalidRoleArnException",
}

BOTO3_EXTENSIONS_CONSTS = {
}

IMPORT_MODULES = ['boto3_extensions', 'boto3_extensions.arn_patch', 'boto3_extensions.exceptions']
IMPORT_CHECK = r"(?<![\w.])(?:boto3_extensions)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BOTO3_EXTENSIONS_HELP = [
    "# boto3_extensions - مكتبة boto3_extensions للغة APL",
]

_BOTO3_EXTENSIONS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _boto3_extensions_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BOTO3_EXTENSIONS_CONSTS:
        return BOTO3_EXTENSIONS_CONSTS[word]
    if word in BOTO3_EXTENSIONS_FUNCS:
        return BOTO3_EXTENSIONS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BOTO3_EXTENSIONS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BOTO3_EXTENSIONS_TOKEN.sub(_boto3_extensions_replace, text)
