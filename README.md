Last updated: 2026-12-17

# مكتبة pskc للغة APL

مكتبة pskc للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pskc`.

## التثبيت

```
عمار مكتبة تحميل pskc
```

أو من داخل مشروعك:

```apl
استورد pskc
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pskc`، فلازم تكون متسطبة:

```
pip install python-pskc
```

## الكلمات اللي بتضيفها

**132 عنصراً عربياً** (الدوال: 104، الثوابت: 28).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بسك_PSKC` | `pskc.PSKC` | دالة |
| `بسك_PSKC_أضف_ديفيك` | `pskc.PSKC.add_device` | دالة |
| `بسك_PSKC_أضف_مفتاح` | `pskc.PSKC.add_key` | دالة |
| `بسك_PSKC_اكتب` | `pskc.PSKC.write` | دالة |
| `بسك_الجوريثمس_نورماليس_الجوريثم` | `pskc.algorithms.normalise_algorithm` | دالة |
| `بسك_بارسير_PSKC_بارسير` | `pskc.parser.PSKCParser` | دالة |
| `بسك_بارسير_PSKC_بارسير_بارس_بوليسي` | `pskc.parser.PSKCParser.parse_policy` | دالة |
| `بسك_بارسير_PSKC_بارسير_بارس_بيانات` | `pskc.parser.PSKCParser.parse_data` | دالة |
| `بسك_بارسير_PSKC_بارسير_بارس_دوكومينت` | `pskc.parser.PSKCParser.parse_document` | دالة |
| `بسك_بارسير_PSKC_بارسير_بارس_سيجناتور` | `pskc.parser.PSKCParser.parse_signature` | دالة |
| `بسك_بارسير_PSKC_بارسير_بارس_ماك_ميثود` | `pskc.parser.PSKCParser.parse_mac_method` | دالة |
| `بسك_بارسير_PSKC_بارسير_بارس_مفتاح` | `pskc.parser.PSKCParser.parse_key` | دالة |
| `بسك_بارسير_PSKC_بارسير_بارس_مفتاح_باكاج` | `pskc.parser.PSKCParser.parse_key_package` | دالة |
| `بسك_بارسير_PSKC_بارسير_بارس_مفتاح_ديريفاتيون` | `pskc.parser.PSKCParser.parse_key_derivation` | دالة |
| `بسك_بارسير_PSKC_بارسير_بارس_ملف` | `pskc.parser.PSKCParser.parse_file` | دالة |
| `بسك_بارسير_PSKC_بارسير_بارس_ينكريبتيد_قيمة` | `pskc.parser.PSKCParser.parse_encrypted_value` | دالة |
| `بسك_بارسير_PSKC_بارسير_بارس_ينكريبتيون` | `pskc.parser.PSKCParser.parse_encryption` | دالة |
| `بسك_بارسير_بلين_2_صحيح` | `pskc.parser.plain2int` | دالة |
| `بسك_بوليسي_بوليسي` | `pskc.policy.Policy` | دالة |
| `بسك_بوليسي_بوليسي_مي_وس` | `pskc.policy.Policy.may_use` | دالة |
| `بسك_ديفيك_حدّث_اتريبوتيس` | `pskc.device.update_attributes` | دالة |
| `بسك_ديفيك_ديفيك` | `pskc.device.Device` | دالة |
| `بسك_ديفيك_ديفيك_أضف_مفتاح` | `pskc.device.Device.add_key` | دالة |
| `بسك_سكريبتس_بسك_2_بسك_مين` | `pskc.scripts.pskc2pskc.main` | دالة |
| `بسك_سكريبتس_بسك_2_كسف_جلب_كولومن` | `pskc.scripts.pskc2csv.get_column` | دالة |
| `بسك_سكريبتس_بسك_2_كسف_مين` | `pskc.scripts.pskc2csv.main` | دالة |
| `بسك_سكريبتس_كسف_2_بسك_افتح_كسفيل` | `pskc.scripts.csv2pskc.open_csvfile` | دالة |
| `بسك_سكريبتس_كسف_2_بسك_فروم_كولومن` | `pskc.scripts.csv2pskc.from_column` | دالة |
| `بسك_سكريبتس_كسف_2_بسك_مين` | `pskc.scripts.csv2pskc.main` | دالة |
| `بسك_سكريبتس_وتيل_اوتبوت_ملف` | `pskc.scripts.util.OutputFile` | دالة |
| `بسك_سكريبتس_وتيل_جلب_باسورد` | `pskc.scripts.util.get_password` | دالة |
| `بسك_سكريبتس_وتيل_جلب_مفتاح` | `pskc.scripts.util.get_key` | دالة |
| `بسك_سكريبتس_وتيل_فيرسيون_اكتيون` | `pskc.scripts.util.VersionAction` | دالة |
| `بسك_سيجناتور_سيجن_كس_509` | `pskc.signature.sign_x509` | دالة |
| `بسك_سيجناتور_سيجناتور` | `pskc.signature.Signature` | دالة |
| `بسك_سيجناتور_سيجناتور_سيجن` | `pskc.signature.Signature.sign` | دالة |
| `بسك_سيجناتور_سيجناتور_سيجن_كسمل` | `pskc.signature.Signature.sign_xml` | دالة |
| `بسك_سيجناتور_سيجناتور_فيريفي` | `pskc.signature.Signature.verify` | دالة |
| `بسك_سيجناتور_فيريفي_كس_509` | `pskc.signature.verify_x509` | دالة |
| `بسك_سيرياليسير_PSKC_سيرياليسير` | `pskc.serialiser.PSKCSerialiser` | دالة |
| `بسك_سيرياليسير_PSKC_سيرياليسير_سيرياليس_بوليسي` | `pskc.serialiser.PSKCSerialiser.serialise_policy` | دالة |
| `بسك_سيرياليسير_PSKC_سيرياليسير_سيرياليس_بيانات` | `pskc.serialiser.PSKCSerialiser.serialise_data` | دالة |
| `بسك_سيرياليسير_PSKC_سيرياليسير_سيرياليس_دوكومينت` | `pskc.serialiser.PSKCSerialiser.serialise_document` | دالة |
| `بسك_سيرياليسير_PSKC_سيرياليسير_سيرياليس_سيجناتور` | `pskc.serialiser.PSKCSerialiser.serialise_signature` | دالة |
| `بسك_سيرياليسير_PSKC_سيرياليسير_سيرياليس_ماك` | `pskc.serialiser.PSKCSerialiser.serialise_mac` | دالة |
| `بسك_سيرياليسير_PSKC_سيرياليسير_سيرياليس_مفتاح` | `pskc.serialiser.PSKCSerialiser.serialise_key` | دالة |
| `بسك_سيرياليسير_PSKC_سيرياليسير_سيرياليس_مفتاح_باكاج` | `pskc.serialiser.PSKCSerialiser.serialise_key_package` | دالة |
| `بسك_سيرياليسير_PSKC_سيرياليسير_سيرياليس_مفتاح_ديريفاتيون` | `pskc.serialiser.PSKCSerialiser.serialise_key_derivation` | دالة |
| `بسك_سيرياليسير_PSKC_سيرياليسير_سيرياليس_ملف` | `pskc.serialiser.PSKCSerialiser.serialise_file` | دالة |
| `بسك_سيرياليسير_PSKC_سيرياليسير_سيرياليس_ينكريبتيون` | `pskc.serialiser.PSKCSerialiser.serialise_encryption` | دالة |
| `بسك_سيرياليسير_مي_ب_64_ينكود` | `pskc.serialiser.my_b64encode` | دالة |
| `بسك_كريبتو_ايسكو_وراب` | `pskc.crypto.aeskw.wrap` | دالة |
| `بسك_كريبتو_ايسكو_ونوراب` | `pskc.crypto.aeskw.unwrap` | دالة |
| `بسك_كريبتو_تريبليديسكو_وراب` | `pskc.crypto.tripledeskw.wrap` | دالة |
| `بسك_كريبتو_تريبليديسكو_ونوراب` | `pskc.crypto.tripledeskw.unwrap` | دالة |
| `بسك_كسمل_احذف_ناميسباسيس` | `pskc.xml.remove_namespaces` | دالة |
| `بسك_كسمل_بارس` | `pskc.xml.parse` | دالة |
| `بسك_كسمل_توسترينج` | `pskc.xml.tostring` | دالة |
| `بسك_كسمل_جد` | `pskc.xml.find` | دالة |
| `بسك_كسمل_جيتبول` | `pskc.xml.getbool` | دالة |
| `بسك_كسمل_جيتينت` | `pskc.xml.getint` | دالة |
| `بسك_كسمل_ريجيستير_ناميسباسيس` | `pskc.xml.register_namespaces` | دالة |
| `بسك_كسمل_ريفورمات` | `pskc.xml.reformat` | دالة |
| `بسك_كسمل_فيندال` | `pskc.xml.findall` | دالة |
| `بسك_كسمل_فيندبين` | `pskc.xml.findbin` | دالة |
| `بسك_كسمل_فيندتيكست` | `pskc.xml.findtext` | دالة |
| `بسك_كسمل_فيندتيم` | `pskc.xml.findtime` | دالة |
| `بسك_كسمل_فيندينت` | `pskc.xml.findint` | دالة |
| `بسك_كسمل_مك_يليم` | `pskc.xml.mk_elem` | دالة |
| `بسك_كسمل_موف_ناميسباسيس` | `pskc.xml.move_namespaces` | دالة |
| `بسك_ماك_MAC` | `pskc.mac.MAC` | دالة |
| `بسك_ماك_MAC_جينيرات_ماك` | `pskc.mac.MAC.generate_mac` | دالة |
| `بسك_ماك_MAC_سيتوب` | `pskc.mac.MAC.setup` | دالة |
| `بسك_ماك_ماك` | `pskc.mac.mac` | دالة |
| `بسك_ماك_ماك_مفتاح_طول` | `pskc.mac.mac_key_length` | دالة |
| `بسك_مفتاح_بيانات_نوع_بروبيرتي` | `pskc.key.DataTypeProperty` | دالة |
| `بسك_مفتاح_ديفيك_بروبيرتي` | `pskc.key.DeviceProperty` | دالة |
| `بسك_مفتاح_مفتاح` | `pskc.key.Key` | دالة |
| `بسك_مفتاح_مفتاح_تشيك` | `pskc.key.Key.check` | دالة |
| `بسك_مفتاح_ينكريبتيد_قيمة` | `pskc.key.EncryptedValue` | دالة |
| `بسك_مفتاح_ينكريبتيد_قيمة_إنشاء` | `pskc.key.EncryptedValue.create` | دالة |
| `بسك_مفتاح_ينكريبتيد_قيمة_جلب_قيمة` | `pskc.key.EncryptedValue.get_value` | دالة |
| `بسك_مفتاح_ينكريبتيد_ينتيجير_قيمة` | `pskc.key.EncryptedIntegerValue` | دالة |
| `بسك_مفتاح_ينكريبتيد_ينتيجير_قيمة_إنشاء` | `pskc.key.EncryptedIntegerValue.create` | دالة |
| `بسك_مفتاح_ينكريبتيد_ينتيجير_قيمة_جلب_قيمة` | `pskc.key.EncryptedIntegerValue.get_value` | دالة |
| `بسك_يكسيبتيونس_PSKC_خطأ` | `pskc.exceptions.PSKCError` | دالة |
| `بسك_يكسيبتيونس_بارس_خطأ` | `pskc.exceptions.ParseError` | دالة |
| `بسك_يكسيبتيونس_ديكريبتيون_خطأ` | `pskc.exceptions.DecryptionError` | دالة |
| `بسك_يكسيبتيونس_مفتاح_ديريفاتيون_خطأ` | `pskc.exceptions.KeyDerivationError` | دالة |
| `بسك_يكسيبتيونس_ينكريبتيون_خطأ` | `pskc.exceptions.EncryptionError` | دالة |
| `بسك_ينكريبتيون_الجوريثم_مفتاح_لينجثس` | `pskc.encryption.algorithm_key_lengths` | دالة |
| `بسك_ينكريبتيون_ديكريبت` | `pskc.encryption.decrypt` | دالة |
| `بسك_ينكريبتيون_مفتاح_ديريفاتيون` | `pskc.encryption.KeyDerivation` | دالة |
| `بسك_ينكريبتيون_مفتاح_ديريفاتيون_ديريف` | `pskc.encryption.KeyDerivation.derive` | دالة |
| `بسك_ينكريبتيون_مفتاح_ديريفاتيون_ديريف_بكدف_2` | `pskc.encryption.KeyDerivation.derive_pbkdf2` | دالة |
| `بسك_ينكريبتيون_مفتاح_ديريفاتيون_سيتوب_بكدف_2` | `pskc.encryption.KeyDerivation.setup_pbkdf2` | دالة |
| `بسك_ينكريبتيون_ينكريبت` | `pskc.encryption.encrypt` | دالة |
| `بسك_ينكريبتيون_ينكريبتيون` | `pskc.encryption.Encryption` | دالة |
| `بسك_ينكريبتيون_ينكريبتيون_احذف_ينكريبتيون` | `pskc.encryption.Encryption.remove_encryption` | دالة |
| `بسك_ينكريبتيون_ينكريبتيون_ديريف_مفتاح` | `pskc.encryption.Encryption.derive_key` | دالة |
| `بسك_ينكريبتيون_ينكريبتيون_ديكريبت_قيمة` | `pskc.encryption.Encryption.decrypt_value` | دالة |
| `بسك_ينكريبتيون_ينكريبتيون_سيتوب_بريشاريد_مفتاح` | `pskc.encryption.Encryption.setup_preshared_key` | دالة |
| `بسك_ينكريبتيون_ينكريبتيون_سيتوب_بكدف_2` | `pskc.encryption.Encryption.setup_pbkdf2` | دالة |
| `بسك_ينكريبتيون_ينكريبتيون_ينكريبت_قيمة` | `pskc.encryption.Encryption.encrypt_value` | دالة |
| `بسك_TYPE_تشيكينج` | `pskc.TYPE_CHECKING` | ثابت |
| `بسك_بارسير_TYPE_تشيكينج` | `pskc.parser.TYPE_CHECKING` | ثابت |
| `بسك_بوليسي_TYPE_تشيكينج` | `pskc.policy.TYPE_CHECKING` | ثابت |
| `بسك_بوليسي_بوليسي_KEY_USE_CR` | `pskc.policy.Policy.KEY_USE_CR` | ثابت |
| `بسك_بوليسي_بوليسي_KEY_USE_OTP` | `pskc.policy.Policy.KEY_USE_OTP` | ثابت |
| `بسك_بوليسي_بوليسي_KEY_USE_جينيرات` | `pskc.policy.Policy.KEY_USE_GENERATE` | ثابت |
| `بسك_بوليسي_بوليسي_KEY_USE_ديريف` | `pskc.policy.Policy.KEY_USE_DERIVE` | ثابت |
| `بسك_بوليسي_بوليسي_KEY_USE_ديكريبت` | `pskc.policy.Policy.KEY_USE_DECRYPT` | ثابت |
| `بسك_بوليسي_بوليسي_KEY_USE_فيريفي` | `pskc.policy.Policy.KEY_USE_VERIFY` | ثابت |
| `بسك_بوليسي_بوليسي_KEY_USE_كيوراب` | `pskc.policy.Policy.KEY_USE_KEYWRAP` | ثابت |
| `بسك_بوليسي_بوليسي_KEY_USE_ونلوك` | `pskc.policy.Policy.KEY_USE_UNLOCK` | ثابت |
| `بسك_بوليسي_بوليسي_KEY_USE_ونوراب` | `pskc.policy.Policy.KEY_USE_UNWRAP` | ثابت |
| `بسك_بوليسي_بوليسي_KEY_USE_ينتيجريتي` | `pskc.policy.Policy.KEY_USE_INTEGRITY` | ثابت |
| `بسك_بوليسي_بوليسي_KEY_USE_ينكريبت` | `pskc.policy.Policy.KEY_USE_ENCRYPT` | ثابت |
| `بسك_بوليسي_بوليسي_PIN_USE_LOCAL` | `pskc.policy.Policy.PIN_USE_LOCAL` | ثابت |
| `بسك_بوليسي_بوليسي_PIN_USE_ألحق` | `pskc.policy.Policy.PIN_USE_APPEND` | ثابت |
| `بسك_بوليسي_بوليسي_PIN_USE_الجوريثميك` | `pskc.policy.Policy.PIN_USE_ALGORITHMIC` | ثابت |
| `بسك_بوليسي_بوليسي_PIN_USE_بريبيند` | `pskc.policy.Policy.PIN_USE_PREPEND` | ثابت |
| `بسك_ديفيك_TYPE_تشيكينج` | `pskc.device.TYPE_CHECKING` | ثابت |
| `بسك_سيجناتور_TYPE_تشيكينج` | `pskc.signature.TYPE_CHECKING` | ثابت |
| `بسك_سيرياليسير_TYPE_تشيكينج` | `pskc.serialiser.TYPE_CHECKING` | ثابت |
| `بسك_كريبتو_ايسكو_TYPE_تشيكينج` | `pskc.crypto.aeskw.TYPE_CHECKING` | ثابت |
| `بسك_كريبتو_ايسكو_رفك394_IV` | `pskc.crypto.aeskw.RFC3394_IV` | ثابت |
| `بسك_كريبتو_ايسكو_رفك5649_IV` | `pskc.crypto.aeskw.RFC5649_IV` | ثابت |
| `بسك_كريبتو_تريبليديسكو_رفك3217_IV` | `pskc.crypto.tripledeskw.RFC3217_IV` | ثابت |
| `بسك_كسمل_TYPE_تشيكينج` | `pskc.xml.TYPE_CHECKING` | ثابت |
| `بسك_مفتاح_TYPE_تشيكينج` | `pskc.key.TYPE_CHECKING` | ثابت |
| `بسك_ينكريبتيون_TYPE_تشيكينج` | `pskc.encryption.TYPE_CHECKING` | ثابت |
