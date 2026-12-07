"""مولّد تلقائياً — مكتبة deepfriedmarshmallow لـ APL.

مكتبة deepfriedmarshmallow للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية deepfriedmarshmallow، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DEEPFRIEDMARSHMALLOW_FUNCS = {
    "ديبفريدمارشمالو_باتش_ديب_فري_ستشيما": "deepfriedmarshmallow.patch.deep_fry_schema",
    "ديبفريدمارشمالو_باتش_ديب_فري_ستشيما_وبجيكت": "deepfriedmarshmallow.patch.deep_fry_schema_object",
    "ديبفريدمارشمالو_تيستس_دومي_بلوجين_دفم_ريجيستير": "deepfriedmarshmallow.tests_dummy_plugin.dfm_register",
    "ديبفريدمارشمالو_جيت_UUID_ينلينير": "deepfriedmarshmallow.jit.UUIDInliner",
    "ديبفريدمارشمالو_جيت_UUID_ينلينير_ينلين": "deepfriedmarshmallow.jit.UUIDInliner.inline",
    "ديبفريدمارشمالو_جيت_اتر_نص": "deepfriedmarshmallow.jit.attr_str",
    "ديبفريدمارشمالو_جيت_بلوجينس_بلوجين_ريجيستري": "deepfriedmarshmallow.jit.plugins.PluginRegistry",
    "ديبفريدمارشمالو_جيت_بلوجينس_بلوجين_ريجيستري_ريجيستير_بويلتين_فيلد_ينلينير": "deepfriedmarshmallow.jit.plugins.PluginRegistry.register_builtin_field_inliner",
    "ديبفريدمارشمالو_جيت_بلوجينس_بلوجين_ريجيستري_ريجيستير_بويلتين_فيلد_ينلينير_فاكتوري": "deepfriedmarshmallow.jit.plugins.PluginRegistry.register_builtin_field_inliner_factory",
    "ديبفريدمارشمالو_جيت_بلوجينس_بلوجين_ريجيستري_ريجيستير_فيلد_ينلينير": "deepfriedmarshmallow.jit.plugins.PluginRegistry.register_field_inliner",
    "ديبفريدمارشمالو_جيت_بلوجينس_بلوجين_ريجيستري_ريجيستير_فيلد_ينلينير_فاكتوري": "deepfriedmarshmallow.jit.plugins.PluginRegistry.register_field_inliner_factory",
    "ديبفريدمارشمالو_جيت_بلوجينس_تكرار_يكستيرنال_ينلينير_فاكتوريس": "deepfriedmarshmallow.jit.plugins.iter_external_inliner_factories",
    "ديبفريدمارشمالو_جيت_بلوجينس_تكرار_يكستيرنال_ينلينيرس": "deepfriedmarshmallow.jit.plugins.iter_external_inliners",
    "ديبفريدمارشمالو_جيت_بلوجينس_ديسكوفير_بلوجينس": "deepfriedmarshmallow.jit.plugins.discover_plugins",
    "ديبفريدمارشمالو_جيت_بلوجينس_ريجيستير_بويلتين_فيلد_ينلينير": "deepfriedmarshmallow.jit.plugins.register_builtin_field_inliner",
    "ديبفريدمارشمالو_جيت_بلوجينس_ريجيستير_بويلتين_فيلد_ينلينير_فاكتوري": "deepfriedmarshmallow.jit.plugins.register_builtin_field_inliner_factory",
    "ديبفريدمارشمالو_جيت_بلوجينس_ريجيستير_فيلد_ينلينير": "deepfriedmarshmallow.jit.plugins.register_field_inliner",
    "ديبفريدمارشمالو_جيت_بلوجينس_ريجيستير_فيلد_ينلينير_فاكتوري": "deepfriedmarshmallow.jit.plugins.register_field_inliner_factory",
    "ديبفريدمارشمالو_جيت_بولين_ينلينير": "deepfriedmarshmallow.jit.BooleanInliner",
    "ديبفريدمارشمالو_جيت_بولين_ينلينير_ينلين": "deepfriedmarshmallow.jit.BooleanInliner.inline",
    "ديبفريدمارشمالو_جيت_جيت_كونتيكست": "deepfriedmarshmallow.jit.JitContext",
    "ديبفريدمارشمالو_جيت_جينيرات_ترانسفورم_ميثود_بودي": "deepfriedmarshmallow.jit.generate_transform_method_body",
    "ديبفريدمارشمالو_جيت_جينيرات_ديسيرياليز_ميثود": "deepfriedmarshmallow.jit.generate_deserialize_method",
    "ديبفريدمارشمالو_جيت_جينيرات_سيرياليز_ميثود": "deepfriedmarshmallow.jit.generate_serialize_method",
    "ديبفريدمارشمالو_جيت_جينيرات_ميثود_بوديس": "deepfriedmarshmallow.jit.generate_method_bodies",
    "ديبفريدمارشمالو_جيت_رقم_ينلينير": "deepfriedmarshmallow.jit.NumberInliner",
    "ديبفريدمارشمالو_جيت_رقم_ينلينير_ينلين": "deepfriedmarshmallow.jit.NumberInliner.inline",
    "ديبفريدمارشمالو_جيت_سيرياليز_بروكسي": "deepfriedmarshmallow.jit.SerializeProxy",
    "ديبفريدمارشمالو_جيت_سيرياليز_بروكسي_تراسينج_استدعاء": "deepfriedmarshmallow.jit.SerializeProxy.tracing_call",
    "ديبفريدمارشمالو_جيت_سيرياليز_بروكسي_نو_تراسينج_استدعاء": "deepfriedmarshmallow.jit.SerializeProxy.no_tracing_call",
    "ديبفريدمارشمالو_جيت_فيلد_سيرياليزير": "deepfriedmarshmallow.jit.FieldSerializer",
    "ديبفريدمارشمالو_جيت_فيلد_سيرياليزير_سيرياليز": "deepfriedmarshmallow.jit.FieldSerializer.serialize",
    "ديبفريدمارشمالو_جيت_فيلد_سيمبول_اسم": "deepfriedmarshmallow.jit.field_symbol_name",
    "ديبفريدمارشمالو_جيت_فيلد_ينلينير": "deepfriedmarshmallow.jit.FieldInliner",
    "ديبفريدمارشمالو_جيت_فيلد_ينلينير_ينلين": "deepfriedmarshmallow.jit.FieldInliner.inline",
    "ديبفريدمارشمالو_جيت_قاموس_سيرياليزير": "deepfriedmarshmallow.jit.DictSerializer",
    "ديبفريدمارشمالو_جيت_قاموس_سيرياليزير_سيرياليز": "deepfriedmarshmallow.jit.DictSerializer.serialize",
    "ديبفريدمارشمالو_جيت_مارشمالو_ذاكرة_مؤقتة_ستور": "deepfriedmarshmallow.jit.MarshmallowCacheStore",
    "ديبفريدمارشمالو_جيت_نص_ينلينير": "deepfriedmarshmallow.jit.StringInliner",
    "ديبفريدمارشمالو_جيت_نص_ينلينير_ينلين": "deepfriedmarshmallow.jit.StringInliner.inline",
    "ديبفريدمارشمالو_جيت_نيستيد_ينلينير": "deepfriedmarshmallow.jit.NestedInliner",
    "ديبفريدمارشمالو_جيت_نيستيد_ينلينير_ينلين": "deepfriedmarshmallow.jit.NestedInliner.inline",
    "ديبفريدمارشمالو_جيت_هيبريد_سيرياليزير": "deepfriedmarshmallow.jit.HybridSerializer",
    "ديبفريدمارشمالو_جيت_هيبريد_سيرياليزير_سيرياليز": "deepfriedmarshmallow.jit.HybridSerializer.serialize",
    "ديبفريدمارشمالو_جيت_ينستانك_سيرياليزير": "deepfriedmarshmallow.jit.InstanceSerializer",
    "ديبفريدمارشمالو_جيت_ينستانك_سيرياليزير_سيرياليز": "deepfriedmarshmallow.jit.InstanceSerializer.serialize",
    "ديبفريدمارشمالو_جيت_ينلينير_فور_فيلد": "deepfriedmarshmallow.jit.inliner_for_field",
    "ديبفريدمارشمالو_سجل_دومي_لوجير": "deepfriedmarshmallow.log.DummyLogger",
    "ديبفريدمارشمالو_سيرياليزير_جيت_ديسيرياليز": "deepfriedmarshmallow.serializer.JitDeserialize",
    "ديبفريدمارشمالو_سيرياليزير_جيت_ديسيرياليز_جينيرات_جيت_ميثود": "deepfriedmarshmallow.serializer.JitDeserialize.generate_jit_method",
    "ديبفريدمارشمالو_سيرياليزير_جيت_سيرياليز": "deepfriedmarshmallow.serializer.JitSerialize",
    "ديبفريدمارشمالو_سيرياليزير_جيت_سيرياليز_جينيرات_جيت_ميثود": "deepfriedmarshmallow.serializer.JitSerialize.generate_jit_method",
    "ديبفريدمارشمالو_سيرياليزير_جيت_ميثود_غلاف": "deepfriedmarshmallow.serializer.JitMethodWrapper",
    "ديبفريدمارشمالو_سيرياليزير_جيت_ميثود_غلاف_جينيرات_جيت_ميثود": "deepfriedmarshmallow.serializer.JitMethodWrapper.generate_jit_method",
    "ديبفريدمارشمالو_كومبات_هل_ستشيما_وفيريدين": "deepfriedmarshmallow.compat.is_schema_overridden",
    "ديبفريدمارشمالو_كومبات_هل_وفيريدين": "deepfriedmarshmallow.compat.is_overridden",
    "ديبفريدمارشمالو_ميكسين_جيت_ستشيما_ميكسين": "deepfriedmarshmallow.mixin.JitSchemaMixin",
    "ديبفريدمارشمالو_وتيلس_يندينتيد_نص": "deepfriedmarshmallow.utils.IndentedString",
    "ديبفريدمارشمالو_وتيلس_يندينتيد_نص_يندينت": "deepfriedmarshmallow.utils.IndentedString.indent",
    "ديبفريدمارشمالو_يمبورت_باتش_ديب_فري_مارشمالو": "deepfriedmarshmallow.import_patch.deep_fry_marshmallow",
    "ديبفريدمارشمالو_يمبورت_باتش_مارشمالو_يمبورت_ريبلاسير": "deepfriedmarshmallow.import_patch.MarshmallowImportReplacer",
    "ديبفريدمارشمالو_يمبورت_باتش_مارشمالو_يمبورت_ريبلاسير_إنشاء_مودول": "deepfriedmarshmallow.import_patch.MarshmallowImportReplacer.create_module",
    "ديبفريدمارشمالو_يمبورت_باتش_مارشمالو_يمبورت_ريبلاسير_باتش_مارشمالو_مودول": "deepfriedmarshmallow.import_patch.MarshmallowImportReplacer.patch_marshmallow_module",
    "ديبفريدمارشمالو_يمبورت_باتش_مارشمالو_يمبورت_ريبلاسير_جد_سبيك": "deepfriedmarshmallow.import_patch.MarshmallowImportReplacer.find_spec",
    "ديبفريدمارشمالو_يمبورت_باتش_مارشمالو_يمبورت_ريبلاسير_يكسيك_مودول": "deepfriedmarshmallow.import_patch.MarshmallowImportReplacer.exec_module",
}

DEEPFRIEDMARSHMALLOW_CONSTS = {
    "ديبفريدمارشمالو_جيت_FIELD_بروفيل_ينابليد": "deepfriedmarshmallow.jit.FIELD_PROFILE_ENABLED",
}

IMPORT_MODULES = ['deepfriedmarshmallow', 'deepfriedmarshmallow.compat', 'deepfriedmarshmallow.import_patch', 'deepfriedmarshmallow.jit', 'deepfriedmarshmallow.jit.plugins', 'deepfriedmarshmallow.log', 'deepfriedmarshmallow.mixin', 'deepfriedmarshmallow.patch', 'deepfriedmarshmallow.serializer', 'deepfriedmarshmallow.tests_dummy_plugin', 'deepfriedmarshmallow.utils']
IMPORT_CHECK = r"(?<![\w.])(?:deepfriedmarshmallow)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DEEPFRIEDMARSHMALLOW_HELP = [
    "# deepfriedmarshmallow - مكتبة deepfriedmarshmallow للغة APL",
]

_DEEPFRIEDMARSHMALLOW_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _deepfriedmarshmallow_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DEEPFRIEDMARSHMALLOW_CONSTS:
        return DEEPFRIEDMARSHMALLOW_CONSTS[word]
    if word in DEEPFRIEDMARSHMALLOW_FUNCS:
        return DEEPFRIEDMARSHMALLOW_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DEEPFRIEDMARSHMALLOW_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DEEPFRIEDMARSHMALLOW_TOKEN.sub(_deepfriedmarshmallow_replace, text)
