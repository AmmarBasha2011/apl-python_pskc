"""مولّد تلقائياً — مكتبة python_pskc لـ APL.

مكتبة python_pskc للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pskc، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTHON_PSKC_FUNCS = {
    "بسك_PSKC": "pskc.PSKC",
    "بسك_PSKC_أضف_ديفيك": "pskc.PSKC.add_device",
    "بسك_PSKC_أضف_مفتاح": "pskc.PSKC.add_key",
    "بسك_PSKC_اكتب": "pskc.PSKC.write",
    "بسك_الجوريثمس_نورماليس_الجوريثم": "pskc.algorithms.normalise_algorithm",
    "بسك_بارسير_PSKC_بارسير": "pskc.parser.PSKCParser",
    "بسك_بارسير_PSKC_بارسير_بارس_بوليسي": "pskc.parser.PSKCParser.parse_policy",
    "بسك_بارسير_PSKC_بارسير_بارس_بيانات": "pskc.parser.PSKCParser.parse_data",
    "بسك_بارسير_PSKC_بارسير_بارس_دوكومينت": "pskc.parser.PSKCParser.parse_document",
    "بسك_بارسير_PSKC_بارسير_بارس_سيجناتور": "pskc.parser.PSKCParser.parse_signature",
    "بسك_بارسير_PSKC_بارسير_بارس_ماك_ميثود": "pskc.parser.PSKCParser.parse_mac_method",
    "بسك_بارسير_PSKC_بارسير_بارس_مفتاح": "pskc.parser.PSKCParser.parse_key",
    "بسك_بارسير_PSKC_بارسير_بارس_مفتاح_باكاج": "pskc.parser.PSKCParser.parse_key_package",
    "بسك_بارسير_PSKC_بارسير_بارس_مفتاح_ديريفاتيون": "pskc.parser.PSKCParser.parse_key_derivation",
    "بسك_بارسير_PSKC_بارسير_بارس_ملف": "pskc.parser.PSKCParser.parse_file",
    "بسك_بارسير_PSKC_بارسير_بارس_ينكريبتيد_قيمة": "pskc.parser.PSKCParser.parse_encrypted_value",
    "بسك_بارسير_PSKC_بارسير_بارس_ينكريبتيون": "pskc.parser.PSKCParser.parse_encryption",
    "بسك_بارسير_بلين_2_صحيح": "pskc.parser.plain2int",
    "بسك_بوليسي_بوليسي": "pskc.policy.Policy",
    "بسك_بوليسي_بوليسي_مي_وس": "pskc.policy.Policy.may_use",
    "بسك_ديفيك_حدّث_اتريبوتيس": "pskc.device.update_attributes",
    "بسك_ديفيك_ديفيك": "pskc.device.Device",
    "بسك_ديفيك_ديفيك_أضف_مفتاح": "pskc.device.Device.add_key",
    "بسك_سكريبتس_بسك_2_بسك_مين": "pskc.scripts.pskc2pskc.main",
    "بسك_سكريبتس_بسك_2_كسف_جلب_كولومن": "pskc.scripts.pskc2csv.get_column",
    "بسك_سكريبتس_بسك_2_كسف_مين": "pskc.scripts.pskc2csv.main",
    "بسك_سكريبتس_كسف_2_بسك_افتح_كسفيل": "pskc.scripts.csv2pskc.open_csvfile",
    "بسك_سكريبتس_كسف_2_بسك_فروم_كولومن": "pskc.scripts.csv2pskc.from_column",
    "بسك_سكريبتس_كسف_2_بسك_مين": "pskc.scripts.csv2pskc.main",
    "بسك_سكريبتس_وتيل_اوتبوت_ملف": "pskc.scripts.util.OutputFile",
    "بسك_سكريبتس_وتيل_جلب_باسورد": "pskc.scripts.util.get_password",
    "بسك_سكريبتس_وتيل_جلب_مفتاح": "pskc.scripts.util.get_key",
    "بسك_سكريبتس_وتيل_فيرسيون_اكتيون": "pskc.scripts.util.VersionAction",
    "بسك_سيجناتور_سيجن_كس_509": "pskc.signature.sign_x509",
    "بسك_سيجناتور_سيجناتور": "pskc.signature.Signature",
    "بسك_سيجناتور_سيجناتور_سيجن": "pskc.signature.Signature.sign",
    "بسك_سيجناتور_سيجناتور_سيجن_كسمل": "pskc.signature.Signature.sign_xml",
    "بسك_سيجناتور_سيجناتور_فيريفي": "pskc.signature.Signature.verify",
    "بسك_سيجناتور_فيريفي_كس_509": "pskc.signature.verify_x509",
    "بسك_سيرياليسير_PSKC_سيرياليسير": "pskc.serialiser.PSKCSerialiser",
    "بسك_سيرياليسير_PSKC_سيرياليسير_سيرياليس_بوليسي": "pskc.serialiser.PSKCSerialiser.serialise_policy",
    "بسك_سيرياليسير_PSKC_سيرياليسير_سيرياليس_بيانات": "pskc.serialiser.PSKCSerialiser.serialise_data",
    "بسك_سيرياليسير_PSKC_سيرياليسير_سيرياليس_دوكومينت": "pskc.serialiser.PSKCSerialiser.serialise_document",
    "بسك_سيرياليسير_PSKC_سيرياليسير_سيرياليس_سيجناتور": "pskc.serialiser.PSKCSerialiser.serialise_signature",
    "بسك_سيرياليسير_PSKC_سيرياليسير_سيرياليس_ماك": "pskc.serialiser.PSKCSerialiser.serialise_mac",
    "بسك_سيرياليسير_PSKC_سيرياليسير_سيرياليس_مفتاح": "pskc.serialiser.PSKCSerialiser.serialise_key",
    "بسك_سيرياليسير_PSKC_سيرياليسير_سيرياليس_مفتاح_باكاج": "pskc.serialiser.PSKCSerialiser.serialise_key_package",
    "بسك_سيرياليسير_PSKC_سيرياليسير_سيرياليس_مفتاح_ديريفاتيون": "pskc.serialiser.PSKCSerialiser.serialise_key_derivation",
    "بسك_سيرياليسير_PSKC_سيرياليسير_سيرياليس_ملف": "pskc.serialiser.PSKCSerialiser.serialise_file",
    "بسك_سيرياليسير_PSKC_سيرياليسير_سيرياليس_ينكريبتيون": "pskc.serialiser.PSKCSerialiser.serialise_encryption",
    "بسك_سيرياليسير_مي_ب_64_ينكود": "pskc.serialiser.my_b64encode",
    "بسك_كريبتو_ايسكو_وراب": "pskc.crypto.aeskw.wrap",
    "بسك_كريبتو_ايسكو_ونوراب": "pskc.crypto.aeskw.unwrap",
    "بسك_كريبتو_تريبليديسكو_وراب": "pskc.crypto.tripledeskw.wrap",
    "بسك_كريبتو_تريبليديسكو_ونوراب": "pskc.crypto.tripledeskw.unwrap",
    "بسك_كسمل_احذف_ناميسباسيس": "pskc.xml.remove_namespaces",
    "بسك_كسمل_بارس": "pskc.xml.parse",
    "بسك_كسمل_توسترينج": "pskc.xml.tostring",
    "بسك_كسمل_جد": "pskc.xml.find",
    "بسك_كسمل_جيتبول": "pskc.xml.getbool",
    "بسك_كسمل_جيتينت": "pskc.xml.getint",
    "بسك_كسمل_ريجيستير_ناميسباسيس": "pskc.xml.register_namespaces",
    "بسك_كسمل_ريفورمات": "pskc.xml.reformat",
    "بسك_كسمل_فيندال": "pskc.xml.findall",
    "بسك_كسمل_فيندبين": "pskc.xml.findbin",
    "بسك_كسمل_فيندتيكست": "pskc.xml.findtext",
    "بسك_كسمل_فيندتيم": "pskc.xml.findtime",
    "بسك_كسمل_فيندينت": "pskc.xml.findint",
    "بسك_كسمل_مك_يليم": "pskc.xml.mk_elem",
    "بسك_كسمل_موف_ناميسباسيس": "pskc.xml.move_namespaces",
    "بسك_ماك_MAC": "pskc.mac.MAC",
    "بسك_ماك_MAC_جينيرات_ماك": "pskc.mac.MAC.generate_mac",
    "بسك_ماك_MAC_سيتوب": "pskc.mac.MAC.setup",
    "بسك_ماك_ماك": "pskc.mac.mac",
    "بسك_ماك_ماك_مفتاح_طول": "pskc.mac.mac_key_length",
    "بسك_مفتاح_بيانات_نوع_بروبيرتي": "pskc.key.DataTypeProperty",
    "بسك_مفتاح_ديفيك_بروبيرتي": "pskc.key.DeviceProperty",
    "بسك_مفتاح_مفتاح": "pskc.key.Key",
    "بسك_مفتاح_مفتاح_تشيك": "pskc.key.Key.check",
    "بسك_مفتاح_ينكريبتيد_قيمة": "pskc.key.EncryptedValue",
    "بسك_مفتاح_ينكريبتيد_قيمة_إنشاء": "pskc.key.EncryptedValue.create",
    "بسك_مفتاح_ينكريبتيد_قيمة_جلب_قيمة": "pskc.key.EncryptedValue.get_value",
    "بسك_مفتاح_ينكريبتيد_ينتيجير_قيمة": "pskc.key.EncryptedIntegerValue",
    "بسك_مفتاح_ينكريبتيد_ينتيجير_قيمة_إنشاء": "pskc.key.EncryptedIntegerValue.create",
    "بسك_مفتاح_ينكريبتيد_ينتيجير_قيمة_جلب_قيمة": "pskc.key.EncryptedIntegerValue.get_value",
    "بسك_يكسيبتيونس_PSKC_خطأ": "pskc.exceptions.PSKCError",
    "بسك_يكسيبتيونس_بارس_خطأ": "pskc.exceptions.ParseError",
    "بسك_يكسيبتيونس_ديكريبتيون_خطأ": "pskc.exceptions.DecryptionError",
    "بسك_يكسيبتيونس_مفتاح_ديريفاتيون_خطأ": "pskc.exceptions.KeyDerivationError",
    "بسك_يكسيبتيونس_ينكريبتيون_خطأ": "pskc.exceptions.EncryptionError",
    "بسك_ينكريبتيون_الجوريثم_مفتاح_لينجثس": "pskc.encryption.algorithm_key_lengths",
    "بسك_ينكريبتيون_ديكريبت": "pskc.encryption.decrypt",
    "بسك_ينكريبتيون_مفتاح_ديريفاتيون": "pskc.encryption.KeyDerivation",
    "بسك_ينكريبتيون_مفتاح_ديريفاتيون_ديريف": "pskc.encryption.KeyDerivation.derive",
    "بسك_ينكريبتيون_مفتاح_ديريفاتيون_ديريف_بكدف_2": "pskc.encryption.KeyDerivation.derive_pbkdf2",
    "بسك_ينكريبتيون_مفتاح_ديريفاتيون_سيتوب_بكدف_2": "pskc.encryption.KeyDerivation.setup_pbkdf2",
    "بسك_ينكريبتيون_ينكريبت": "pskc.encryption.encrypt",
    "بسك_ينكريبتيون_ينكريبتيون": "pskc.encryption.Encryption",
    "بسك_ينكريبتيون_ينكريبتيون_احذف_ينكريبتيون": "pskc.encryption.Encryption.remove_encryption",
    "بسك_ينكريبتيون_ينكريبتيون_ديريف_مفتاح": "pskc.encryption.Encryption.derive_key",
    "بسك_ينكريبتيون_ينكريبتيون_ديكريبت_قيمة": "pskc.encryption.Encryption.decrypt_value",
    "بسك_ينكريبتيون_ينكريبتيون_سيتوب_بريشاريد_مفتاح": "pskc.encryption.Encryption.setup_preshared_key",
    "بسك_ينكريبتيون_ينكريبتيون_سيتوب_بكدف_2": "pskc.encryption.Encryption.setup_pbkdf2",
    "بسك_ينكريبتيون_ينكريبتيون_ينكريبت_قيمة": "pskc.encryption.Encryption.encrypt_value",
}

PYTHON_PSKC_CONSTS = {
    "بسك_TYPE_تشيكينج": "pskc.TYPE_CHECKING",
    "بسك_بارسير_TYPE_تشيكينج": "pskc.parser.TYPE_CHECKING",
    "بسك_بوليسي_TYPE_تشيكينج": "pskc.policy.TYPE_CHECKING",
    "بسك_بوليسي_بوليسي_KEY_USE_CR": "pskc.policy.Policy.KEY_USE_CR",
    "بسك_بوليسي_بوليسي_KEY_USE_OTP": "pskc.policy.Policy.KEY_USE_OTP",
    "بسك_بوليسي_بوليسي_KEY_USE_جينيرات": "pskc.policy.Policy.KEY_USE_GENERATE",
    "بسك_بوليسي_بوليسي_KEY_USE_ديريف": "pskc.policy.Policy.KEY_USE_DERIVE",
    "بسك_بوليسي_بوليسي_KEY_USE_ديكريبت": "pskc.policy.Policy.KEY_USE_DECRYPT",
    "بسك_بوليسي_بوليسي_KEY_USE_فيريفي": "pskc.policy.Policy.KEY_USE_VERIFY",
    "بسك_بوليسي_بوليسي_KEY_USE_كيوراب": "pskc.policy.Policy.KEY_USE_KEYWRAP",
    "بسك_بوليسي_بوليسي_KEY_USE_ونلوك": "pskc.policy.Policy.KEY_USE_UNLOCK",
    "بسك_بوليسي_بوليسي_KEY_USE_ونوراب": "pskc.policy.Policy.KEY_USE_UNWRAP",
    "بسك_بوليسي_بوليسي_KEY_USE_ينتيجريتي": "pskc.policy.Policy.KEY_USE_INTEGRITY",
    "بسك_بوليسي_بوليسي_KEY_USE_ينكريبت": "pskc.policy.Policy.KEY_USE_ENCRYPT",
    "بسك_بوليسي_بوليسي_PIN_USE_LOCAL": "pskc.policy.Policy.PIN_USE_LOCAL",
    "بسك_بوليسي_بوليسي_PIN_USE_ألحق": "pskc.policy.Policy.PIN_USE_APPEND",
    "بسك_بوليسي_بوليسي_PIN_USE_الجوريثميك": "pskc.policy.Policy.PIN_USE_ALGORITHMIC",
    "بسك_بوليسي_بوليسي_PIN_USE_بريبيند": "pskc.policy.Policy.PIN_USE_PREPEND",
    "بسك_ديفيك_TYPE_تشيكينج": "pskc.device.TYPE_CHECKING",
    "بسك_سيجناتور_TYPE_تشيكينج": "pskc.signature.TYPE_CHECKING",
    "بسك_سيرياليسير_TYPE_تشيكينج": "pskc.serialiser.TYPE_CHECKING",
    "بسك_كريبتو_ايسكو_TYPE_تشيكينج": "pskc.crypto.aeskw.TYPE_CHECKING",
    "بسك_كريبتو_ايسكو_رفك394_IV": "pskc.crypto.aeskw.RFC3394_IV",
    "بسك_كريبتو_ايسكو_رفك5649_IV": "pskc.crypto.aeskw.RFC5649_IV",
    "بسك_كريبتو_تريبليديسكو_رفك3217_IV": "pskc.crypto.tripledeskw.RFC3217_IV",
    "بسك_كسمل_TYPE_تشيكينج": "pskc.xml.TYPE_CHECKING",
    "بسك_مفتاح_TYPE_تشيكينج": "pskc.key.TYPE_CHECKING",
    "بسك_ينكريبتيون_TYPE_تشيكينج": "pskc.encryption.TYPE_CHECKING",
}

IMPORT_MODULES = ['pskc', 'pskc.algorithms', 'pskc.crypto.aeskw', 'pskc.crypto.tripledeskw', 'pskc.device', 'pskc.encryption', 'pskc.exceptions', 'pskc.key', 'pskc.mac', 'pskc.parser', 'pskc.policy', 'pskc.scripts.csv2pskc', 'pskc.scripts.pskc2csv', 'pskc.scripts.pskc2pskc', 'pskc.scripts.util', 'pskc.serialiser', 'pskc.signature', 'pskc.xml']
IMPORT_CHECK = r"(?<![\w.])(?:pskc)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTHON_PSKC_HELP = [
    "# python_pskc - مكتبة python_pskc للغة APL",
]

_PYTHON_PSKC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _python_pskc_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTHON_PSKC_CONSTS:
        return PYTHON_PSKC_CONSTS[word]
    if word in PYTHON_PSKC_FUNCS:
        return PYTHON_PSKC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTHON_PSKC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTHON_PSKC_TOKEN.sub(_python_pskc_replace, text)
