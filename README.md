# مكتبة misaki للغة APL

مكتبة misaki للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `misaki`.

## التثبيت

```
عمار مكتبة تحميل misaki
```

أو من داخل مشروعك:

```apl
استورد misaki
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `misaki`، فلازم تكون متسطبة:

```
pip install misaki
```

## الكلمات اللي بتضيفها

**80 عنصراً عربياً** (الدوال: 73، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ميساكي_ترانسكريبتيون_ابلي_تون` | `misaki.transcription.apply_tone` | دالة |
| `ميساكي_ترانسكريبتيون_بينين_إلى_يبا` | `misaki.transcription.pinyin_to_ipa` | دالة |
| `ميساكي_ترانسكريبتيون_جلب_تون` | `misaki.transcription.get_tone` | دالة |
| `ميساكي_ترانسكريبتيون_جلب_سيلابيك_كونسونانت` | `misaki.transcription.get_syllabic_consonant` | دالة |
| `ميساكي_ترانسكريبتيون_جلب_فينالس` | `misaki.transcription.get_finals` | دالة |
| `ميساكي_ترانسكريبتيون_جلب_ينتيرجيكتيون` | `misaki.transcription.get_interjection` | دالة |
| `ميساكي_ترانسكريبتيون_جلب_ينيتيالس` | `misaki.transcription.get_initials` | دالة |
| `ميساكي_توكين_M_توكين` | `misaki.token.MToken` | دالة |
| `ميساكي_تون_ساندهي_تون_ساندهي` | `misaki.tone_sandhi.ToneSandhi` | دالة |
| `ميساكي_تون_ساندهي_تون_ساندهي_بر_ميرج_فور_موديفي` | `misaki.tone_sandhi.ToneSandhi.pre_merge_for_modify` | دالة |
| `ميساكي_تون_ساندهي_تون_ساندهي_موديفيد_تون` | `misaki.tone_sandhi.ToneSandhi.modified_tone` | دالة |
| `ميساكي_زه_نورماليزاتيون_تشرونولوجي_ريبلاك_تاريخ` | `misaki.zh_normalization.chronology.replace_date` | دالة |
| `ميساكي_زه_نورماليزاتيون_تشرونولوجي_ريبلاك_تاريخ_2` | `misaki.zh_normalization.chronology.replace_date2` | دالة |
| `ميساكي_زه_نورماليزاتيون_تشرونولوجي_ريبلاك_وقت` | `misaki.zh_normalization.chronology.replace_time` | دالة |
| `ميساكي_زه_نورماليزاتيون_حرف_كونفيرت_ترانديتيونال_إلى_سيمبليفيد` | `misaki.zh_normalization.char_convert.tranditional_to_simplified` | دالة |
| `ميساكي_زه_نورماليزاتيون_حرف_كونفيرت_سيمبليفيد_إلى_تراديتيونال` | `misaki.zh_normalization.char_convert.simplified_to_traditional` | دالة |
| `ميساكي_زه_نورماليزاتيون_فونيكود_ريبلاك_فون` | `misaki.zh_normalization.phonecode.replace_phone` | دالة |
| `ميساكي_زه_نورماليزاتيون_فونيكود_ريبلاك_موبيل` | `misaki.zh_normalization.phonecode.replace_mobile` | دالة |
| `ميساكي_زه_نورماليزاتيون_فونيكود_فون_2_نص` | `misaki.zh_normalization.phonecode.phone2str` | دالة |
| `ميساكي_زه_نورماليزاتيون_كوانتيفير_ريبلاك_تيمبيراتور` | `misaki.zh_normalization.quantifier.replace_temperature` | دالة |
| `ميساكي_زه_نورماليزاتيون_كوانتيفير_ريبلاك_ميسور` | `misaki.zh_normalization.quantifier.replace_measure` | دالة |
| `ميساكي_زه_نورماليزاتيون_نص_نورماليزاتيون_نص_نورماليزير` | `misaki.zh_normalization.text_normalization.TextNormalizer` | دالة |
| `ميساكي_زه_نورماليزاتيون_نص_نورماليزاتيون_نص_نورماليزير_نورماليز` | `misaki.zh_normalization.text_normalization.TextNormalizer.normalize` | دالة |
| `ميساكي_زه_نورماليزاتيون_نص_نورماليزاتيون_نص_نورماليزير_نورماليز_سينتينك` | `misaki.zh_normalization.text_normalization.TextNormalizer.normalize_sentence` | دالة |
| `ميساكي_زه_نورماليزاتيون_نوم_ريبلاك_افتراضي_نوم` | `misaki.zh_normalization.num.replace_default_num` | دالة |
| `ميساكي_زه_نورماليزاتيون_نوم_ريبلاك_بوسيتيف_كوانتيفير` | `misaki.zh_normalization.num.replace_positive_quantifier` | دالة |
| `ميساكي_زه_نورماليزاتيون_نوم_ريبلاك_بيرسينتاج` | `misaki.zh_normalization.num.replace_percentage` | دالة |
| `ميساكي_زه_نورماليزاتيون_نوم_ريبلاك_رقم` | `misaki.zh_normalization.num.replace_number` | دالة |
| `ميساكي_زه_نورماليزاتيون_نوم_ريبلاك_فراك` | `misaki.zh_normalization.num.replace_frac` | دالة |
| `ميساكي_زه_نورماليزاتيون_نوم_ريبلاك_مدى` | `misaki.zh_normalization.num.replace_range` | دالة |
| `ميساكي_زه_نورماليزاتيون_نوم_ريبلاك_نيجاتيف_نوم` | `misaki.zh_normalization.num.replace_negative_num` | دالة |
| `ميساكي_زه_نورماليزاتيون_نوم_فيرباليز_ديجيت` | `misaki.zh_normalization.num.verbalize_digit` | دالة |
| `ميساكي_زه_نورماليزاتيون_نوم_فيرباليز_كاردينال` | `misaki.zh_normalization.num.verbalize_cardinal` | دالة |
| `ميساكي_زه_نورماليزاتيون_نوم_نوم_2_نص` | `misaki.zh_normalization.num.num2str` | دالة |
| `ميساكي_نوم_2_كانا_احذف_سباسيس` | `misaki.num2kana.remove_spaces` | دالة |
| `ميساكي_نوم_2_كانا_دو_كانجي_كونفيرت` | `misaki.num2kana.do_kanji_convert` | دالة |
| `ميساكي_نوم_2_كانا_دو_كونفيرت` | `misaki.num2kana.do_convert` | دالة |
| `ميساكي_نوم_2_كانا_طول_تو` | `misaki.num2kana.len_two` | دالة |
| `ميساكي_نوم_2_كانا_طول_ثري` | `misaki.num2kana.len_three` | دالة |
| `ميساكي_نوم_2_كانا_طول_فاور` | `misaki.num2kana.len_four` | دالة |
| `ميساكي_نوم_2_كانا_طول_كس` | `misaki.num2kana.len_x` | دالة |
| `ميساكي_نوم_2_كانا_طول_واحد` | `misaki.num2kana.len_one` | دالة |
| `ميساكي_نوم_2_كانا_قسّم_بوينت` | `misaki.num2kana.split_Point` | دالة |
| `ميساكي_نوم_2_كانا_كونفيرت` | `misaki.num2kana.Convert` | دالة |
| `ميساكي_نوم_2_كانا_كونفيرت_كانجي` | `misaki.num2kana.ConvertKanji` | دالة |
| `ميساكي_ين_G2P` | `misaki.en.G2P` | دالة |
| `ميساكي_ين_G2P_بريبروسيس` | `misaki.en.G2P.preprocess` | دالة |
| `ميساكي_ين_G2P_توكين_كونتيكست` | `misaki.en.G2P.token_context` | دالة |
| `ميساكي_ين_G2P_توكينيز` | `misaki.en.G2P.tokenize` | دالة |
| `ميساكي_ين_G2P_ريتوكينيز` | `misaki.en.G2P.retokenize` | دالة |
| `ميساكي_ين_G2P_ريسولف_توكينس` | `misaki.en.G2P.resolve_tokens` | دالة |
| `ميساكي_ين_G2P_فولد_يسار` | `misaki.en.G2P.fold_left` | دالة |
| `ميساكي_ين_ابلي_ستريس` | `misaki.en.apply_stress` | دالة |
| `ميساكي_ين_توكين_كونتيكست` | `misaki.en.TokenContext` | دالة |
| `ميساكي_ين_ستريس_ويغت` | `misaki.en.stress_weight` | دالة |
| `ميساكي_ين_ليكسيكون` | `misaki.en.Lexicon` | دالة |
| `ميساكي_ين_ليكسيكون_ألحق_كورينسي` | `misaki.en.Lexicon.append_currency` | دالة |
| `ميساكي_ين_ليكسيكون_جرو_ديكتيوناري` | `misaki.en.Lexicon.grow_dictionary` | دالة |
| `ميساكي_ين_ليكسيكون_جلب_NNP` | `misaki.en.Lexicon.get_NNP` | دالة |
| `ميساكي_ين_ليكسيكون_جلب_بارينت_تاج` | `misaki.en.Lexicon.get_parent_tag` | دالة |
| `ميساكي_ين_ليكسيكون_جلب_رقم` | `misaki.en.Lexicon.get_number` | دالة |
| `ميساكي_ين_ليكسيكون_جلب_سبيسيال_كاس` | `misaki.en.Lexicon.get_special_case` | دالة |
| `ميساكي_ين_ليكسيكون_جلب_كلمة` | `misaki.en.Lexicon.get_word` | دالة |
| `ميساكي_ين_ليكسيكون_ستيم_س` | `misaki.en.Lexicon.stem_s` | دالة |
| `ميساكي_ين_ليكسيكون_ستيم_يد` | `misaki.en.Lexicon.stem_ed` | دالة |
| `ميساكي_ين_ليكسيكون_ستيم_ينج` | `misaki.en.Lexicon.stem_ing` | دالة |
| `ميساكي_ين_ليكسيكون_لوكوب` | `misaki.en.Lexicon.lookup` | دالة |
| `ميساكي_ين_ليكسيكون_نوميريك_يف_نيديد` | `misaki.en.Lexicon.numeric_if_needed` | دالة |
| `ميساكي_ين_ليكسيكون_هل_رقم` | `misaki.en.Lexicon.is_number` | دالة |
| `ميساكي_ين_ليكسيكون_هل_كنون` | `misaki.en.Lexicon.is_known` | دالة |
| `ميساكي_ين_ليكسيكون_هل_كورينسي` | `misaki.en.Lexicon.is_currency` | دالة |
| `ميساكي_ين_ميرج_توكينس` | `misaki.en.merge_tokens` | دالة |
| `ميساكي_ين_هل_ديجيت` | `misaki.en.is_digit` | دالة |
| `ميساكي_تون_ساندهي_BU` | `misaki.tone_sandhi.BU` | ثابت |
| `ميساكي_تون_ساندهي_YI` | `misaki.tone_sandhi.YI` | ثابت |
| `ميساكي_زه_نورماليزاتيون_كونستانتس_سوبورت_UCS4` | `misaki.zh_normalization.constants.SUPPORT_UCS4` | ثابت |
| `ميساكي_زه_نورماليزاتيون_نوم_COM_كوانتيفيرس` | `misaki.zh_normalization.num.COM_QUANTIFIERS` | ثابت |
| `ميساكي_ين_بريماري_ستريس` | `misaki.en.PRIMARY_STRESS` | ثابت |
| `ميساكي_ين_ستريسيس` | `misaki.en.STRESSES` | ثابت |
| `ميساكي_ين_سيكونداري_ستريس` | `misaki.en.SECONDARY_STRESS` | ثابت |
