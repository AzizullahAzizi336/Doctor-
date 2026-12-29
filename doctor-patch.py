import json, zipfile, os, shutil
from pathlib import Path

root = Path("work")
root.mkdir(exist_ok=True)
with zipfile.ZipFile("DoctorApp.zip") as z:
    z.extractall(root)
app = root / "DoctorApp"
html = app / "app/src/main/assets/index.html"
s = html.read_text(encoding="utf-8")
extra = [
("Losartan","Cozaar","د لوړ فشار او د ځينو پښتورګو ناروغيو لپاره","High blood pressure and some kidney conditions","په امېندوارۍ کې منع؛ د پښتورګو او پوټاشيم څارنه","Avoid in pregnancy; monitor kidney function and potassium"),
("Telmisartan","Micardis","د وينې لوړ فشار","High blood pressure","په امېندوارۍ کې منع؛ د پښتورګو او پوټاشيم څارنه","Avoid in pregnancy; monitor kidney function and potassium"),
("Enalapril","Renitec","د لوړ فشار او د زړه کمزورۍ لپاره","High blood pressure and heart failure","په امېندوارۍ کې منع؛ ټوخی او د پوټاشيم لوړېدل","Avoid in pregnancy; cough and high potassium"),
("Bisoprolol","Concor","د لوړ فشار او د زړه د ځينو ناروغيو لپاره","High blood pressure and some heart conditions","د زړه ورو ضربان؛ ناڅاپه مه بندوئ","Slow heart rate; do not stop suddenly"),
("Furosemide","Lasix","د زړه، ځيګر يا پښتورګو له امله د پړسوب لپاره","Swelling due to heart, liver or kidney conditions","د اوبو او پوټاشيم کموالی؛ طبي څارنه","Can lower fluid and potassium; medical monitoring"),
("Spironolactone","Aldactone","د زړه کمزورۍ او ځينو پړسوبونو لپاره","Heart failure and selected swelling conditions","پوټاشيم لوړولی شي؛ د پښتورګو څارنه","Can raise potassium; monitor kidney function"),
("Rosuvastatin","Crestor","د کولېسټرول کمولو لپاره","Lowering cholesterol","د عضلو سخت درد کې ډاکټر ته؛ امېندوارۍ کې مه کاروئ","Seek care for severe muscle pain; avoid in pregnancy"),
("Clopidogrel","Plavix","په ټاکلو ناروغانو کې د وينې د ټوټې مخنيوی","Prevents blood clots in selected patients","د وينې بهېدنې خطر؛ له ډاکټر پرته مه بندوئ","Bleeding risk; do not stop without medical advice"),
("Warfarin","Coumadin","د وينې د ټوټو د مخنيوي لپاره","Prevents blood clots","د INR منظم ټېسټ؛ د وينې بهېدنه بيړنۍ ده","Regular INR tests; bleeding is an emergency"),
("Apixaban","Eliquis","د وينې د ټوټو او ځينو سټروکونو د مخنيوي لپاره","Prevents clots and some strokes","د وينې بهېدنې خطر او د درملو تعاملات","Bleeding risk and drug interactions"),
("Insulin glargine","Lantus","د شکرې لپاره اوږداثر انسولين","Long-acting insulin for diabetes","د وينې شکر ټيټوي؛ د انسولين ډول په خپل سر مه بدلوئ","Can cause low blood sugar; never switch insulin without guidance"),
("Gliclazide","Diamicron","د دويم ډول شکرې لپاره","Type 2 diabetes","د وينې شکر ټيټولی شي؛ د خوراک پرېښودل خطر زياتوي","Can cause low blood sugar; missed meals increase risk"),
("Sitagliptin","Januvia","د دويم ډول شکرې لپاره","Type 2 diabetes","د پښتورګو په ناروغۍ کې دوز ارزونه","Dose review is needed in kidney disease"),
("Empagliflozin","Jardiance","د دويم ډول شکرې او ځينو زړه/پښتورګو ناروغيو لپاره","Type 2 diabetes and some heart/kidney conditions","د اوبو کموالی او نادره ketoacidosis؛ د ناروغۍ پر مهال مشوره","Dehydration and rare ketoacidosis; seek advice during illness"),
("Levothyroxine","Eltroxin","د تايرايډ د هورمون کمښت","Underactive thyroid","په منظم ډول يې واخلئ؛ دوز د وينې د ټېسټ له مخې","Take consistently; dose guided by blood tests"),
("Prednisolone","Deltacortril","د التهاب او ځينو حساسيت/معافيت ناروغيو لپاره","Inflammation and selected allergic/immune conditions","اوږدمهاله استعمال ناڅاپه مه بندوئ؛ شکر او انتان خرابولی شي","Do not stop long-term use abruptly; may worsen diabetes/infection"),
("Montelukast","Singulair","د سالنډۍ د کنټرول او الرژۍ لپاره","Asthma control and allergies","د مزاج او خوب بدلونونه؛ د سالنډۍ فوري ژغورونکی نه دی","Mood/sleep changes; not a rescue medicine for an asthma attack"),
("Budesonide inhaler","Pulmicort","د سالنډۍ د اوږدمهاله کنټرول لپاره","Long-term asthma control","د حملې فوري درمل نه دی؛ له استعمال وروسته خوله ومينځئ","Not for immediate attacks; rinse mouth after use"),
("Doxycycline","Vibramycin","د ځينو باکتريايي انتاناتو لپاره","Some bacterial infections","نسخه؛ امېندوارۍ او ماشومانو کې ځانګړې محدوديتونه","Prescription; restrictions apply in pregnancy and children"),
("Cefixime","Suprax","د ځينو باکتريايي انتاناتو لپاره","Some bacterial infections","نسخه؛ د پنسلين/سفالوسپورين حساسيت ياد کړئ","Prescription; report penicillin/cephalosporin allergy"),
("Ceftriaxone","Rocephin","د جدي باکتريايي انتاناتو لپاره تزريقي انټي‌بايوټيک","Injectable antibiotic for serious bacterial infections","يوازې د روغتيايي کارکوونکي له خوا","For administration by healthcare professionals only"),
("Ciprofloxacin","Ciproxin","د ځينو باکتريايي انتاناتو لپاره","Some bacterial infections","نسخه؛ د تاندون او عصبي عوارضو خطر","Prescription; tendon and nerve side-effect risks"),
("Nitrofurantoin","Macrodantin","د ځينو ادراري لارو انتاناتو لپاره","Some urinary tract infections","د پښتورګو فعاليت ارزونه؛ تبه/د ملا درد ژر معاينه غواړي","Check kidney function; fever/flank pain needs prompt review"),
("Terbinafine","Lamisil","د نوکانو او پوستکي فنګسي انتانات","Fungal skin and nail infections","د ځيګر ناروغۍ کې احتياط؛ د اوږدې خولې درملنې مخکې معاينه","Caution with liver disease; assessment before prolonged oral use"),
("Albendazole","Zentel","د ځينو چينجيو/پرازيتونو لپاره","Some worm and parasitic infections","په امېندوارۍ کې د ډاکټر مشوره","Seek clinician advice in pregnancy"),
("Lactulose","Duphalac","د قبض لپاره","Constipation","نس ناستی او د اوبو کموالی رامنځته کولای شي","Can cause diarrhoea and dehydration"),
("Loperamide","Imodium","د ځينو غيرخوني نس ناستو د نښو لپاره","Symptoms of some non-bloody diarrhoea","په وينه لرونکي نس ناستي يا لوړه تبه کې مه کاروئ بې له مشورې","Avoid without advice in bloody diarrhoea or high fever"),
("Famotidine","Pepcid","د معدې تېزاب او سوزش لپاره","Acid reflux and heartburn","د پښتورګو ناروغۍ کې دوز ارزونه","Dose review in kidney disease"),
("Ferrous sulfate","Various brands","د اوسپنې د کمښت لپاره","Iron deficiency","قبض؛ د ماشومانو له لاسرسي لرې وساتئ","Constipation; keep away from children"),
("Folic acid","Folvite","د فولېټ د کمښت لپاره","Folate deficiency","لوړ دوز د ډاکټر په مشوره؛ B12 کمښت پټولای شي","High doses require advice; may mask vitamin B12 deficiency"),
("Vitamin D3","Various brands","د ويټامين ډي کمښت او د هډوکو روغتيا","Vitamin D deficiency and bone health","ډېر استعمال کلسيم لوړوي","Excess can raise calcium"),
("Carbamazepine","Tegretol","د مرګي او ځينو عصبي دردونو لپاره","Epilepsy and some nerve pain","د وينې/ځيګر څارنه؛ ناڅاپه مه بندوئ","Blood/liver monitoring; do not stop abruptly"),
("Levetiracetam","Keppra","د مرګي د ځينو ډولونو لپاره","Some types of epilepsy","خوبولي او د مزاج بدلون؛ ناڅاپه مه بندوئ","Drowsiness and mood changes; do not stop abruptly"),
("Sertraline","Zoloft","د خپګان او اضطراب د ځينو ناروغيو لپاره","Depression and some anxiety disorders","اغېز څو اوونۍ غواړي؛ ناڅاپه مه بندوئ","Takes weeks to work; do not stop abruptly"),
("Mupirocin","Bactroban","د پوستکي د ځينو سطحي باکتريايي انتاناتو لپاره","Some superficial bacterial skin infections","يوازې ټاکلي ځای او موده؛ سترګو ته مه نږدې کوئ","Use only on intended area and duration; avoid eyes"),
("Permethrin 5%","Lyclear","د سکابيز/خارښک لپاره","Scabies","د استعمال لارښوونې او د نږدې تماس کسانو ارزونه مهمه ده","Follow application instructions; close contacts may need assessment"),
("Allopurinol","Zyloric","د يوریک اسيد او نقرس د اوږدمهاله کنټرول لپاره","Long-term uric acid/gout control","د پوستکي دانې يا تڼاکې بيړنۍ ارزونه غواړي","Rash or blisters need urgent assessment"),
]
# Repair the missing separator in the original offline medicine array.
s = s.replace("'Amlodipine|Norvasc, Amlong|د وينې لوړ فشار|High blood pressure|نسخه؛ د پښو پړسوب، سرګرځي|Prescription; ankle swelling, dizziness'", "'Amlodipine|Norvasc, Amlong|د وينې لوړ فشار|High blood pressure|نسخه؛ د پښو پړسوب، سرګرځي|Prescription; ankle swelling, dizziness',")
needle = "].map(x=>x.split('|'));"
assert needle in s
lines = [json.dumps("|".join(row), ensure_ascii=False) for row in extra]
s = s.replace(needle, ",\\n".join(lines) + "\\n" + needle, 1)
s = s.replace("const h=el('h2','NLEM India 2022')", "const h=el('h2',t('د هند د ضروري درملو نوملړ (۲۰۲۲) — د پاکستان رسمي نوملړ نه دی','India Essential Medicines List (2022) — not an official Pakistan list'))")
s = s.replace('<div id="splash"><b>DOCTOR 🏥</b><span>Developed by Azize &amp; others</span></div>', '<div id="splash"><b>DOCTOR 🏥</b></div>')
html.write_text(s, encoding="utf-8")

