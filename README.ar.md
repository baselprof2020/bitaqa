# بطاقة (bitaqa)

حوّل أي نص عربي — حكمة، إعلان، أو عرض من محلك — إلى **بطاقة مصوّرة مصممة
بشكل جميل** وجاهزة للنشر على فيسبوك وواتساب وإنستجرام. الحروف العربية
بتتشكّل وبتتظبط من اليمين لليسار بشكل صحيح كل مرة.

![قبل وبعد: حروف عربية مقطّعة ومعكوسة من غير تشكيل، وبطاقة bitaqa مظبوطة](https://raw.githubusercontent.com/baselprof2020/bitaqa/main/samples/before-after.png)

| عرض محل (`midnight`) | حكمة (`teal`) | ستوري (`sunset`) |
|---|---|---|
| ![نموذج بطاقة عرض](https://raw.githubusercontent.com/baselprof2020/bitaqa/main/samples/sample-offer.png) | ![نموذج بطاقة حكمة](https://raw.githubusercontent.com/baselprof2020/bitaqa/main/samples/sample-quote.png) | ![نموذج بطاقة ستوري](https://raw.githubusercontent.com/baselprof2020/bitaqa/main/samples/sample-story.png) |

## التثبيت

```
pip install bitaqa
```

## استخدام سريع

```python
from bitaqa import make_card

make_card(
    "خصم ٢٥٪ على كل منتجات الألبان",
    output="offer.png",
    theme="midnight",
    size="post",
    subtitle="البحيرى ماركت",
)
```

## من سطر الأوامر

```
bitaqa "خير الكلام ما قلّ ودلّ" -o quote.png --theme teal --subtitle "حكمة عربية"
```

## المقاسات

- `post` — ‏1080×1080 للمنشورات
- `story` — ‏1080×1920 للستوري والحالات
- `wide` — ‏1200×627 للأغلفة ومعاينات الروابط

## الثيمات

- `midnight` — كحلي غامق ونص ذهبي
- `teal` — أخضر مزرقّ غامق ونص كريمي
- `sunset` — تدرّج بنفسجي لبرتقالي ونص أبيض
- `sand` — بيج فاتح ونص بني غامق

الخط العربي (Cairo) مدمج داخل الحزمة برخصة SIL OFL 1.1، فمش محتاج تظبط
أي خطوط بنفسك.

## الرخصة

MIT — Copyright (c) 2026 Mahmoud El-Beheiry.
