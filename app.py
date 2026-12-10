# Vita Care — Health Monitoring
# تشغيل:  pip install streamlit   ثم   streamlit run app.py

import json
from pathlib import Path

import streamlit as st

# ==============================
# Variables — إعدادات وبيانات
# ==============================
APP_NAME = "Vita Care"
PRIMARY = "#0E7C86"
USERNAME = "admin"
PASSWORD = "1234"

PAGES = ["الرئيسية", "الدكاترة", "حجز موعد", "متابعة الصحة", "حسابي"]

APPOINTMENTS_FILE = Path(__file__).parent / "appointments.json"

# ==============================
# List + Dictionary — بيانات الـ 20 دكتور
# ==============================
DOCTORS = [
    {"id": 1, "name": "د. أحمد محمود", "specialty": "قلب", "experience": 15, "rating": 4.9, "price": 400, "available": True},
    {"id": 2, "name": "د. سارة علي", "specialty": "أطفال", "experience": 10, "rating": 4.8, "price": 300, "available": True},
    {"id": 3, "name": "د. محمد حسن", "specialty": "عظام", "experience": 12, "rating": 4.7, "price": 350, "available": False},
    {"id": 4, "name": "د. منى إبراهيم", "specialty": "جلدية", "experience": 8, "rating": 4.6, "price": 250, "available": True},
    {"id": 5, "name": "د. خالد يوسف", "specialty": "باطنة", "experience": 20, "rating": 4.9, "price": 450, "available": True},
    {"id": 6, "name": "د. نور الهدى", "specialty": "نساء وتوليد", "experience": 14, "rating": 4.8, "price": 400, "available": False},
    {"id": 7, "name": "د. عمر فاروق", "specialty": "أنف وأذن", "experience": 9, "rating": 4.5, "price": 250, "available": True},
    {"id": 8, "name": "د. هبة سمير", "specialty": "عيون", "experience": 11, "rating": 4.7, "price": 300, "available": True},
    {"id": 9, "name": "د. ياسر عادل", "specialty": "مخ وأعصاب", "experience": 18, "rating": 4.9, "price": 500, "available": True},
    {"id": 10, "name": "د. ريم طارق", "specialty": "أسنان", "experience": 7, "rating": 4.6, "price": 200, "available": True},
    {"id": 11, "name": "د. مصطفى كمال", "specialty": "قلب", "experience": 22, "rating": 4.8, "price": 550, "available": False},
    {"id": 12, "name": "د. إيمان رضا", "specialty": "أطفال", "experience": 6, "rating": 4.4, "price": 220, "available": True},
    {"id": 13, "name": "د. حسام الدين", "specialty": "عظام", "experience": 16, "rating": 4.7, "price": 380, "available": True},
    {"id": 14, "name": "د. دينا مجدي", "specialty": "جلدية", "experience": 13, "rating": 4.8, "price": 320, "available": True},
    {"id": 15, "name": "د. شريف نبيل", "specialty": "باطنة", "experience": 10, "rating": 4.5, "price": 280, "available": False},
    {"id": 16, "name": "د. لمياء فؤاد", "specialty": "نفسية", "experience": 12, "rating": 4.9, "price": 450, "available": True},
    {"id": 17, "name": "د. كريم عصام", "specialty": "مسالك بولية", "experience": 9, "rating": 4.6, "price": 300, "available": True},
    {"id": 18, "name": "د. آية حمدي", "specialty": "تغذية", "experience": 5, "rating": 4.5, "price": 200, "available": True},
    {"id": 19, "name": "د. طارق سليم", "specialty": "صدر", "experience": 17, "rating": 4.7, "price": 350, "available": True},
    {"id": 20, "name": "د. ملك عبد الله", "specialty": "عيون", "experience": 8, "rating": 4.6, "price": 280, "available": False},
]

