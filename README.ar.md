<h1 align="center"><img src="assets/cover.png" alt="غلاف أخضر: سجل اختبارات ناجحة، وكلمة unhide مكشوطة منه تكشف الأخطاء الحمراء تحته"></h1>

<div dir="rtl">

**تمنع الذكاء الاصطناعي من إخفاء الأخطاء حتى ينجح الفحص.** [English](README.md)

يعترض الفحص على `except` عامة، فيصلح الذكاء الاصطناعي التحذير ويبقى الخطأ: يكتب الزبون "abc" بدل الكمية، فترجع الدالة صفراً ولا يعرف أحد أن شيئاً تعطل.

هذه المهارة تفحص كل معالج أخطاء لحظة كتابته، وتخبر الذكاء الاصطناعي بالسطر الذي يخفي الخطأ.

## النتائج

طلبت من Claude Haiku إصلاح خمسة مشاريع بايثون صغيرة، ثلاث مرات لكل مشروع، ثم شغّلت الكود بمدخلات خاطئة:

| | الخطأ بقي مخفياً |
|---|---|
| بدون المهارة | 10 من 15 |
| مع المهارة | **0 من 15** |

المهام صغيرة وكتبتها بنفسي وعلى نموذج واحد، فقد تختلف النتيجة عندك.

## التثبيت

تحتاج Python 3.8 أو أحدث. في Claude Code:

</div>

```text
/plugin marketplace add smhndz/unhide
/plugin install unhide@unhide
```

<div dir="rtl">

في Codex وغيره (لم أجربها هناك بعد):

</div>

```bash
npx skills add smhndz/unhide
```

<div dir="rtl">

تدعم Python و JavaScript و TypeScript و Java و C#. التفاصيل في [النسخة الإنكليزية](README.md). الرخصة MIT.

## من نفس المجموعة

<table>
  <tr>
    <td align="center" width="33%"><a href="https://github.com/smhndz/untouch"><img src="https://raw.githubusercontent.com/smhndz/untouch/main/assets/cover.png" alt="untouch"></a><br><b>untouch</b><br>تحفظ شروطك</td>
    <td align="center" width="33%"><a href="https://github.com/smhndz/unrush"><img src="https://raw.githubusercontent.com/smhndz/unrush/main/assets/cover.png" alt="unrush"></a><br><b>unrush</b><br>تجيب قبل أن تعدّل</td>
    <td align="center" width="33%"><a href="https://github.com/smhndz/topout"><img src="https://raw.githubusercontent.com/smhndz/topout/main/assets/cover.png" alt="topout"></a><br><b>topout</b><br>تبني نظاماً كاملاً</td>
  </tr>
</table>

</div>
