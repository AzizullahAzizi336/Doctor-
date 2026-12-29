import zipfile, shutil
from pathlib import Path
root=Path("work")
root.mkdir(exist_ok=True)
with zipfile.ZipFile("DoctorApp.zip") as z:
    z.extractall(root)
app=root/"DoctorApp"
html=app/"app/src/main/assets/index.html"
html.write_text(Path("doctor-index.html").read_text(encoding="utf-8"),encoding="utf-8")
manifest=app/"app/src/main/AndroidManifest.xml"
m=manifest.read_text(encoding="utf-8")
m=m.replace('<application android:label="DOCTOR 🏥" android:allowBackup="false"','<application android:label="DOCTOR 🏥" android:icon="@drawable/ic_launcher" android:roundIcon="@drawable/ic_launcher" android:allowBackup="false" android:supportsRtl="true"')
manifest.write_text(m,encoding="utf-8")
main=app/"app/src/main/java/com/azize/doctor/MainActivity.java"
if main.exists():
    j=main.read_text(encoding="utf-8")
    if 'setJavaScriptEnabled(true);' in j and 'setAllowFileAccess(true);' not in j:
        j=j.replace('setJavaScriptEnabled(true);','setJavaScriptEnabled(true);\n    w.getSettings().setAllowFileAccess(true);\n    w.getSettings().setAllowContentAccess(true);')
    main.write_text(j,encoding="utf-8")
