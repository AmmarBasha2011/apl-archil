"""مولّد تلقائياً — مكتبة archil لـ APL.

مكتبة archil للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية archil، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ARCHIL_FUNCS = {
    "ارتشيل_إنشاء_ابي_مفتاح": "archil.create_api_key",
    "ارتشيل_إنشاء_ديسك": "archil.create_disk",
    "ارتشيل_إنشاء_ساندبوكس": "archil.create_sandbox",
    "ارتشيل_احذف_ابي_مفتاح": "archil.delete_api_key",
    "ارتشيل_جلب_ديسك": "archil.get_disk",
    "ارتشيل_جلب_ساندبوكس": "archil.get_sandbox",
    "ارتشيل_جيت_ويبهوكس_فيريفي_سيجناتور": "archil.git.webhooks.verify_signature",
    "ارتشيل_جيت_ويبهوكس_فيريفي_ويبهوك": "archil.git.webhooks.verify_webhook",
    "ارتشيل_قائمة_ابي_مفاتيح": "archil.list_api_keys",
    "ارتشيل_قائمة_ديسكس": "archil.list_disks",
    "ارتشيل_قائمة_ساندبوكسيس": "archil.list_sandboxes",
    "ارتشيل_كونفيجور": "archil.configure",
    "ارتشيل_وركسباك": "archil.workspace",
    "ارتشيل_يرورس_ارتشيل_S_3_خطأ": "archil.errors.ArchilS3Error",
    "ارتشيل_يرورس_ارتشيل_ابي_خطأ": "archil.errors.ArchilApiError",
    "ارتشيل_يرورس_ارتشيل_خطأ": "archil.errors.ArchilError",
    "ارتشيل_يرورس_بارس_س_3_خطأ": "archil.errors.parse_s3_error",
    "ارتشيل_يرورس_ديسكتوب_نوت_ينستاليد_خطأ": "archil.errors.DesktopNotInstalledError",
    "ارتشيل_يرورس_ساندبوكس_باوس_خطأ": "archil.errors.SandboxPauseError",
    "ارتشيل_يرورس_ساندبوكس_بدء_خطأ": "archil.errors.SandboxStartError",
    "ارتشيل_يرورس_ساندبوكس_ملف_ترانسفير_خطأ": "archil.errors.SandboxFileTransferError",
    "ارتشيل_يرورس_يماج_بويلد_خطأ": "archil.errors.ImageBuildError",
    "ارتشيل_يكسيك": "archil.exec",
}

ARCHIL_CONSTS = {
    "ارتشيل_جيت_TOKEN_ENV": "archil.git.TOKEN_ENV",
    "ارتشيل_جيت_ويبهوكس_EVENT_ID_هيدير": "archil.git.webhooks.EVENT_ID_HEADER",
    "ارتشيل_جيت_ويبهوكس_افتراضي_توليرانك_ثوانٍ": "archil.git.webhooks.DEFAULT_TOLERANCE_SECONDS",
    "ارتشيل_جيت_ويبهوكس_سيجناتور_هيدير": "archil.git.webhooks.SIGNATURE_HEADER",
    "ارتشيل_ديسكتوب_IMAGE": "archil.DESKTOP_IMAGE",
    "ارتشيل_ديسكتوب_MAX_TTL_ثوانٍ": "archil.DESKTOP_MAX_TTL_SECONDS",
    "ارتشيل_ديسكتوب_PORT": "archil.DESKTOP_PORT",
    "ارتشيل_ديسكتوب_VCPUS": "archil.DESKTOP_VCPUS",
    "ارتشيل_ديسكتوب_ميموري_MIB": "archil.DESKTOP_MEMORY_MIB",
}

IMPORT_MODULES = ['archil', 'archil.errors', 'archil.git', 'archil.git.webhooks']
IMPORT_CHECK = r"(?<![\w.])(?:archil)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ARCHIL_HELP = [
    "# archil - مكتبة archil للغة APL",
]

_ARCHIL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _archil_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ARCHIL_CONSTS:
        return ARCHIL_CONSTS[word]
    if word in ARCHIL_FUNCS:
        return ARCHIL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ARCHIL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ARCHIL_TOKEN.sub(_archil_replace, text)