manifest = app / "app/src/main/AndroidManifest.xml"
m = manifest.read_text(encoding="utf-8")
m = m.replace('<application android:label="DOCTOR 🏥" android:allowBackup="false"', '<application android:label="DOCTOR 🏥" android:icon="@drawable/ic_launcher" android:roundIcon="@drawable/ic_launcher" android:allowBackup="false" android:supportsRtl="true"')
manifest.write_text(m, encoding="utf-8")

main = app / "app/src/main/java/com/azize/doctor/MainActivity.java"
j = main.read_text(encoding="utf-8")
j = j.replace('w.getSettings().setJavaScriptEnabled(true);', 'w.getSettings().setJavaScriptEnabled(true);\n    w.getSettings().setAllowFileAccess(true);\n    w.getSettings().setAllowContentAccess(true);\n    w.getSettings().setSafeBrowsingEnabled(true);')
main.write_text(j, encoding="utf-8")

icon = app / "app/src/main/res/drawable/ic_launcher.xml"
icon.parent.mkdir(parents=True, exist_ok=True)
icon.write_text('''<vector xmlns:android="http://schemas.android.com/apk/res/android" android:width="108dp" android:height="108dp" android:viewportWidth="108" android:viewportHeight="108">
<path android:fillColor="#087F83" android:pathData="M0,0h108v108h-108z"/>
<path android:fillColor="#0A6268" android:pathData="M0,78c18,-12 31,-16 54,-16s38,5 54,16v30h-108z"/>
<path android:fillColor="#FFFFFF" android:pathData="M50,8h8v16h16v8h-16v16h-8v-16h-16v-8h16z"/>
<path android:fillColor="#F2C7A5" android:pathData="M34,55c0,-16 9,-27 20,-27s20,11 20,27v12c0,14 -9,23 -20,23s-20,-9 -20,-23z"/>
<path android:fillColor="#173B50" android:pathData="M30,56c0,-23 11,-34 25,-34 14,0 24,11 24,30 -5,-5 -11,-8 -18,-8 -10,0 -18,4 -31,12z"/>
<path android:fillColor="#FFFFFF" android:pathData="M22,108c2,-22 14,-33 32,-33s30,11 32,33z"/>
<path android:fillColor="#087F83" android:pathData="M47,77h14l-3,31h-8z"/>
<path android:fillColor="#087F83" android:pathData="M28,82c-1,11 5,17 13,17 7,0 10,-5 10,-11h4c0,10 -5,16 -14,16 -12,0 -19,-9 -17,-22z"/>
<path android:fillColor="#FFFFFF" android:pathData="M51,96a5,5 0,1 0,10 0a5,5 0,1 0,-10 0"/>
</vector>''', encoding="utf-8")
with zipfile.ZipFile("DoctorApp.zip", "w", zipfile.ZIP_DEFLATED) as z:
    for f in app.rglob("*"):
        if f.is_file():
            z.write(f, f.relative_to(root))
print("patched", len(extra), "new drug entries")
