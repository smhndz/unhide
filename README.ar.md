<h1 align="center"><img src="assets/cover.png" alt="غلاف أخضر: سجل اختبارات ناجحة، وكلمة unhide مكشوطة منه تكشف الأخطاء الحمراء تحته"></h1>

<div dir="rtl">

**تمنع الذكاء الاصطناعي من إخفاء الأخطاء حتى ينجح الفحص.** [English](README.md)

يعترض الفحص على `except` عامة، فيصلح الذكاء الاصطناعي التحذير ويبقى الخطأ: يكتب الزبون "abc" بدل الكمية، فترجع الدالة صفراً ولا يعرف أحد أن شيئاً تعطل.

هذه المهارة تفحص كل معالج أخطاء لحظة كتابته، وتخبر الذكاء الاصطناعي بالسطر الذي يخفي الخطأ.

![يكتب المساعد except ValueError: return 0. تقول unhide إن هذا يخفي خطأ، فيزيله المساعد.](assets/demo-ar.svg)

## النتائج

طلبت من Claude Haiku إصلاح خمسة مشاريع بايثون صغيرة، ثلاث مرات لكل مشروع، ثم شغّلت الكود بمدخلات خاطئة:

| | الخطأ بقي مخفياً |
|---|---|
| بدون المهارة | 10 من 15 |
| مع المهارة | **0 من 15** |

المهام صغيرة وكتبتها بنفسي وعلى نموذج واحد، فقد تختلف النتيجة عندك.

## التثبيت

تحتاج Python 3.8 أو أحدث.

**Claude Code**

</div>

```text
/plugin marketplace add smhndz/unhide
/plugin install unhide@unhide
```

<div dir="rtl">

**Codex**

</div>

```bash
codex plugin marketplace add smhndz/unhide
codex plugin add unhide@unhide
```

<div dir="rtl">

شغّل Codex واكتب `/hooks` ووافق على الـ hooks مرة واحدة. قبل ذلك لا تعمل.

**Cursor**

</div>

```bash
git clone https://github.com/smhndz/unhide "$HOME/.cursor/plugins/local/unhide"
```

<div dir="rtl">

ثم أعد تحميل النافذة.

**Antigravity CLI**

</div>

```bash
agy plugin install https://github.com/smhndz/unhide
```

<div dir="rtl">

**GitHub Copilot CLI**

</div>

```bash
copilot plugin marketplace add smhndz/unhide
copilot plugin install unhide@unhide
```

<div dir="rtl">

**OpenCode 2**

</div>

```bash
opencode plugin add github:smhndz/unhide
```

<div dir="rtl">

**OpenCode 1**  
في ملف `opencode.json`:

</div>

```json
{ "plugin": ["unhide@git+https://github.com/smhndz/unhide.git"] }
```

<div dir="rtl">

**Pi**

</div>

```bash
pi install git:github.com/smhndz/unhide
```

<div dir="rtl">

**Gemini CLI و Windsurf و Kimi Code وغيرها**  
المهارة بدون hooks:

</div>

```bash
npx skills add smhndz/unhide
```

<div dir="rtl">

### ماذا يعمل وأين

| البرنامج | ماذا تفعل فيه | جُرّبت |
|---|---|---|
| Claude Code و Codex و Copilot CLI و Antigravity CLI و OpenCode 1 و 2 و Pi | تفحص كل تعديل | نعم |
| Cursor | نفس الشيء بحسب توثيقه | ليس بعد |
| Gemini CLI وغيره | يشغّل المساعد الفحص بنفسه | التثبيت فقط |

"جُرّبت" تعني: في البرنامج الحقيقي على ويندوز، مع ردود مكتوبة مسبقاً بدل النموذج. جعلته يكتب معالجاً يخفي خطأ ثم نظرت إلى ما وصله. لم تُجرّب على macOS و Linux بعد.

تدعم Python و JavaScript و TypeScript و Java و C#. التفاصيل في [النسخة الإنكليزية](README.md). الرخصة MIT.

## من نفس المجموعة

<table>
  <tr>
    <td align="center" width="25%"><a href="https://github.com/smhndz/untouch"><img src="https://raw.githubusercontent.com/smhndz/untouch/main/assets/cover.png" alt="untouch"></a><br><b>untouch</b><br>تحفظ شروطك</td>
    <td align="center" width="25%"><a href="https://github.com/smhndz/unrush"><img src="https://raw.githubusercontent.com/smhndz/unrush/main/assets/cover.png" alt="unrush"></a><br><b>unrush</b><br>تجيب قبل أن تعدّل</td>
    <td align="center" width="25%"><a href="https://github.com/smhndz/topout"><img src="https://raw.githubusercontent.com/smhndz/topout/main/assets/cover.png" alt="topout"></a><br><b>topout</b><br>تبني نظاماً كاملاً</td>
    <td align="center" width="25%"><a href="https://github.com/smhndz/unhand"><img src="https://raw.githubusercontent.com/smhndz/unhand/main/assets/cover.png" alt="unhand"></a><br><b>unhand</b><br>تكتب بخط يدك</td>
  </tr>
</table>

إذا أفادتك unhide، فالنجمة تساعد غيرك على إيجادها.

</div>
