import streamlit as st
import pandas as pd
import os

st.set_page_config(page_title="عيادة الأسنان الاحترافية", layout="wide", page_icon="🦷")

# تغيير الامتداد إلى xlsx (إكسيل حقيقي)
DB_FILE = "clinic_data.xlsx"
COLUMNS = ["الاسم", "الهاتف", "الإجراء", "التكلفة", "التاريخ", "الموعد القادم"]

# وظيفة لتحميل البيانات
def load_data():
    if os.path.exists(DB_FILE):
        return pd.read_excel(DB_FILE, dtype={'الهاتف': str})
    return pd.DataFrame(columns=COLUMNS)

# وظيفة لحفظ البيانات
def save_data(df):
    df.to_excel(DB_FILE, index=False)

st.title("🏥 نظام العيادة (نسخة الإكسيل الاحترافية)")

menu = ["إضافة مريض", "البحث والسجلات"]
choice = st.sidebar.selectbox("القائمة", menu)

if choice == "إضافة مريض":
    with st.form("patient_form", clear_on_submit=True):
        col1, col2 = st.columns(2)
        with col1:
            name = st.text_input("اسم المريض")
            phone = st.text_input("رقم الهاتف (سيحفظ الصفر كما هو)")
        with col2:
            proc = st.selectbox("نوع المعالجة", ["حشو", "خلع", "تنظيف", "تقويم"])
            price = st.number_input("التكلفة", min_value=0)
        
        date_next = st.date_input("الموعد القادم")
        
        if st.form_submit_button("حفظ البيانات"):
            if name and phone:
                df = load_data()
                new_row = pd.DataFrame([[name, str(phone), proc, price, pd.Timestamp.now().strftime('%Y-%m-%d'), date_next]], columns=COLUMNS)
                df = pd.concat([df, new_row], ignore_index=True)
                save_data(df)
                st.success(f"تم الحفظ! يمكنك فتح ملف {DB_FILE} الآن وستجد العربية سليمة.")
                st.balloons()

elif choice == "البحث والسجلات":
    df = load_data()
    search = st.text_input("بحث بالاسم أو الرقم")
    if search:
        results = df[df['الاسم'].str.contains(search, na=False) | df['الهاتف'].str.contains(search, na=False)]
        st.dataframe(results, use_container_width=True)
    else:
        st.dataframe(df, use_container_width=True)