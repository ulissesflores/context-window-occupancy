<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-he-dark.svg">
  <img src="assets/brand/banner-he-light.svg" alt="תפוסת חלון ההקשר: ב-720 תאים סינתטיים שנרשמו מראש, סימן השינוי ב-AUC תאם את הצורה הסגורה ב-2,011 מתוך 2,011 השוואות שנבדקו (0 אי-התאמות)">
</picture>

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · [Italiano](README.it.md) · **עברית**

**במודל גאוסי נוזלי עם קורא אופטימלי (הנחות ⁦(i)–(v)⁩), כאשר חלון בעל מספר קבוע של טוקנים
כבר רווי לפני הגעת מקור אירועים חדש, הוספת מקור בעל קצב הגעה חיובי שכושר ההפרדה שלו לטוקן
⁦`ρ_S = d_S²/k_S`⁩ נמוך מהממוצע המשוקלל לפי תפוסה ⁦`ρ̄`⁩ מורידה את התקרה
של ה-AUC של כל קורא של חלון זה.**

[![Code: Apache-2.0](https://img.shields.io/badge/code-Apache--2.0-blue.svg)](LICENSE)
[![Content: CC BY 4.0](https://img.shields.io/badge/content-CC%20BY%204.0-lightgrey.svg)](LICENSES/CC-BY-4.0.txt)
[![Python](https://img.shields.io/badge/python-%E2%89%A53.12-blue.svg)](.github/workflows/ci.yml)
[![Tests](https://img.shields.io/badge/tests-published_numbers_asserted-brightgreen.svg)](tests/test_paper_numbers.py)
[![Provenance](https://img.shields.io/badge/reproducible-SHA--256_chain-success.svg)](REPRODUCIBILITY.md)
[![Pre-registered](https://img.shields.io/badge/simulations-pre--registered-informational.svg)](data/prereg/)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18562/badge)](https://www.bestpractices.dev/projects/18562)

הגרסה האחרונה בארכיון ⁦`0.1.0`⁩, ⁦2026-09-28⁩ (העץ הזה הוא ⁦0.1.1⁩, שלא פורסמה) · [גרסה ב-GitHub](https://github.com/ulissesflores/context-window-occupancy/releases/tag/v0.1.0) · DOI ⁦[10.5281/zenodo.23022566](https://doi.org/10.5281/zenodo.23022566)⁩

</div>

> [!IMPORTANT]
> **ממצא.** בשחזור סינתטי שנרשם מראש (⁦720⁩ תאים, ⁦`N = 200,000`⁩ משתמשים לכל צירוף ולכל זרע,
> ⁦5⁩ זרעים אקראיים), סימן השינוי הממוצע ב-AUC על פני חמשת הזרעים עם הוספת מקור תאם את הצורה הסגורה בכל
> השוואה שנבדקה: **⁦0⁩ אי-התאמות מתוך ⁦2,011⁩** (⁦149⁩ נוספות היו מתחת לגודל האפקט המזערי שנרשם מראש
> ונשארו מחוץ למבחן הסימן; אף השוואה אחרת לא הוחרגה). מבחן שהחיל בפועל תקציב טוקנים בעלות אירוע לא אחידה
> עמד בקריטריון הסימן ב-**⁦8⁩ מתוך ⁦8⁩ תאים (⁦40⁩ מתוך ⁦40⁩ סימנים ברמת הזרע, ⁦0⁩ מקרי שוויון)** ובקריטריון
> הרמה ב-**⁦16⁩ מתוך ⁦16⁩ צירופים** (סטייה מרבית של ⁦0.0019⁩ AUC), לרבות
> זוג במשטר מעורב שבו שינוי הקצב של המקור החדש בלבד הופך את הסימן.

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-he-dark.svg">
  <img src="assets/brand/cards-he-light.svg" alt="ארבעה ממצאים: ב-0 מתוך 2,011 השוואות סימנים שנבדקו נמצאה אי-התאמה לצורה הסגורה; ב-8 מתוך 8 תאי תקציב הטוקנים הסימן תואם; סטיית AUC מרבית של 0.0019; אומדן של פי 3.9 עסקאות לחלון הקשר בקידוד קומפקטי">
</picture>
</p>

מאגר זה הוא החבילה הנלווית לחקר מקרה טכני של **nuFormer**, מודל הבסיס לעסקאות
של Nubank שתיארו Braithwaite ואחרים (⁦2025⁩,
[⁦arXiv:2507.23267⁩](https://arxiv.org/abs/2507.23267); נקרא בגרסה ⁦2⁩, שהוגשה ב-⁦2026-08-10⁩,
[⁦arXiv:2507.23267v2⁩](https://arxiv.org/abs/2507.23267v2)), ושל הפלטפורמה שסביבו. החבילה כוללת את
המודל בצורה סגורה, שש הסימולציות שנרשמו מראש (שחזור הדחיקה, מבחן שמחיל בפועל
תקציב טוקנים וארבע משפחות המשך), אומדני סדרי הגודל ומרשם הטענות
שעליהם מתבסס חקר המקרה. הטקסט של חקר המקרה אינו חלק מחבילה זו.

## תרומת העבודה

1. **צורה סגורה לחלון בעל מספר קבוע של טוקנים.** כשהחלון רווי, כושר ההפרדה שלו הוא
   ⁦`Δ² = K·Σ_s φ_s ρ_s`⁩: החלון מקצה קיבולת לפי תפוסה ⁦`φ_s = λ_s k_s / Σ_r λ_r k_r`⁩,
   ואילו הערך נובע מכושר ההפרדה לטוקן ⁦`ρ_s = d_s²/k_s`⁩. מכך ומהנוסחה הכללית
   של המודל הנוזלי ⁦`h = min(T, K/Σλk)`⁩ נובעים סף קבלה במשטר הרווי
   (מסקנה ⁦1⁩), סף נמוך יותר ⁦`θ·ρ̄`⁩ במשטר המעורב, כאשר
   ⁦`θ = W_R·(T·W′ − K) / (K·λ_S k_S) ∈ [0, 1)`⁩, ובו ⁦`W_R = Σ_R λ_r k_r`⁩ הוא קצב הגעת הטוקנים
   בתערובת הנוכחית ⁦`R`⁩ ו-⁦`W′`⁩ הוא אותו קצב לאחר הוספת המקור החדש ⁦`S`⁩ (התצפית
   למשטר המעורב), מונוטוניות בהיעדר רוויה גם עם המקור החדש (מסקנה ⁦3⁩),
   חלוקה לטוקנים כאמצעי להשפעה על הערוץ (מסקנה ⁦4⁩) והקצאה אופטימלית
   כבעיית תרמיל הגב הרציפה (מסקנה ⁦5⁩). אין כאן מתמטיקה חדשה: התוצאות הן
   יישומים של אי-שוויון המדיאנט, הלמה של Neyman–Pearson וכלל היחסים של Dantzig
   להרכב הקלט של מודל בסיס לעסקאות. ניסוחים, הוכחות ותחולה מדויקת:
   ⁦[`docs/THEORY.md`](docs/THEORY.md)⁩.
2. **שש סימולציות שנרשמו מראש לבדיקת חיזויי הסימן**, כל אחת הוקפאה, לפי הרישום המתוארך שלה, לפני קוד הסימולציה
   (⁦[`data/prereg/`](data/prereg/)⁩): שחזור הדחיקה בעלות אירוע אחידה; מבחן שמחיל בפועל
   תקציב טוקנים בעלות אירוע לא אחידה, שכל תא בו מפריך כלל נאיבי מוגדר; וכן
   ארבע משפחות המשך (תהליך עבודה B) לבחינת המגבלות שנותרו פתוחות במבחן ושתי
   המסקנות שהיו אנליטיות בלבד: המעריך של ⁦`d`⁩, שקלול לפי תפוסה לעומת שקלול לפי קצב,
   מיזוג אירועים ומכסות (⁦[`docs/THEORY.md`](docs/THEORY.md#literal-simulation-checks)⁩).
3. **אומדני סדרי גודל** לקיבולת ההקשר, הסקה באצוות, כוונון עדין, אימון מקדים,
   all-reduce של הגרדיאנט, תפוקה באצוות ותרחיש נוגד מציאות לנתיב הסינכרוני, שחושבו
   מהנתונים שפורסמו. כל קלט בקובץ הקלטים מסומן כ-⁦`FACT`⁩, ⁦`SPEC`⁩ או ⁦`ASSUMPTION`⁩ בצירוף מראה מקום
   (⁦[`configs/estimates_inputs.json`](configs/estimates_inputs.json)⁩), ומרשם טענות מתעד
   את המספרים והקביעות העובדתיות של חקר המקרה לצד המקור, מראה המקום, אופן
   השגתם, וכאשר קיימים, קוד הבדיקה או הערת הבדיקה (⁦[`data/claims-ledger.md`](data/claims-ledger.md)⁩).
   המרשם אינו רשימה של כל מספר במאגר: הדוגמאות הפתורות של
   ⁦[`docs/THEORY.md`](docs/THEORY.md)⁩ מחושבות מחדש בבדיקת ההתרעה של המסמך, והמספרים שפורסמו
   נבדקים מול הפלטים החתומים במסגרת הבדיקות.
4. **שרשרת תיעוד מקור מסוג ⁦SHA-256⁩** המחושבת מחדש מהדיסק וקושרת את הסביבה, הקוד,
   הרישומים המוקדמים והקלטים לפלטים.

## במבט חטוף

| פריט | ערך |
|---|---|
| מודל | תכונה גאוסית לכל אירוע, קורא אופטימלי המבוסס על יחס נראות, אופק נוזלי ⁦`h = min(T, K/Σλk)`⁩; הנחות ⁦(i)–(vi)⁩ ב-⁦[`docs/THEORY.md`](docs/THEORY.md#notation)⁩ |
| שחזור הדחיקה | ⁦720⁩ תאים, כל צירוף של המקורות ⁦`A`⁩, ⁦`B`⁩, ⁦`C`⁩, ⁦5⁩ זרעים, ⁦`N = 200,000`⁩ משתמשים לכל צירוף ולכל זרע, עלות אחידה |
| KAT לטוקנים | ⁦8⁩ תאים (⁦5⁩ רוויים, ⁦2⁩ מעורבים, ⁦1⁩ לא רווי), ⁦`R`⁩ ו-⁦`R ∪ S`⁩, ⁦5⁩ זרעים, ⁦`N = 100,000`⁩ משתמשים לכל צירוף ולכל זרע, שתי עלויות אירוע |
| אומדנים | קיבולת ההקשר, הסקה באצוות, כוונון עדין, אימון מקדים, all-reduce, תפוקה באצוות, תרחיש נוגד מציאות לנתיב הסינכרוני (⁦`output/estimativas.json`⁩, ⁦`output/tables/`⁩) |
| מספרים שפורסמו | תוצאות הסימולציות והאומדנים מרוכזים ב-⁦[`output/results.json`](output/results.json)⁩ ונבדקים ב-⁦[`tests/test_paper_numbers.py`](tests/test_paper_numbers.py)⁩ |
| חותם | ⁦`environment -> code -> prereg -> data -> scores -> figures`⁩, עצי Merkle לפי RFC ⁦6962⁩ המקושרים לשורש אחד |
| סביבה | נחתמה ב-CPython ⁦3.14.7⁩ (⁦[`env.json`](env.json)⁩, ⁦[`requirements.lock`](requirements.lock)⁩, עם pillow חדש מזה של הריצה החתומה, ראו להלן); אינטגרציה רציפה ב-Python ⁦3.12⁩ ו-⁦3.14⁩ |

## התחלה מהירה

<div dir="ltr">

```bash
python3 -m venv .venv && source .venv/bin/activate
python -m pip install -r requirements.lock
python make_provenance.py --verify   # the committed seal recomputes from the files on disk
python run_all.py --smoke            # small N into output/smoke/ -> tests -> seal (what CI runs, ~4 min)
python run_all.py                    # full pre-registered run into output/replicated/, byte-compared (~15 min)
```

</div>

הפלט הצפוי בסוף הרצה בסביבה החתומה (מחוצה לה, ההרצה המלאה עשויה להסתיים בקוד שגיאה כאשר משתנים רק שדות גרסה או ספרות אחרונות):

<div dir="ltr">

```text
[OK] tests (…)
[OK] chain verified: root <sha256> · chain_head <sha256>
[OK] provenance verify (…)
run_all: GREEN
```

</div>

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/verify-dark.gif">
  <img src="assets/demo/verify-light.gif" alt="הקלטת מסוף: make_provenance.py --verify מדפיס את השורש ואת ראש השרשרת שאומתו, ואז הבדיקה העצמית של כלי השרשרת עוברת בהצלחה" width="820">
</picture>
</p>

⁦`run_all: GREEN`⁩ מקצה לקצה, כשכל ⁦`resumo.json`⁩ זהה לעותק החתום ברמת הבתים, נמדד
רק ב-CPython ⁦3.14.7⁩ עם הגרסאות המדויקות של הריצה החתומה, שהן אלה של ⁦[`requirements.lock`](requirements.lock)⁩ מלבד pillow (12.3.0 אז, 13.0.0 ב־lock מאז 0.1.1; שלושת איורי ה־PNG זהים בייט־בייט ב־CPython 3.14.10, ⁦[ADR 0006](docs/adr/0006-pillow-is-updated-the-sealed-numbers-do-not-depend-on-it.md)⁩) (⁦`env.json`⁩
מתעד את הסביבה החתומה). מחוץ לצירוף זה, כל ⁦`resumo.json`⁩ מתעד את גרסאות Python, numpy
ו-scipy שלו, ולכן אי-התאמה בהן מניבה ⁦`DIFF`⁩ עבור אותו סיכום ועבור
⁦[`results.json`](output/results.json)⁩ (שמחשב ערך גיבוב לסיכום השחזור) במקום ⁦`[SAME]`⁩; הבדיקות
בודקות את התוצאות החתומות ולא את אלה שהופקו מחדש; את ההבדלים הללו יש לקרוא ישירות. חוזה שני החותמות, הזמן שנמדד להרצה המלאה ומילון באנגלית למפתחות בפורטוגזית
שהוקפאו בפלטים נמצאים ב-⁦[`REPRODUCIBILITY.md`](REPRODUCIBILITY.md)⁩.

## תוצאות

### שחזור הדחיקה (קריטריונים להפרכה שנרשמו מראש)

| קריטריון | תוצאה |
|---|---|
| Q1 — כשהחלון רווי ו-⁦`d_C = 0`⁩, ה-AUC יורד ממש ככל שהקצב של ⁦`C`⁩ גדל | ⁦248⁩ זוגות נבדקו, ⁦0⁩ הפרות |
| Q2 — סימן השינוי ב-AUC עם הוספת ⁦`C`⁩ (⁦`A -> AC`⁩, ⁦`B -> BC`⁩, ⁦`AB -> ABC`⁩) | ⁦0⁩ אי-התאמות מתוך ⁦2,011⁩ שנבדקו; ⁦149⁩ מתוך ⁦2,160⁩ ההשוואות מתחת לגודל האפקט המזערי, ואף אחת אחרת לא הוחרגה |
| Q3 — הדפוס הרשום של שישה תנאים, הלקוח מטבלה ⁦4⁩ של Braithwaite ואחרים (⁦2025⁩); הוא סופר שתיים משלוש ההוספות של ⁦`B`⁩ בטבלה | ⁦410⁩ מתוך ⁦720⁩ תאים (צורה סגורה: ⁦407⁩; ⁦393⁩ תאים מקיימים גם את ההוספה השלישית); התאמה לצורה הסגורה בהשוואה תא מול תא ב-⁦717⁩ מתוך ⁦720⁩ |
| הסדר המלא באותה טבלה | ⁦55⁩ מתוך ⁦720⁩ תאים (צורה סגורה: ⁦50⁩) |

אף אחד משלושת הקריטריונים אינו נכשל. Q3 היא טענת קיום במרחב הפרמטרים של המודל,
ולא התאמה לטבלה. מקורות: ⁦[`output/replication/resumo.json`](output/replication/resumo.json)⁩
והרישום המוקדם
⁦[`data/prereg/01-displacement-replication.md`](data/prereg/01-displacement-replication.md)⁩.

<p align="center">
  <img src="output/figures/fig3_replication.png" alt="איור 3: שינוי ב-AUC עקב הוספת מקור C; לוח (a) משטר מעורב, הסימן מתהפך בנקודת האיזון האנליטית של כל הקשר; לוח (b) משטר רווי, הסימן אינו תלוי בקצב של C" width="820">
</p>

**איור ⁦3⁩.** לוח (a), משטר מעורב (לא רווי ללא ⁦`C`⁩, רווי איתו): סימן השינוי בעקבות
הוספת ⁦`C`⁩ מתהפך בנקודת האיזון של כל הקשר לפי הצורה הסגורה, הנמוכה מהסף של מסקנה ⁦1⁩.
לוח (b), רווי עם ⁦`C`⁩ ובלעדיו: הקצב של ⁦`C`⁩ קובע את הגודל, לעולם לא את
הסימן. העקומות הן החיזוי לפי הצורה הסגורה עם תוחלות הספירות; הנקודות הן הממוצעים של ⁦5⁩ זרעים;
הנקודות, נקודות האיזון והפרמטרים המוצגים בגרף נמצאים ב-⁦[`output/figures/fig3_values.json`](output/figures/fig3_values.json)⁩.
ערכי האיזון נגזרים ב-⁦[`docs/THEORY.md`](docs/THEORY.md#mixed-regime)⁩.

### KAT לטוקנים (עלות אירוע לא אחידה, החלה בפועל של תקציב טוקנים)

| קריטריון | תוצאה |
|---|---|
| KT-S — סימן השינוי ב-AUC בכל תא | התאמה ב-⁦8⁩ מתוך ⁦8⁩ תאים; ⁦40⁩ מתוך ⁦40⁩ סימנים ברמת הזרע; ⁦0⁩ מקרי שוויון; ⁦0⁩ אי-התאמות |
| KT-N — רמת AUC בתחום הסבילות של הצורה הרציפה | ⁦16⁩ מתוך ⁦16⁩ צירופים; ⁦0⁩ חריגות; סטייה מוחלטת מרבית של ⁦0.0019⁩ AUC |

תאים: ⁦`S1a`⁩, ⁦`S1b`⁩, ⁦`S2a`⁩, ⁦`S2b`⁩, ⁦`S3`⁩ רוויים; ⁦`MIX1`⁩, ⁦`MIX2`⁩ מעורבים; ⁦`N1`⁩ לא רווי.
התוצאה שהסיכום החתום תומך בה, בניסוח שנקבע במסמך הסטייה המתוארך
⁦[`data/prereg/04-token-kat-deviations-b.md`](data/prereg/04-token-kat-deviations-b.md)⁩: כאשר
החלון כבר רווי לפני הוספת המקור החדש והעלות ⁦`k_s`⁩ אינה אחידה, כושר ההפרדה
הרלוונטי הוא ⁦`ρ_s = d_s²/k_s`⁩, בהשוואה לממוצע המשוקלל לפי תפוסה; במשטר המעורב
הסף יורד ל-⁦`θ·ρ̄`⁩; בהיעדר רוויה גם עם המקור החדש, כל מקור שמגיע ושעבורו ⁦`d_S > 0`⁩
מועיל. ⁦`MIX1`⁩ משתפר בכל זרע ואילו ⁦`MIX2`⁩, עם אותם מקורות ושינוי בקצב של ⁦`S`⁩ בלבד,
מחמיר בכל זרע. מקור: ⁦[`output/kat_token/resumo.json`](output/kat_token/resumo.json)⁩.

### אומדני סדרי גודל

| גודל | ערך |
|---|---|
| עסקאות לחלון הקשר, קידוד קומפקטי לעומת טקסט פשוט | ⁦≈146⁩ לעומת ⁦≈37⁩ (יחס ⁦3.9⁩) |
| הסקה יומית באצוות לפי הפרסום: משתמשים ל-A100-second; ניצולת A100 המשתמעת מכך | ⁦92.6⁩; ⁦0.462⁩ (⁦0.24–0.48⁩ בטווח שפורסם למספר צומתי L4) |
| הרצת כוונון עדין לפי הפרסום: ניצולת A100 המשתמעת מכך (חסם עליון: כל שורה ממלאת את החלון) | ⁦0.364⁩ (בסגנון LoRA, ⁦`4N`⁩ FLOPs לטוקן) עד ⁦0.545⁩ (מלא, ⁦`6N`⁩) |
| היקף החישוב באימון מקדים (⁦`C ≈ 6ND`⁩) ו-GPU-hours ב-H100 בהנחת ניצולת מסוימת | ⁦9.9⁩ × 10²⁰ FLOPs; ⁦695.1⁩ GPU-hours |
| גרדיאנט BF16 לצעד של אלגוריתם האופטימיזציה; זמן חישוב לצעד (תצורה משוערת) | ⁦660⁩ MB; ⁦328⁩ ms |
| קצב העברה ממוצע של מזהי טוקנים אל מעבדי ה-GPU באצווה היומית | ⁦0.36⁩ Gb/s |
| תרחיש נוגד מציאות של הפעלת המודל בנתיב התשלום הסינכרוני | השהיית חישוב מזערית של ⁦≈5 ms⁩ (שהם ⁦0.7%⁩ מה-SLA לתשלום); ⁦≈14 A100⁩ בקצב שפורסם לזיהוי הונאות של ⁦2,800⁩ עסקאות לשנייה המגיעות למודל לפני סינון המדיניות המקדים, ⁦≈0.1⁩ אחריו (⁦20⁩ לשנייה); ב-⁦100%⁩ מביצועי השיא של BF16 צפוף, ולחלון מלא: ערך אידיאלי ולא חסם מדויק: זהו חסם תחתון להשהיה רק עבור ספירת ה-FLOP של ⁦`code/estimates.py`⁩ (מוסכמת Kaplan ואחרים), ואת השיא אי אפשר להשיג |

זמן התקשורת לצעד של אלגוריתם האופטימיזציה, לפי קישור: all-reduce של הגרדיאנט ב-DDP, ו-FSDP הממודל כפי ⁦1.5⁩ מתעבורה זו
(⁦[`output/tables/enlaces_allreduce.csv`](output/tables/enlaces_allreduce.csv)⁩):

| קישור | DDP (ms) | FSDP (ms) | DDP / חישוב |
|---|---|---|---|
| NVLink ⁦3⁩ (A100, בתוך הצומת) | ⁦4.3⁩ | ⁦6.5⁩ | ⁦0.013⁩ |
| NVLink ⁦4⁩ (H100, בתוך הצומת) | ⁦2.9⁩ | ⁦4.3⁩ | ⁦0.009⁩ |
| InfiniBand NDR ⁦400⁩ Gb/s | ⁦26.0⁩ | ⁦39.0⁩ | ⁦0.079⁩ |
| Ethernet RoCE ⁦200⁩ Gb/s | ⁦52.0⁩ | ⁦78.0⁩ | ⁦0.158⁩ |
| Ethernet ⁦100⁩ Gb/s | ⁦104.0⁩ | ⁦155.9⁩ | ⁦0.317⁩ |
| Ethernet ⁦25⁩ Gb/s | ⁦415.8⁩ | ⁦623.7⁩ | ⁦1.268⁩ |

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-he-dark.svg">
  <img src="assets/brand/chart-he-light.svg" alt="יחס זמן all-reduce ב-DDP לזמן החישוב לצעד לפי קישור: 0.013 ו-0.009 ב-NVLink, 0.079 ב-InfiniBand NDR 400 Gb/s, 0.158, 0.317 ו-1.268 ב-Ethernet במהירויות 200, 100 ו-25 Gb/s" width="820">
</picture>
</p>

זנב ההתפלגות בפיצול קריאות: ההסתברות שלפחות אחד מתוך ⁦`n`⁩ שירותים בלתי תלויים יחרוג מה-p99 שלו, כל אחד בהסתברות של ⁦1%⁩ בדיוק
(⁦[`output/tables/fanout_cauda.csv`](output/tables/fanout_cauda.csv)⁩):

| שירותים ⁦`n`⁩ | ⁦1⁩ | ⁦5⁩ | ⁦10⁩ | ⁦20⁩ |
|---|---|---|---|---|
| P(לפחות אחד מעל ה-p99 שלו) | ⁦0.0100⁩ | ⁦0.0490⁩ | ⁦0.0956⁩ | ⁦0.1821⁩ |

### איורי חקר המקרה

<p align="center">
  <img src="output/figures/fig1_adoption.png" alt="איור 1: ספירות חודשיות מספטמבר 2024 עד אפריל 2025; לוח (a) אימוץ לפי מקרה שימוש, לוח (b) מקורות של נתוני רצפים" width="820">
</p>

**איור ⁦1⁩** (⁦[`output/figures/fig1_adoption.png`](output/figures/fig1_adoption.png)⁩). אימוץ
פלטפורמת מודלי הבסיס בשמונת החודשים הראשונים שלה: (a) מקרי שימוש (בעיות ששולבו,
מודלי בסיס להשוואה ששוחזרו, מודלים מתחרים שנבנו, מודלים בסביבת ייצור); (b) מקורות של נתוני רצפים
(שנקלטו, שמודלו, שהפכו למוצרים). הספירות (⁦[`configs/adoption_counts.csv`](configs/adoption_counts.csv)⁩,
שנבדקו באמצעות ⁦[`tests/test_case_figures.py`](tests/test_case_figures.py)⁩) מוצגות מחדש באנגלית על סמך
שני תרשימי העמודות של Udagawa (⁦2025⁩), *Building foundation models into Nubank's AI platform*,
https://building.nu.com/foundation-models-ai-nubank-transformation/, שנקראו מתוך
תמונת המצב ⁦20250613214328⁩ של Wayback Machine
(https://web.archive.org/web/20250613214328/https://building.nubank.com/foundation-models-ai-nubank-transformation/).
ערכי ⁦SHA-256⁩ של שתי תמונות התרשימים כפי שנלכדו מתמונת מצב זו: אימוץ,
⁦`18c49a7b4054fc39110d77b73cb29d8133cc719e8833452bb95d1460712f3652`⁩; מקורות של נתוני רצפים,
⁦`3c4c8018fc330f4c48ab74b4b422ede12cf0a5277d492136cd9290416ee00c67`⁩ (שורות המרשם ⁦`case-fig-adocao`⁩
ו-⁦`case-fig-fontes`⁩). התרשימים עצמם אינם מופצים מחדש (⁦[`NOTICE`](NOTICE)⁩).

<p align="center">
  <img src="output/figures/fig2_architecture.png" alt="איור 2: סיכום הפלטפורמה שנערך במחקר כתרשים זרימה בשלוש שורות של תיבות (אימון ונתונים, הגשה באצוות וניטור, נתיב סינכרוני), עם שמות למישורי הרשת לפי תפקיד (אימון, אצוות, סינכרוני) ותיבת כלים המפרטת את שני לוחות הכלים בתרשים המקרה; חצים מקווקווים והתיבה המקווקוות מסמנים קישורים ורכיבים שאינם מתוארים במקורות" width="820">
</p>

**איור ⁦2⁩** (⁦[`output/figures/fig2_architecture.png`](output/figures/fig2_architecture.png)⁩). שחזור
להמחשה של הפלטפורמה כפי שנערכה במחקר ממקורות פומביים נפרדים, בתרשים זרימה שבו שלושת מישורי הרשת נקראים לפי תפקידם:
אימון (רשת הקישור לאימון), אצוות (תפוקת הנתונים באצוות) וסינכרוני (הנתיב
הסינכרוני). הגדלים בתיבות הם קלטים של
⁦[`configs/estimates_inputs.json`](configs/estimates_inputs.json)⁩, למעט הדרגה של LoRA, המופיעה
בשורת המרשם ⁦`ARX-lora_rank`⁩. הקישורים המקווקווים והתיבה המקווקוות אינם מתוארים במקורות:
הקישור לציונים שחושבו מראש הוא מסקנה שנעשתה במחקר, הקישור Kafka (CDC) -> Model Server הוא
שחזור המשלב שני פוסטים שאף אחד מהם אינו מקשר בין שני הרכיבים (שורת המרשם
⁦`INF-caminho-online-recon`⁩), והכניסה יישומון הלקוח -> API היא שחזור שנעשה במחקר.
הניטור (סחיפה בשדות ובהתנהגות, השוואת רשומות לתמונות מצב היסטוריות) וכן
האימון באשכולות של מעבדי GPU מסוג H100 או H200 מבוססים על קדם-הפרסום של nuFormer. השמות "Raw Data Store", "Open
Finance", "Bureau Data", "Model Catalog" ו-"Reporting Tool" מופיעים רק בתרשימי המקרה,
ולכל אחד שורה במרשם עם ערך הגיבוב של לכידת התרשים שלו; תיבת הכלים מפרטת את הלוחות "Internal Tools"
ו-"OSS Tools" בתרשים המקרה בלי לייחס תפקיד לכלי כלשהו, כמו בתרשים.
לכל טקסט באיור יש רשומת מקור ב-⁦[`tests/test_case_figures.py`](tests/test_case_figures.py)⁩.
מפת הטענות של כל איור: ⁦[`scripts/make_figures.py`](scripts/make_figures.py)⁩.

### בדיקות בסימולציות שנרשמו מראש (תהליך עבודה B)

ארבע משפחות נוספות של סימולציות המחילות בפועל תקציב טוקנים עוסקות במגבלות שנותרו פתוחות ב-KAT לטוקנים
ובשתי המסקנות שהיו אנליטיות בלבד. כל משפחה הוקפאה, לפי הרישום המתוארך שלה, לפני קוד הסימולציה, עם
רשת פרמטרים וטבלה אנליטית משלה וזרם מספרים אקראיים מוצהר; ארבעה תאי מכסות משתמשים במכוון בזרם של מבחן ה-KAT לטוקנים (⁦[`data/prereg/`](data/prereg/)⁩, תיקונים ב-
⁦[`data/PREREGISTRATION.md`](data/PREREGISTRATION.md)⁩), וכל אחת עמדה במבחן ההכרעה שנרשם לה מראש.
בהינתן המחולל הקבוע וקורא האורקל, הצורות הסגורות של המודל הן זהויות אלגבריות (סידור המכסות של מסקנה 5 הוא כזה רק עבור הרפיה רציפה), ולכן הצלחה פירושה "נבדק בסימולציה המיישמת את התקציב בפועל", לעולם לא "נמדד": המשפחות בודקות את
הקירוב הנוזלי ואת המימוש בפועל.

| משפחה | תוצאה |
|---|---|
| EXP — המעריך של d בכושר ההפרדה לטוקן | התאמה בסימן ב-⁦6⁩ מתוך ⁦6⁩ תאים (⁦30⁩ מתוך ⁦30⁩ סימנים ברמת הזרע, ⁦0⁩ מקרי שוויון, ⁦0⁩ אי-התאמות); רמת ההפרש בתחום הסבילות שהוקפא ב-⁦6⁩ מתוך ⁦6⁩ |
| OCC — שקלול לפי תפוסה לעומת שקלול לפי קצב | התאמה ב-⁦10⁩ מתוך ⁦10⁩ תאי הכרעה (⁦50⁩ מתוך ⁦50⁩ סימנים ברמת הזרע, ⁦0⁩ מקרי שוויון, ⁦0⁩ אי-התאמות); רמה בתחום הסבילות ב-⁦20⁩ מתוך ⁦20⁩ צירופים; התאמה ב-⁦2⁩ מתוך ⁦2⁩ תאי סף, מחוץ להכרעה |
| CMP — מיזוג אירועים | התאמה ב-⁦28⁩ מתוך ⁦28⁩ ניגודים בעלי סימן (⁦140⁩ מתוך ⁦140⁩ סימנים ברמת הזרע, ⁦0⁩ מקרי שוויון, ⁦0⁩ אי-התאמות); ניגוד האפס (מדויק במודל הנוזלי) בתחום הסבילות שלו; רמה בתחום הסבילות ב-⁦24⁩ מתוך ⁦24⁩ צירופים |
| C5 — מכסות לעומת חיתוך לפי עדכניות | עוגנים ⁦10⁩ מתוך ⁦10⁩; סימן ב-⁦13⁩ מתוך ⁦13⁩ השוואות באי-שוויון חזק, ⁦0⁩ מקרי שוויון; גודל ב-⁦19⁩ מתוך ⁦19⁩ בתחום הסבילות שהוקפא, ⁦0⁩ ללא עוצמה; רמה ⁦30⁩ מתוך ⁦30⁩; תת-המבחן של ההשלכה ובדיקת גבול הדעיכה עברו בהצלחה |

EXP בודקת את החישוב לטוקן מול כללי האצבע הליניארי והמעוקב (מסקנה ⁦1⁩ עם
⁦`ρ_s = d_s²/k_s`⁩); OCC בודקת את שקלול הממוצע ⁦`ρ̄`⁩ לפי תפוסה בשני הכיוונים; CMP בודקת מיזוג
אירועים (מסקנה ⁦4(b)⁩); C5 בודקת מכסות מסתגלות לכל מקור המסודרות לפי ⁦`ρ_s`⁩ מול חיתוך לפי עדכניות
(מסקנה ⁦5⁩). הטענות שניתן להסיק, כל אחת עם הסייג הנוגע למשטר שלה, טבלאות סיכום ומה
שכל משפחה אינה יכולה לבסס מפורטים במסמך
⁦[`docs/THEORY.md`](docs/THEORY.md#literal-simulation-checks)⁩; התוצאות לפי תא נמצאות בפלטים:
⁦[`output/exponent/resumo.json`](output/exponent/resumo.json)⁩,
⁦[`output/occupancy/resumo.json`](output/occupancy/resumo.json)⁩,
⁦[`output/fusion/resumo.json`](output/fusion/resumo.json)⁩ וכן
⁦[`output/quotas/resumo.json`](output/quotas/resumo.json)⁩, מרוכזים ב-
⁦[`output/results.json`](output/results.json)⁩.

## מה נטען ומה אינו נטען

**מה נטען.** במסגרת המודל וההנחות ⁦(i)–(v)⁩, הצורות הסגורות במסמך
⁦[`docs/THEORY.md`](docs/THEORY.md)⁩: טענה ⁦1⁩, מסקנה ⁦1⁩, התצפית למשטר המעורב וכן
מסקנה ⁦3⁩, כל אחת עם ההוכחה המובאת שם; מסקנה ⁦2⁩, מסקנה ⁦4⁩ וההשלכה כפירושים ישירים
של אותן צורות סגורות, עם הנמקה במקום שבו הן מנוסחות, ללא הוכחה נפרדת; וכן
מסקנה ⁦5⁩ כיישום של כלל היחסים של Dantzig לבעיית תרמיל הגב הרציפה (Dantzig, ⁦1957⁩),
שהמסמך מפנה אליו בלי להוכיחו. ברשתות הפרמטרים שנרשמו מראש, הסימולציות המיישמות את התקציב
בפועל תואמות את חיזויי הסימן של הצורות הסגורות, לפי הספירות לעיל. האומדנים
נובעים מהקלטים המסומנים (עובדה ממקור, ערך מדף נתונים של ספק או הנחה) ומהתנאים שנקבעו ב-⁦`code/estimates.py`⁩. בסביבה החתומה כל פלט נתונים (תאים, סיכומים, טבלאות, תוצאות) מופק מחדש באופן זהה בית אחר בית; גם שלושת איורי ה-PNG מושווים, אך הבדל בהם גורר אזהרה בלבד.

**מה אינו נטען.** אין כל טענה לגבי השינוי ב-AUC של מודל מאומן מסוים כלשהו, לרבות nuFormer:
התיאוריה מציבה חסם ל**תקרה** של כל קורא של אותו חלון נצפה, ומודל שנלמד
עשוי להימצא מתחתיה. אין כאן שחזור של nuFormer: הסימולציות סינתטיות ונועדו להמחשה ברמת
סדרי גודל. הערכים האמיתיים של ⁦`ρ_s`⁩ לכל מקור אינם ניתנים לזיהוי מנתונים פומביים
(הנחה ⁦(vi)⁩). הסימולציות אינן יכולות להפריך את האלגברה של הצורות הסגורות; הן בודקות את
הקירוב הנוזלי ואת המימוש, ואינן מודדות שום מעריך, משקל, גורם או דירוג
של מדיניויות. מגבלות ה-KAT לטוקנים, כמפורט ב-⁦[`docs/THEORY.md`](docs/THEORY.md#testing-status)⁩:
הוא אינו מבחין בין ערכי המעריך של ⁦`d`⁩ כשמיישמים את מסקנה ⁦1⁩ בלי לבדוק את המשטר
(לפי הנוסחה הרציפה הכללית התא המעורב ⁦`MIX2`⁩ אכן מבחין ביניהם, פרשנות בדיעבד לתא יחיד שלא
נרשמה מראש); משפחת EXP של תהליך עבודה B שנרשמה מראש בודקת אותו בהמשך בתאים שתוכננו
מול הכלל הליניארי והכלל המעוקב, בדיקה של צינור העיבוד ולא של המעריך עצמו. ההשוואה
בין תפוסה לקצב, שנשענה על תא יחיד (⁦`S3`⁩), נבדקת בסימולציה המחילה את התקציב
בפועל על משפחת תאים שנרשמה מראש בשני הכיוונים (OCC). מסקנה ⁦4(b)⁩ (CMP, מיזוג
אירועים) ומסקנה ⁦5⁩ (C5, מכסות מסתגלות לכל מקור) נבדקות בסימולציה המחילה את התקציב בפועל, כל אחת
עם הסייג הנוגע למשטר שלה (⁦[`docs/THEORY.md`](docs/THEORY.md#literal-simulation-checks)⁩).

הצורות הסגורות הן טענות על המודל הנוזלי, שבו תוכן החלון דטרמיניסטי; כשמספרי האירועים אקראיים, ה-AUC של חלון בפועל הוא תוחלת על פני ההיסטוריות של שתי המחלקות ועשוי להיות שונה מהערך הנוזלי, ולכן הסימולציות מראות שהסימן והרמה תואמים ברשתות הפרמטרים שנרשמו מראש, ולא שצורה סגורה תקפה לכל חלון בפועל.

מסקנה ⁦5⁩ היא טענה על בעיית תרמיל הגב הרציפה: באירועים שלמים בגדלים שונים, מכסה המסודרת לפי צפיפות עשויה להניב תוצאה נמוכה מחיתוך לפי עדכניות במקרים מסוימים (מקור עם פחות אירועים בעלי צפיפות גבוהה יותר עשוי להשאיר חלק מהתקציב ללא שימוש), ואחת הרשתות שנרשמו מראש מראה זאת: בתא השקילות NUL1 (⁦`ρ`⁩ שווה; ההשוואות שלו נספרות בפסק הדין) כאחת מכל חמש היסטוריות יש פחות הפרדה עם המכסות מאשר עם העדכניות, אף ש-AUC הממוצע נשאר בתוך הסבילות הרשומה של התחזית; בארבעת התאים עם ⁦`ρ`⁩ לא שווה וללא דעיכה (KNP1 עד KNP3 ו-FIX1) אין היסטוריה שנדגמה שבה זה קורה, וב-DEC1, שבו ההפרדה דועכת עם הגיל, המכסות המסודרות לפי צפיפות נומינלית מפסידות לעדכניות בכל ⁦500,000⁩ ההיסטוריות (⁦`tests/test_quota_dominance.py`⁩ מחשב את הספירות). השוואות מתחת לגודל האפקט המזערי מוחרגות ממבחן הסימן מעצם תכנונו; אין כאן כל טענה שהסימנים שלהן תואמים. הקצב
שבו הסימן מתהפך במשטר המעורב ממוקם בסימולציה רק בתוך טווח (⁦`λ_S`⁩ בין ⁦0.6⁩ ל-⁦6.0⁩).

האומדנים אינם מדידות של תשתית של חברה
כלשהי: הם תלויים בקלטים המסומנים ⁦`ASSUMPTION`⁩ ב-⁦[`configs/estimates_inputs.json`](configs/estimates_inputs.json)⁩ ובתנאים שנקבעו ב-⁦`code/estimates.py`⁩ במקומו (מעבדים גרפיים לכל צומת, אורך החלון הממוצע, מספר המעברים על הנתונים ומוסכמת ה-FLOP; ראו [ADR 0004](docs/adr/0004-readme-and-brand-assets-outside-the-seal.md)), מניחים תנאי חומרה אידיאליים (ביצועי שיא בחישוב צפוף, חלון מלא, ללא מטמון), ונתוני הניצולת וההשהיה הם ערכים אידיאליים בהינתן קלטים אלה (שורה שהיא חסם מציינת זאת), ולא קביעות לגבי מערכת אמיתית. בטבלת all-reduce הזמן של כל קישור מחולק באותו זמן חישוב לצעד, ולכן זו בדיקת רגישות לרוחב פס ולא מודל של אשכול יחיד. עבודות המשך מפורטות ב-⁦[`ROADMAP.md`](ROADMAP.md)⁩.

**מה הוקפא.** הרישומים המוקדמים הם מסמכים מוקפאים שנשמרו בארכיון עם התוצאות: החותם קושר אותם לפלטים, אך הוא אינו חותמת זמן, ומאגר זה אינו יכול להראות מתי נכתב כל אחד מהם ביחס לקוד שהוא מתאר; התאריכים הללו נשענים על ההצהרה הנלווית לחקר המקרה. הקלטים שהועתקו מהמקורות, ספירות האימוץ שנקראו מתרשימים פומביים
והרישומים המוקדמים הם ראיות מוקפאות: השרשרת מראה שהבתים שלהם תואמים לערכי הגיבוב הרשומים בחותם,
ולא שהם תואמים למקורותיהם; לכך נועדו מראי המקום וערכי הגיבוב של הלכידות
שבמרשם. מרשם הטענות עצמו נמצא **מחוץ** לשרשרת: הוא מופק מחדש ממרשם
העבודה של חקר המקרה בכל פעם שטענה מתווספת או מתוקנת, והמילון שלו מונה כל
התמרה (⁦[`data/claims-ledger.md`](data/claims-ledger.md)⁩). המקורות עצמם אינם
מופצים מחדש (⁦[`NOTICE`](NOTICE)⁩).

## שלמות

<div dir="ltr">

```bash
python3 make_provenance.py --verify         # exit code = number of problems, at most 255 (0 = verified)
sha256sum -c runs/v0.1.0/sha256sums.txt     # no Python needed; macOS: shasum -a 256 -c
python3 code/provenance_chain.py selftest   # the chain tool's own known-answer tests
```

</div>

⁦`--verify`⁩ מדפיס את השורש ואת ראש השרשרת, המתועדים גם בקובץ
⁦[`runs/CHAIN.jsonl`](runs/CHAIN.jsonl)⁩; המניפסט אינו כולל נתיב מוחלט. עריכה של כל קובץ חתום
שוברת את השרשרת; התיעוד והמטא-נתונים נשארו מחוץ לה במכוון. מה שהשרשרת מוכיחה
ומה שאינה מוכיחה (היא אינה חותמת זמן) מפורטים ב-⁦[`REPRODUCIBILITY.md`](REPRODUCIBILITY.md)⁩.

## מבנה המאגר

<div dir="ltr">

```text
code/                    model, simulations, estimates, figures, vendored provenance tool
scripts/make_figures.py  every figure, with the claim map in its docstring
tests/                   published numbers, locks, workflow-B family suites, theory tripwire,
                         hygiene, stage disjointness
configs/                 estimate inputs (FACT/SPEC/ASSUMPTION + locator), adoption counts, stages.json
data/prereg/             frozen pre-registrations (sanitized copies with an English note), analytic
                         tables
data/                    token-KAT and workflow-B grids, claims ledger and its English dictionary, and
                         PREREGISTRATION.md (index of the pre-registrations and their amendments)
docs/THEORY.md           closed-form model, proofs, exact scope, testing status, workflow-B checks
output/                  sealed outputs, results.json, tables, figures with JSON sidecar
output/replicated/       replication side (full run and, under output/smoke/, CI); never sealed, git-ignored
runs/                    manifest.json + sha256sums.txt per sealed run; CHAIN.jsonl
env.json                 genesis of the chain (the sealed environment)
run_all.py               single entry point: full run | --smoke | --publish
make_provenance.py       build the seal, or --verify it
```

</div>

## קרדיט

**Carlos Ulisses Flores** — Codex Hash Research Laboratory

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img src="assets/brand/lab-lockup-light.png" alt="Codex Hash Research Laboratory" height="44">
</picture>

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/web-ulissesflores.com-blue.svg)](https://ulissesflores.com) ·
[העמוד של מאגר זה](https://ulissesflores.com/he/repositorios/context-window-occupancy)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-green.svg)](http://lattes.cnpq.br/6905246706890561)

## ציטוט

גרסה ⁦0.1.0⁩ פורסמה ב-⁦2026-09-28⁩ ושמורה בארכיון Zenodo. יש לצטט את ה-DOI של המושג (כל הגרסאות)
⁦[10.5281/zenodo.23022566](https://doi.org/10.5281/zenodo.23022566)⁩, שמפנה תמיד לגרסה העדכנית ביותר; ה-DOI של
גרסה ⁦0.1.0⁩ עצמה הוא ⁦[10.5281/zenodo.23022567](https://doi.org/10.5281/zenodo.23022567)⁩.

<div dir="ltr">

```bibtex
@software{flores2026contextwindow,
  author  = {Flores, Carlos Ulisses},
  title   = {Context-Window Occupancy vs. Per-Token Separability: companion code,
             simulations and estimates},
  year    = {2026},
  version = {0.1.0},
  doi     = {10.5281/zenodo.23022566},
  url     = {https://github.com/ulissesflores/context-window-occupancy},
  note    = {Codex Hash Research Laboratory. Release v0.1.0, archived on Zenodo},
}
```

</div>

מטא-נתונים קריאים למכונה: ⁦[`CITATION.cff`](CITATION.cff)⁩ · ⁦[`codemeta.json`](codemeta.json)⁩ ·
⁦[`.zenodo.json`](.zenodo.json)⁩.

## רישיון

- **קוד** (⁦`code/`⁩, ⁦`scripts/`⁩, ⁦`tests/`⁩, ⁦`assets/brand/*.py`⁩, ⁦`run_all.py`⁩, ⁦`make_provenance.py`⁩) ו-⁦`configs/stages.json`⁩:
  [⁦Apache-2.0⁩](LICENSE).
- **יתר הטקסטים, האיורים והנתונים** שנוצרו כאן: [⁦CC BY 4.0⁩](LICENSES/CC-BY-4.0.txt).
- סימני המעבדה אינם ברישיון.
- מקורות של צדדים שלישיים אינם מופצים מחדש; ראו ⁦[`NOTICE`](NOTICE)⁩.

## איורי המאמר ↔ קבצים במאגר זה

כל האיורים מופקים באנגלית באמצעות ⁦[`scripts/make_figures.py`](scripts/make_figures.py)⁩
(⁦`fig1`⁩, ⁦`fig2`⁩) ובאמצעות ⁦[`code/figure3.py`](code/figure3.py)⁩ (⁦`fig3`⁩); כל אחד מופק מחדש באמצעות
⁦`run_all.py`⁩ ומושווה לעותק החתום תחת ⁦`output/figures/`⁩ (בקובצי PNG הבדל גורר אזהרה בלבד; הערכים שעליהם מבוסס איור ⁦3⁩ מושווים בית אחר בית).

| איור | קובץ | כלי הפקה | נתוני מקור | כלי בדיקה |
|---|---|---|---|---|
| ⁦1⁩ — אימוץ | ⁦`output/figures/fig1_adoption.png`⁩ | ⁦`scripts/make_figures.py`⁩ (קורא ל-⁦`code/case_figures.py`⁩) | ⁦`configs/adoption_counts.csv`⁩ | ⁦`tests/test_case_figures.py`⁩ |
| ⁦2⁩ — ארכיטקטורה | ⁦`output/figures/fig2_architecture.png`⁩ | ⁦`scripts/make_figures.py`⁩ (קורא ל-⁦`code/case_figures.py`⁩) | ⁦`configs/estimates_inputs.json`⁩, מרשם הטענות | ⁦`tests/test_case_figures.py`⁩ |
| ⁦3⁩ — שחזור | ⁦`output/figures/fig3_replication.png`⁩, ⁦`fig3_values.json`⁩ | ⁦`code/figure3.py`⁩ | ⁦`output/figures/fig3_values.json`⁩ | ⁦`tests/test_figure3.py`⁩ |

מפת הטענות בראש ⁦`scripts/make_figures.py`⁩ מפרטת לכל איור במה תומך כל רכיב
מצויר ואיזו שורת מרשם או איזה קלט מבססים אותו. מאגר זה מספק רק את קובצי
ה-PNG באנגלית; אין בו כל טענה לגבי כל הצגה אחרת של אותם נתונים.

## מקורות עיקריים

- Braithwaite, D. T., et al. (⁦2025⁩). *Your spending needs attention: Modeling financial habits with
  transformers* (⁦arXiv:2507.23267⁩). https://doi.org/10.48550/arXiv.2507.23267 — נקרא בגרסה ⁦2⁩,
  שהוגשה ב-⁦2026-08-10⁩ (⁦arXiv:2507.23267v2⁩); מספרי העמודים, הסעיפים והטבלאות מתייחסים אליה.
- Neyman, J., & Pearson, E. S. (⁦1933⁩). IX. On the problem of the most efficient tests of statistical
  hypotheses. *Philosophical Transactions of the Royal Society of London. Series A, Containing Papers
  of a Mathematical or Physical Character, ⁦231⁩*(⁦694–706⁩), ⁦289–337⁩.
  https://doi.org/10.1098/rsta.1933.0009
- Dantzig, G. B. (⁦1957⁩). Discrete-variable extremum problems. *Operations Research, ⁦5⁩*(⁦2⁩), ⁦266–288⁩.
  https://doi.org/10.1287/opre.5.2.266
- Vaswani, A., et al. (⁦2017⁩). Attention is all you need. *Advances in Neural Information Processing
  Systems, ⁦30⁩*.
  https://proceedings.neurips.cc/paper_files/paper/2017/hash/3f5ee243547dee91fbd053c1c4a845aa-Abstract.html
- Kaul, S., Yates, R., & Gruteser, M. (⁦2012⁩). Real-time status: How often should one update?
  *⁦2012⁩ Proceedings IEEE INFOCOM*, ⁦2731–2735⁩. https://doi.org/10.1109/INFCOM.2012.6195689

## תיקונים

תיקונים להצהרות שהוקפאו או נחתמו נמצאים ב-⁦[`ERRATA.md`](ERRATA.md)⁩.
