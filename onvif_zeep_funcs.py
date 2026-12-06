"""مولّد تلقائياً — مكتبة onvif_zeep لـ APL.

مكتبة onvif للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية onvif، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ONVIF_ZEEP_FUNCS = {
    "ونفيف_كلي_إنشاء_بارسير": "onvif.cli.create_parser",
    "ونفيف_كلي_ثروينج_ارجومينت_بارسير": "onvif.cli.ThrowingArgumentParser",
    "ونفيف_كلي_ثروينج_ارجومينت_بارسير_خطأ": "onvif.cli.ThrowingArgumentParser.error",
    "ونفيف_كلي_خطأ": "onvif.cli.error",
    "ونفيف_كلي_سوكسيس": "onvif.cli.success",
    "ونفيف_كلي_مين": "onvif.cli.main",
    "ونفيف_كلي_ونفيفكلي": "onvif.cli.ONVIFCLI",
    "ونفيف_كلي_ونفيفكلي_إنشاء_كمد_بارسير": "onvif.cli.ONVIFCLI.create_cmd_parser",
    "ونفيف_كلي_ونفيفكلي_دو_EOF": "onvif.cli.ONVIFCLI.do_EOF",
    "ونفيف_كلي_ونفيفكلي_دو_كمد": "onvif.cli.ONVIFCLI.do_cmd",
    "ونفيف_كلي_ونفيفكلي_سيتوب": "onvif.cli.ONVIFCLI.setup",
    "ونفيف_كلي_ونفيفكلي_كومبليت_كمد": "onvif.cli.ONVIFCLI.complete_cmd",
    "ونفيف_كلي_ونفيفكلي_يمبتيلين": "onvif.cli.ONVIFCLI.emptyline",
    "ونفيف_كلينت_ONVIF_سيرفيك": "onvif.client.ONVIFService",
    "ونفيف_كلينت_ONVIF_سيرفيك_إلى_قاموس": "onvif.client.ONVIFService.to_dict",
    "ونفيف_كلينت_ONVIF_سيرفيك_سيرفيك_غلاف": "onvif.client.ONVIFService.service_wrapper",
    "ونفيف_كلينت_ONVIF_سيرفيك_كلون": "onvif.client.ONVIFService.clone",
    "ونفيف_كلينت_ONVIF_كاميرا": "onvif.client.ONVIFCamera",
    "ونفيف_كلينت_ONVIF_كاميرا_إنشاء_اناليتيكس_سيرفيك": "onvif.client.ONVIFCamera.create_analytics_service",
    "ونفيف_كلينت_ONVIF_كاميرا_إنشاء_بتز_سيرفيك": "onvif.client.ONVIFCamera.create_ptz_service",
    "ونفيف_كلينت_ONVIF_كاميرا_إنشاء_بولبوينت_سيرفيك": "onvif.client.ONVIFCamera.create_pullpoint_service",
    "ونفيف_كلينت_ONVIF_كاميرا_إنشاء_ديفيسيمجمت_سيرفيك": "onvif.client.ONVIFCamera.create_devicemgmt_service",
    "ونفيف_كلينت_ONVIF_كاميرا_إنشاء_ديفيسيو_سيرفيك": "onvif.client.ONVIFCamera.create_deviceio_service",
    "ونفيف_كلينت_ONVIF_كاميرا_إنشاء_ريبلي_سيرفيك": "onvif.client.ONVIFCamera.create_replay_service",
    "ونفيف_كلينت_ONVIF_كاميرا_إنشاء_ريسيفير_سيرفيك": "onvif.client.ONVIFCamera.create_receiver_service",
    "ونفيف_كلينت_ONVIF_كاميرا_إنشاء_ريكوردينج_سيرفيك": "onvif.client.ONVIFCamera.create_recording_service",
    "ونفيف_كلينت_ONVIF_كاميرا_إنشاء_سيرتش_سيرفيك": "onvif.client.ONVIFCamera.create_search_service",
    "ونفيف_كلينت_ONVIF_كاميرا_إنشاء_ميديا_سيرفيك": "onvif.client.ONVIFCamera.create_media_service",
    "ونفيف_كلينت_ONVIF_كاميرا_إنشاء_ونفيف_سيرفيك": "onvif.client.ONVIFCamera.create_onvif_service",
    "ونفيف_كلينت_ONVIF_كاميرا_إنشاء_يفينتس_سيرفيك": "onvif.client.ONVIFCamera.create_events_service",
    "ونفيف_كلينت_ONVIF_كاميرا_إنشاء_يماجينج_سيرفيك": "onvif.client.ONVIFCamera.create_imaging_service",
    "ونفيف_كلينت_ONVIF_كاميرا_جلب_ديفينيتيون": "onvif.client.ONVIFCamera.get_definition",
    "ونفيف_كلينت_ONVIF_كاميرا_جلب_سيرفيك": "onvif.client.ONVIFCamera.get_service",
    "ونفيف_كلينت_ONVIF_كاميرا_حدّث_كسادرس": "onvif.client.ONVIFCamera.update_xaddrs",
    "ونفيف_كلينت_ONVIF_كاميرا_حدّث_ورل": "onvif.client.ONVIFCamera.update_url",
    "ونفيف_كلينت_ساف_فونك": "onvif.client.safe_func",
    "ونفيف_كلينت_وسيرنام_ديجيست_توكين_دت_ديف": "onvif.client.UsernameDigestTokenDtDiff",
    "ونفيف_كلينت_وسيرنام_ديجيست_توكين_دت_ديف_ابلي": "onvif.client.UsernameDigestTokenDtDiff.apply",
    "ونفيف_يكسيبتيونس_ONVIF_خطأ": "onvif.exceptions.ONVIFError",
}

ONVIF_ZEEP_CONSTS = {
    "ونفيف_ERR_ONVIF_BUILD": "onvif.ERR_ONVIF_BUILD",
    "ونفيف_ERR_ONVIF_WSDL": "onvif.ERR_ONVIF_WSDL",
    "ونفيف_ERR_ONVIF_بروتوكول": "onvif.ERR_ONVIF_PROTOCOL",
    "ونفيف_ERR_ONVIF_ونكنون": "onvif.ERR_ONVIF_UNKNOWN",
    "ونفيف_كلي_ريميندير": "onvif.cli.REMAINDER",
    "ونفيف_يكسيبتيونس_ERR_ONVIF_BUILD": "onvif.exceptions.ERR_ONVIF_BUILD",
    "ونفيف_يكسيبتيونس_ERR_ONVIF_WSDL": "onvif.exceptions.ERR_ONVIF_WSDL",
    "ونفيف_يكسيبتيونس_ERR_ONVIF_بروتوكول": "onvif.exceptions.ERR_ONVIF_PROTOCOL",
    "ونفيف_يكسيبتيونس_ERR_ONVIF_ونكنون": "onvif.exceptions.ERR_ONVIF_UNKNOWN",
}

IMPORT_MODULES = ['onvif', 'onvif.cli', 'onvif.client', 'onvif.exceptions']
IMPORT_CHECK = r"(?<![\w.])(?:onvif)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ONVIF_ZEEP_HELP = [
    "# onvif_zeep - مكتبة onvif للغة APL",
]

_ONVIF_ZEEP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _onvif_zeep_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ONVIF_ZEEP_CONSTS:
        return ONVIF_ZEEP_CONSTS[word]
    if word in ONVIF_ZEEP_FUNCS:
        return ONVIF_ZEEP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ONVIF_ZEEP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ONVIF_ZEEP_TOKEN.sub(_onvif_zeep_replace, text)
