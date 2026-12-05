# مكتبة archil للغة APL

مكتبة archil للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `archil`.

## التثبيت

```
عمار مكتبة تحميل archil
```

أو من داخل مشروعك:

```apl
استورد archil
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `archil`، فلازم تكون متسطبة:

```
pip install archil
```

## الكلمات اللي بتضيفها

**32 عنصراً عربياً** (الدوال: 23، الثوابت: 9).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ارتشيل_إنشاء_ابي_مفتاح` | `archil.create_api_key` | دالة |
| `ارتشيل_إنشاء_ديسك` | `archil.create_disk` | دالة |
| `ارتشيل_إنشاء_ساندبوكس` | `archil.create_sandbox` | دالة |
| `ارتشيل_احذف_ابي_مفتاح` | `archil.delete_api_key` | دالة |
| `ارتشيل_جلب_ديسك` | `archil.get_disk` | دالة |
| `ارتشيل_جلب_ساندبوكس` | `archil.get_sandbox` | دالة |
| `ارتشيل_جيت_ويبهوكس_فيريفي_سيجناتور` | `archil.git.webhooks.verify_signature` | دالة |
| `ارتشيل_جيت_ويبهوكس_فيريفي_ويبهوك` | `archil.git.webhooks.verify_webhook` | دالة |
| `ارتشيل_قائمة_ابي_مفاتيح` | `archil.list_api_keys` | دالة |
| `ارتشيل_قائمة_ديسكس` | `archil.list_disks` | دالة |
| `ارتشيل_قائمة_ساندبوكسيس` | `archil.list_sandboxes` | دالة |
| `ارتشيل_كونفيجور` | `archil.configure` | دالة |
| `ارتشيل_وركسباك` | `archil.workspace` | دالة |
| `ارتشيل_يرورس_ارتشيل_S_3_خطأ` | `archil.errors.ArchilS3Error` | دالة |
| `ارتشيل_يرورس_ارتشيل_ابي_خطأ` | `archil.errors.ArchilApiError` | دالة |
| `ارتشيل_يرورس_ارتشيل_خطأ` | `archil.errors.ArchilError` | دالة |
| `ارتشيل_يرورس_بارس_س_3_خطأ` | `archil.errors.parse_s3_error` | دالة |
| `ارتشيل_يرورس_ديسكتوب_نوت_ينستاليد_خطأ` | `archil.errors.DesktopNotInstalledError` | دالة |
| `ارتشيل_يرورس_ساندبوكس_باوس_خطأ` | `archil.errors.SandboxPauseError` | دالة |
| `ارتشيل_يرورس_ساندبوكس_بدء_خطأ` | `archil.errors.SandboxStartError` | دالة |
| `ارتشيل_يرورس_ساندبوكس_ملف_ترانسفير_خطأ` | `archil.errors.SandboxFileTransferError` | دالة |
| `ارتشيل_يرورس_يماج_بويلد_خطأ` | `archil.errors.ImageBuildError` | دالة |
| `ارتشيل_يكسيك` | `archil.exec` | دالة |
| `ارتشيل_جيت_TOKEN_ENV` | `archil.git.TOKEN_ENV` | ثابت |
| `ارتشيل_جيت_ويبهوكس_EVENT_ID_هيدير` | `archil.git.webhooks.EVENT_ID_HEADER` | ثابت |
| `ارتشيل_جيت_ويبهوكس_افتراضي_توليرانك_ثوانٍ` | `archil.git.webhooks.DEFAULT_TOLERANCE_SECONDS` | ثابت |
| `ارتشيل_جيت_ويبهوكس_سيجناتور_هيدير` | `archil.git.webhooks.SIGNATURE_HEADER` | ثابت |
| `ارتشيل_ديسكتوب_IMAGE` | `archil.DESKTOP_IMAGE` | ثابت |
| `ارتشيل_ديسكتوب_MAX_TTL_ثوانٍ` | `archil.DESKTOP_MAX_TTL_SECONDS` | ثابت |
| `ارتشيل_ديسكتوب_PORT` | `archil.DESKTOP_PORT` | ثابت |
| `ارتشيل_ديسكتوب_VCPUS` | `archil.DESKTOP_VCPUS` | ثابت |
| `ارتشيل_ديسكتوب_ميموري_MIB` | `archil.DESKTOP_MEMORY_MIB` | ثابت |