# ==============================
# ملف JSON — حفظ وقراءة المواعيد
# ==============================
def load_appointments():
    """بتقرا المواعيد من الملف، ولو مش موجود أو بايظ بترجع لستة فاضية."""
    if not APPOINTMENTS_FILE.exists():
        return []
    try:
        with open(APPOINTMENTS_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
    except (json.JSONDecodeError, OSError):
        return []
    if isinstance(data, list):
        return data
    else:
        return []


def save_appointments(appointments):
    """بتكتب كل المواعيد في الملف."""
    with open(APPOINTMENTS_FILE, "w", encoding="utf-8") as file:
        json.dump(appointments, file, ensure_ascii=False, indent=2)


# ==============================
# Session State — Variables بتتحفظ بين الصفحات
# ==============================
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "user" not in st.session_state:
    st.session_state.user = ""
if "appointments" not in st.session_state:
    st.session_state.appointments = load_appointments()
if "readings" not in st.session_state:
    st.session_state.readings = []

st.set_page_config(page_title=f"{APP_NAME} — Health Monitoring", page_icon="➕", layout="wide")

st.markdown(
    f"""
    <style>
    html, body, [class*="css"] {{ direction: rtl; text-align: right; }}
    .vc-card {{
        border: 1px solid #E3ECEC; border-radius: 14px; padding: 16px;
        background: #FFFFFF; margin-bottom: 14px;
    }}
    .vc-card h4 {{ margin: 0 0 4px 0; color: #12312F; }}
    .vc-tag {{
        display: inline-block; padding: 2px 10px; border-radius: 999px;
        background: #E6F4F4; color: {PRIMARY}; font-size: 13px;
    }}
    .vc-muted {{ color: #5B6B6A; font-size: 14px; line-height: 1.6; }}
    .vc-on {{ color: #1C7C3C; font-weight: 600; }}
    .vc-off {{ color: #A33A2F; font-weight: 600; }}
    .vc-stat {{ border-radius: 14px; padding: 16px; background: #F3F8F8; }}
    .vc-stat b {{ font-size: 26px; color: {PRIMARY}; }}
    </style>
    """,
    unsafe_allow_html=True,
)


# ==============================
# Functions — الكروت والدكاترة
# ==============================
def doctor_card(doctor):
    """بترسم كارت دكتور واحد."""
    if doctor["available"]:
        status = '<span class="vc-on">متاح الآن</span>'
    else:
        status = '<span class="vc-off">غير متاح</span>'

    st.markdown(
        f"""
        <div class="vc-card">
            <h4>{doctor["name"]}</h4>
            <span class="vc-tag">{doctor["specialty"]}</span>
            <p class="vc-muted">
                خبرة {doctor["experience"]} سنة · تقييم {doctor["rating"]} ★<br>
                سعر الكشف: {doctor["price"]} جنيه<br>
                {status}
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def show_doctors(doctors, columns=3):
    """بتعرض قائمة الدكاترة بـ Loop في شبكة."""
    if len(doctors) == 0:
        st.warning("مفيش دكاترة مطابقين للبحث.")
        return
    cols = st.columns(columns)
    for index, doctor in enumerate(doctors):
        with cols[index % columns]:
            doctor_card(doctor)


def stat_card(label, value):
    st.markdown(f'<div class="vc-stat"><span class="vc-muted">{label}</span><br><b>{value}</b></div>', unsafe_allow_html=True)


def get_specialties():
    specialties = []
    for doctor in DOCTORS:
        if doctor["specialty"] not in specialties:
            specialties.append(doctor["specialty"])
    return specialties


def check_reading(heart_rate, systolic, sugar):
    """If / Else للتنبيهات الصحية."""
    alerts = []
    if heart_rate > 100:
        alerts.append(("error", "نبض القلب عالي (أكتر من 100). استشير دكتور قلب."))
    elif heart_rate < 60:
        alerts.append(("warning", "نبض القلب منخفض (أقل من 60)."))
    else:
        alerts.append(("success", "نبض القلب طبيعي."))

    if systolic >= 140:
        alerts.append(("error", "ضغط الدم مرتفع."))
    elif systolic < 90:
        alerts.append(("warning", "ضغط الدم منخفض."))
    else:
        alerts.append(("success", "ضغط الدم طبيعي."))

    if sugar > 180:
        alerts.append(("error", "السكر عالي جدًا."))
    elif sugar < 70:
        alerts.append(("warning", "السكر منخفض."))
    else:
        alerts.append(("success", "مستوى السكر طبيعي."))
    return alerts


# ==============================
# صفحات التطبيق
# ==============================
def login_page():
    st.markdown(f"<h1 style='text-align:center;color:{PRIMARY}'>{APP_NAME}</h1>", unsafe_allow_html=True)
    st.markdown("<h3 style='text-align:center'>Welcome Back!</h3>", unsafe_allow_html=True)

    _, center, _ = st.columns([1, 1.2, 1])
    with center:
        with st.form("login"):
            username = st.text_input("اسم المستخدم")
            password = st.text_input("كلمة السر", type="password")
            submitted = st.form_submit_button("دخول", use_container_width=True)

        if submitted:
            if username == "" or password == "":
                st.warning("من فضلك اكتب اسم المستخدم وكلمة السر.")
            elif username == USERNAME and password == PASSWORD:
                st.session_state.logged_in = True
                st.session_state.user = username
                st.rerun()
            else:
                st.error("بيانات الدخول غلط.")
        st.caption(f"للتجربة: {USERNAME} / {PASSWORD}")


def home_page():
    st.title(f"أهلاً يا {st.session_state.user} 👋")
    st.write("تابع صحتك واحجز مع أفضل الدكاترة من مكان واحد.")

    available_count = 0
    for doctor in DOCTORS:
        if doctor["available"]:
            available_count += 1

    c1, c2, c3 = st.columns(3)
    with c1:
        stat_card("عدد الدكاترة", len(DOCTORS))
    with c2:
        stat_card("متاحين الآن", available_count)
    with c3:
        stat_card("مواعيدك", len(st.session_state.appointments))

    st.subheader("أعلى الدكاترة تقييمًا")
    top_doctors = sorted(DOCTORS, key=lambda d: d["rating"], reverse=True)[:3]
    show_doctors(top_doctors)


def doctors_page():
    st.title("الدكاترة")
    search = st.text_input("ابحث بالاسم")
    specialty = st.selectbox("التخصص", ["الكل"] + get_specialties())
    only_available = st.checkbox("المتاحين بس")

    results = []
    for doctor in DOCTORS:
        if search and search not in doctor["name"]:
            continue
        if specialty != "الكل" and doctor["specialty"] != specialty:
            continue
        if only_available and not doctor["available"]:
            continue
        results.append(doctor)

    st.caption(f"{len(results)} دكتور")
    show_doctors(results)


def booking_page():
    st.title("حجز موعد")
    available = [d for d in DOCTORS if d["available"]]
    names = [f'{d["name"]} — {d["specialty"]}' for d in available]

    with st.form("booking"):
        choice = st.selectbox("اختار الدكتور", names)
        date = st.date_input("التاريخ")
        time = st.time_input("الوقت")
        notes = st.text_area("ملاحظات (اختياري)")
        submitted = st.form_submit_button("احجز")

    if submitted:
        doctor = available[names.index(choice)]
        st.session_state.appointments.append(
            {"doctor": doctor["name"], "specialty": doctor["specialty"], "date": str(date), "time": time.strftime("%H:%M"), "price": doctor["price"], "notes": notes}
        )
        save_appointments(st.session_state.appointments)
        st.success(f'تم الحجز مع {doctor["name"]} يوم {date} واتحفظ في الملف.')

    st.subheader("مواعيدي")
    if st.session_state.appointments:
        for index, appointment in enumerate(st.session_state.appointments):
            info, action = st.columns([5, 1])
            with info:
                st.markdown(
                    f'**{appointment["doctor"]}** — {appointment["specialty"]} · '
                    f'{appointment["date"]} الساعة {appointment["time"]} · {appointment["price"]} جنيه'
                )
            with action:
                if st.button("إلغاء", key=f"cancel_{index}"):
                    st.session_state.appointments.pop(index)
                    save_appointments(st.session_state.appointments)
                    st.rerun()
    else:
        st.info("لسه معندكش مواعيد.")


def health_page():
    st.title("متابعة الصحة")
    c1, c2, c3 = st.columns(3)
    with c1:
        heart_rate = st.number_input("نبض القلب (bpm)", 30, 220, 75)
    with c2:
        systolic = st.number_input("الضغط الانقباضي (mmHg)", 60, 250, 120)
    with c3:
        sugar = st.number_input("السكر (mg/dL)", 30, 500, 100)

    if st.button("سجّل القراءة"):
        st.session_state.readings.append({"heart_rate": heart_rate, "systolic": systolic, "sugar": sugar})
        for level, message in check_reading(heart_rate, systolic, sugar):
            match level:
                case "error":
                    st.error(message)
                case "warning":
                    st.warning(message)
                case _:
                    st.success(message)

    if st.session_state.readings:
        st.subheader("القراءات السابقة")
        st.line_chart(st.session_state.readings)


def profile_page():
    st.title("حسابي")
    st.write(f"**اسم المستخدم:** {st.session_state.user}")
    st.write(f"**عدد المواعيد:** {len(st.session_state.appointments)}")
    st.write(f"**عدد القراءات:** {len(st.session_state.readings)}")

    total = 0
    for appointment in st.session_state.appointments:
        total += appointment["price"]
    st.write(f"**إجمالي الكشوفات:** {total} جنيه")

    if st.button("تسجيل الخروج"):
        st.session_state.logged_in = False
        st.session_state.user = ""
        st.rerun()


# ==============================
# التشغيل — If / Else للدخول + match-case للتنقل
# ==============================
if not st.session_state.logged_in:
    login_page()
else:
    st.sidebar.markdown(f"<h2 style='color:{PRIMARY}'>{APP_NAME}</h2>", unsafe_allow_html=True)
    page = st.sidebar.radio("القائمة", PAGES)

    match page:
        case "الرئيسية":
            home_page()
        case "الدكاترة":
            doctors_page()
        case "حجز موعد":
            booking_page()
        case "متابعة الصحة":
            health_page()
        case "حسابي":
            profile_page()
