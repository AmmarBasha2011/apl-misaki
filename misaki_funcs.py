"""مولّد تلقائياً — مكتبة misaki لـ APL.

مكتبة misaki للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية misaki، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MISAKI_FUNCS = {
    "ميساكي_ترانسكريبتيون_ابلي_تون": "misaki.transcription.apply_tone",
    "ميساكي_ترانسكريبتيون_بينين_إلى_يبا": "misaki.transcription.pinyin_to_ipa",
    "ميساكي_ترانسكريبتيون_جلب_تون": "misaki.transcription.get_tone",
    "ميساكي_ترانسكريبتيون_جلب_سيلابيك_كونسونانت": "misaki.transcription.get_syllabic_consonant",
    "ميساكي_ترانسكريبتيون_جلب_فينالس": "misaki.transcription.get_finals",
    "ميساكي_ترانسكريبتيون_جلب_ينتيرجيكتيون": "misaki.transcription.get_interjection",
    "ميساكي_ترانسكريبتيون_جلب_ينيتيالس": "misaki.transcription.get_initials",
    "ميساكي_توكين_M_توكين": "misaki.token.MToken",
    "ميساكي_تون_ساندهي_تون_ساندهي": "misaki.tone_sandhi.ToneSandhi",
    "ميساكي_تون_ساندهي_تون_ساندهي_بر_ميرج_فور_موديفي": "misaki.tone_sandhi.ToneSandhi.pre_merge_for_modify",
    "ميساكي_تون_ساندهي_تون_ساندهي_موديفيد_تون": "misaki.tone_sandhi.ToneSandhi.modified_tone",
    "ميساكي_زه_نورماليزاتيون_تشرونولوجي_ريبلاك_تاريخ": "misaki.zh_normalization.chronology.replace_date",
    "ميساكي_زه_نورماليزاتيون_تشرونولوجي_ريبلاك_تاريخ_2": "misaki.zh_normalization.chronology.replace_date2",
    "ميساكي_زه_نورماليزاتيون_تشرونولوجي_ريبلاك_وقت": "misaki.zh_normalization.chronology.replace_time",
    "ميساكي_زه_نورماليزاتيون_حرف_كونفيرت_ترانديتيونال_إلى_سيمبليفيد": "misaki.zh_normalization.char_convert.tranditional_to_simplified",
    "ميساكي_زه_نورماليزاتيون_حرف_كونفيرت_سيمبليفيد_إلى_تراديتيونال": "misaki.zh_normalization.char_convert.simplified_to_traditional",
    "ميساكي_زه_نورماليزاتيون_فونيكود_ريبلاك_فون": "misaki.zh_normalization.phonecode.replace_phone",
    "ميساكي_زه_نورماليزاتيون_فونيكود_ريبلاك_موبيل": "misaki.zh_normalization.phonecode.replace_mobile",
    "ميساكي_زه_نورماليزاتيون_فونيكود_فون_2_نص": "misaki.zh_normalization.phonecode.phone2str",
    "ميساكي_زه_نورماليزاتيون_كوانتيفير_ريبلاك_تيمبيراتور": "misaki.zh_normalization.quantifier.replace_temperature",
    "ميساكي_زه_نورماليزاتيون_كوانتيفير_ريبلاك_ميسور": "misaki.zh_normalization.quantifier.replace_measure",
    "ميساكي_زه_نورماليزاتيون_نص_نورماليزاتيون_نص_نورماليزير": "misaki.zh_normalization.text_normalization.TextNormalizer",
    "ميساكي_زه_نورماليزاتيون_نص_نورماليزاتيون_نص_نورماليزير_نورماليز": "misaki.zh_normalization.text_normalization.TextNormalizer.normalize",
    "ميساكي_زه_نورماليزاتيون_نص_نورماليزاتيون_نص_نورماليزير_نورماليز_سينتينك": "misaki.zh_normalization.text_normalization.TextNormalizer.normalize_sentence",
    "ميساكي_زه_نورماليزاتيون_نوم_ريبلاك_افتراضي_نوم": "misaki.zh_normalization.num.replace_default_num",
    "ميساكي_زه_نورماليزاتيون_نوم_ريبلاك_بوسيتيف_كوانتيفير": "misaki.zh_normalization.num.replace_positive_quantifier",
    "ميساكي_زه_نورماليزاتيون_نوم_ريبلاك_بيرسينتاج": "misaki.zh_normalization.num.replace_percentage",
    "ميساكي_زه_نورماليزاتيون_نوم_ريبلاك_رقم": "misaki.zh_normalization.num.replace_number",
    "ميساكي_زه_نورماليزاتيون_نوم_ريبلاك_فراك": "misaki.zh_normalization.num.replace_frac",
    "ميساكي_زه_نورماليزاتيون_نوم_ريبلاك_مدى": "misaki.zh_normalization.num.replace_range",
    "ميساكي_زه_نورماليزاتيون_نوم_ريبلاك_نيجاتيف_نوم": "misaki.zh_normalization.num.replace_negative_num",
    "ميساكي_زه_نورماليزاتيون_نوم_فيرباليز_ديجيت": "misaki.zh_normalization.num.verbalize_digit",
    "ميساكي_زه_نورماليزاتيون_نوم_فيرباليز_كاردينال": "misaki.zh_normalization.num.verbalize_cardinal",
    "ميساكي_زه_نورماليزاتيون_نوم_نوم_2_نص": "misaki.zh_normalization.num.num2str",
    "ميساكي_نوم_2_كانا_احذف_سباسيس": "misaki.num2kana.remove_spaces",
    "ميساكي_نوم_2_كانا_دو_كانجي_كونفيرت": "misaki.num2kana.do_kanji_convert",
    "ميساكي_نوم_2_كانا_دو_كونفيرت": "misaki.num2kana.do_convert",
    "ميساكي_نوم_2_كانا_طول_تو": "misaki.num2kana.len_two",
    "ميساكي_نوم_2_كانا_طول_ثري": "misaki.num2kana.len_three",
    "ميساكي_نوم_2_كانا_طول_فاور": "misaki.num2kana.len_four",
    "ميساكي_نوم_2_كانا_طول_كس": "misaki.num2kana.len_x",
    "ميساكي_نوم_2_كانا_طول_واحد": "misaki.num2kana.len_one",
    "ميساكي_نوم_2_كانا_قسّم_بوينت": "misaki.num2kana.split_Point",
    "ميساكي_نوم_2_كانا_كونفيرت": "misaki.num2kana.Convert",
    "ميساكي_نوم_2_كانا_كونفيرت_كانجي": "misaki.num2kana.ConvertKanji",
    "ميساكي_ين_G2P": "misaki.en.G2P",
    "ميساكي_ين_G2P_بريبروسيس": "misaki.en.G2P.preprocess",
    "ميساكي_ين_G2P_توكين_كونتيكست": "misaki.en.G2P.token_context",
    "ميساكي_ين_G2P_توكينيز": "misaki.en.G2P.tokenize",
    "ميساكي_ين_G2P_ريتوكينيز": "misaki.en.G2P.retokenize",
    "ميساكي_ين_G2P_ريسولف_توكينس": "misaki.en.G2P.resolve_tokens",
    "ميساكي_ين_G2P_فولد_يسار": "misaki.en.G2P.fold_left",
    "ميساكي_ين_ابلي_ستريس": "misaki.en.apply_stress",
    "ميساكي_ين_توكين_كونتيكست": "misaki.en.TokenContext",
    "ميساكي_ين_ستريس_ويغت": "misaki.en.stress_weight",
    "ميساكي_ين_ليكسيكون": "misaki.en.Lexicon",
    "ميساكي_ين_ليكسيكون_ألحق_كورينسي": "misaki.en.Lexicon.append_currency",
    "ميساكي_ين_ليكسيكون_جرو_ديكتيوناري": "misaki.en.Lexicon.grow_dictionary",
    "ميساكي_ين_ليكسيكون_جلب_NNP": "misaki.en.Lexicon.get_NNP",
    "ميساكي_ين_ليكسيكون_جلب_بارينت_تاج": "misaki.en.Lexicon.get_parent_tag",
    "ميساكي_ين_ليكسيكون_جلب_رقم": "misaki.en.Lexicon.get_number",
    "ميساكي_ين_ليكسيكون_جلب_سبيسيال_كاس": "misaki.en.Lexicon.get_special_case",
    "ميساكي_ين_ليكسيكون_جلب_كلمة": "misaki.en.Lexicon.get_word",
    "ميساكي_ين_ليكسيكون_ستيم_س": "misaki.en.Lexicon.stem_s",
    "ميساكي_ين_ليكسيكون_ستيم_يد": "misaki.en.Lexicon.stem_ed",
    "ميساكي_ين_ليكسيكون_ستيم_ينج": "misaki.en.Lexicon.stem_ing",
    "ميساكي_ين_ليكسيكون_لوكوب": "misaki.en.Lexicon.lookup",
    "ميساكي_ين_ليكسيكون_نوميريك_يف_نيديد": "misaki.en.Lexicon.numeric_if_needed",
    "ميساكي_ين_ليكسيكون_هل_رقم": "misaki.en.Lexicon.is_number",
    "ميساكي_ين_ليكسيكون_هل_كنون": "misaki.en.Lexicon.is_known",
    "ميساكي_ين_ليكسيكون_هل_كورينسي": "misaki.en.Lexicon.is_currency",
    "ميساكي_ين_ميرج_توكينس": "misaki.en.merge_tokens",
    "ميساكي_ين_هل_ديجيت": "misaki.en.is_digit",
}

MISAKI_CONSTS = {
    "ميساكي_تون_ساندهي_BU": "misaki.tone_sandhi.BU",
    "ميساكي_تون_ساندهي_YI": "misaki.tone_sandhi.YI",
    "ميساكي_زه_نورماليزاتيون_كونستانتس_سوبورت_UCS4": "misaki.zh_normalization.constants.SUPPORT_UCS4",
    "ميساكي_زه_نورماليزاتيون_نوم_COM_كوانتيفيرس": "misaki.zh_normalization.num.COM_QUANTIFIERS",
    "ميساكي_ين_بريماري_ستريس": "misaki.en.PRIMARY_STRESS",
    "ميساكي_ين_ستريسيس": "misaki.en.STRESSES",
    "ميساكي_ين_سيكونداري_ستريس": "misaki.en.SECONDARY_STRESS",
}

IMPORT_MODULES = ['misaki', 'misaki.en', 'misaki.num2kana', 'misaki.token', 'misaki.tone_sandhi', 'misaki.transcription', 'misaki.zh_normalization.char_convert', 'misaki.zh_normalization.chronology', 'misaki.zh_normalization.constants', 'misaki.zh_normalization.num', 'misaki.zh_normalization.phonecode', 'misaki.zh_normalization.quantifier', 'misaki.zh_normalization.text_normalization']
IMPORT_CHECK = r"(?<![\w.])(?:misaki)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MISAKI_HELP = [
    "# misaki - مكتبة misaki للغة APL",
]

_MISAKI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _misaki_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MISAKI_CONSTS:
        return MISAKI_CONSTS[word]
    if word in MISAKI_FUNCS:
        return MISAKI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MISAKI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MISAKI_TOKEN.sub(_misaki_replace, text)
