# مكتبة onvif_zeep للغة APL

مكتبة onvif للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `onvif`.

## التثبيت

```
عمار مكتبة تحميل onvif_zeep
```

أو من داخل مشروعك:

```apl
استورد onvif
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `onvif`، فلازم تكون متسطبة:

```
pip install onvif_zeep
```

## الكلمات اللي بتضيفها

**48 عنصراً عربياً** (الدوال: 39، الثوابت: 9).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ونفيف_كلي_إنشاء_بارسير` | `onvif.cli.create_parser` | دالة |
| `ونفيف_كلي_ثروينج_ارجومينت_بارسير` | `onvif.cli.ThrowingArgumentParser` | دالة |
| `ونفيف_كلي_ثروينج_ارجومينت_بارسير_خطأ` | `onvif.cli.ThrowingArgumentParser.error` | دالة |
| `ونفيف_كلي_خطأ` | `onvif.cli.error` | دالة |
| `ونفيف_كلي_سوكسيس` | `onvif.cli.success` | دالة |
| `ونفيف_كلي_مين` | `onvif.cli.main` | دالة |
| `ونفيف_كلي_ونفيفكلي` | `onvif.cli.ONVIFCLI` | دالة |
| `ونفيف_كلي_ونفيفكلي_إنشاء_كمد_بارسير` | `onvif.cli.ONVIFCLI.create_cmd_parser` | دالة |
| `ونفيف_كلي_ونفيفكلي_دو_EOF` | `onvif.cli.ONVIFCLI.do_EOF` | دالة |
| `ونفيف_كلي_ونفيفكلي_دو_كمد` | `onvif.cli.ONVIFCLI.do_cmd` | دالة |
| `ونفيف_كلي_ونفيفكلي_سيتوب` | `onvif.cli.ONVIFCLI.setup` | دالة |
| `ونفيف_كلي_ونفيفكلي_كومبليت_كمد` | `onvif.cli.ONVIFCLI.complete_cmd` | دالة |
| `ونفيف_كلي_ونفيفكلي_يمبتيلين` | `onvif.cli.ONVIFCLI.emptyline` | دالة |
| `ونفيف_كلينت_ONVIF_سيرفيك` | `onvif.client.ONVIFService` | دالة |
| `ونفيف_كلينت_ONVIF_سيرفيك_إلى_قاموس` | `onvif.client.ONVIFService.to_dict` | دالة |
| `ونفيف_كلينت_ONVIF_سيرفيك_سيرفيك_غلاف` | `onvif.client.ONVIFService.service_wrapper` | دالة |
| `ونفيف_كلينت_ONVIF_سيرفيك_كلون` | `onvif.client.ONVIFService.clone` | دالة |
| `ونفيف_كلينت_ONVIF_كاميرا` | `onvif.client.ONVIFCamera` | دالة |
| `ونفيف_كلينت_ONVIF_كاميرا_إنشاء_اناليتيكس_سيرفيك` | `onvif.client.ONVIFCamera.create_analytics_service` | دالة |
| `ونفيف_كلينت_ONVIF_كاميرا_إنشاء_بتز_سيرفيك` | `onvif.client.ONVIFCamera.create_ptz_service` | دالة |
| `ونفيف_كلينت_ONVIF_كاميرا_إنشاء_بولبوينت_سيرفيك` | `onvif.client.ONVIFCamera.create_pullpoint_service` | دالة |
| `ونفيف_كلينت_ONVIF_كاميرا_إنشاء_ديفيسيمجمت_سيرفيك` | `onvif.client.ONVIFCamera.create_devicemgmt_service` | دالة |
| `ونفيف_كلينت_ONVIF_كاميرا_إنشاء_ديفيسيو_سيرفيك` | `onvif.client.ONVIFCamera.create_deviceio_service` | دالة |
| `ونفيف_كلينت_ONVIF_كاميرا_إنشاء_ريبلي_سيرفيك` | `onvif.client.ONVIFCamera.create_replay_service` | دالة |
| `ونفيف_كلينت_ONVIF_كاميرا_إنشاء_ريسيفير_سيرفيك` | `onvif.client.ONVIFCamera.create_receiver_service` | دالة |
| `ونفيف_كلينت_ONVIF_كاميرا_إنشاء_ريكوردينج_سيرفيك` | `onvif.client.ONVIFCamera.create_recording_service` | دالة |
| `ونفيف_كلينت_ONVIF_كاميرا_إنشاء_سيرتش_سيرفيك` | `onvif.client.ONVIFCamera.create_search_service` | دالة |
| `ونفيف_كلينت_ONVIF_كاميرا_إنشاء_ميديا_سيرفيك` | `onvif.client.ONVIFCamera.create_media_service` | دالة |
| `ونفيف_كلينت_ONVIF_كاميرا_إنشاء_ونفيف_سيرفيك` | `onvif.client.ONVIFCamera.create_onvif_service` | دالة |
| `ونفيف_كلينت_ONVIF_كاميرا_إنشاء_يفينتس_سيرفيك` | `onvif.client.ONVIFCamera.create_events_service` | دالة |
| `ونفيف_كلينت_ONVIF_كاميرا_إنشاء_يماجينج_سيرفيك` | `onvif.client.ONVIFCamera.create_imaging_service` | دالة |
| `ونفيف_كلينت_ONVIF_كاميرا_جلب_ديفينيتيون` | `onvif.client.ONVIFCamera.get_definition` | دالة |
| `ونفيف_كلينت_ONVIF_كاميرا_جلب_سيرفيك` | `onvif.client.ONVIFCamera.get_service` | دالة |
| `ونفيف_كلينت_ONVIF_كاميرا_حدّث_كسادرس` | `onvif.client.ONVIFCamera.update_xaddrs` | دالة |
| `ونفيف_كلينت_ONVIF_كاميرا_حدّث_ورل` | `onvif.client.ONVIFCamera.update_url` | دالة |
| `ونفيف_كلينت_ساف_فونك` | `onvif.client.safe_func` | دالة |
| `ونفيف_كلينت_وسيرنام_ديجيست_توكين_دت_ديف` | `onvif.client.UsernameDigestTokenDtDiff` | دالة |
| `ونفيف_كلينت_وسيرنام_ديجيست_توكين_دت_ديف_ابلي` | `onvif.client.UsernameDigestTokenDtDiff.apply` | دالة |
| `ونفيف_يكسيبتيونس_ONVIF_خطأ` | `onvif.exceptions.ONVIFError` | دالة |
| `ونفيف_ERR_ONVIF_BUILD` | `onvif.ERR_ONVIF_BUILD` | ثابت |
| `ونفيف_ERR_ONVIF_WSDL` | `onvif.ERR_ONVIF_WSDL` | ثابت |
| `ونفيف_ERR_ONVIF_بروتوكول` | `onvif.ERR_ONVIF_PROTOCOL` | ثابت |
| `ونفيف_ERR_ONVIF_ونكنون` | `onvif.ERR_ONVIF_UNKNOWN` | ثابت |
| `ونفيف_كلي_ريميندير` | `onvif.cli.REMAINDER` | ثابت |
| `ونفيف_يكسيبتيونس_ERR_ONVIF_BUILD` | `onvif.exceptions.ERR_ONVIF_BUILD` | ثابت |
| `ونفيف_يكسيبتيونس_ERR_ONVIF_WSDL` | `onvif.exceptions.ERR_ONVIF_WSDL` | ثابت |
| `ونفيف_يكسيبتيونس_ERR_ONVIF_بروتوكول` | `onvif.exceptions.ERR_ONVIF_PROTOCOL` | ثابت |
| `ونفيف_يكسيبتيونس_ERR_ONVIF_ونكنون` | `onvif.exceptions.ERR_ONVIF_UNKNOWN` | ثابت |
