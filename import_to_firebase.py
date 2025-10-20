import json
import os
import firebase_admin
from firebase_admin import credentials, firestore

# -------------------- إعداد Firebase --------------------
FIREBASE_KEY_PATH = os.getenv("FIREBASE_KEY_PATH", "serviceAccountKey.json")

cred = credentials.Certificate(FIREBASE_KEY_PATH)
firebase_admin.initialize_app(cred)
db = firestore.client()

# -------------------- قراءة ملفات JSON --------------------
with open("data.json", "r", encoding="utf-8-sig") as f:
    students_data = json.load(f)

try:
    with open("result.json", "r", encoding="utf-8-sig") as f:
        results_data = json.load(f)
except FileNotFoundError:
    results_data = {}

# -------------------- رفع بيانات الطلاب --------------------
def import_students():
    for national_id, student in students_data.items():
        db.collection("students").document(national_id).set(student)
        print(f"✅ تم إضافة بيانات الطالب: {student.get('name', national_id)}")

# -------------------- رفع نتائج الطلاب --------------------
def import_results():
    for national_id, result in results_data.items():
        db.collection("results").document(national_id).set(result)
        print(f"✅ تم إضافة النتيجة للرقم القومي: {national_id}")

# -------------------- التنفيذ --------------------
if __name__ == "__main__":
    print("🚀 جاري رفع بيانات الطلاب...")
    import_students()
    print("🚀 جاري رفع نتائج الطلاب...")
    import_results()
    print("🎉 تم رفع كل البيانات بنجاح!")
