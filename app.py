
import streamlit as st
import re
from urllib.parse import quote_plus

st.set_page_config(
    page_title="بصيرة | BASEERA",
    page_icon="🛡️",
    layout="wide"
)

# =========================
# Visual Identity
# =========================

st.markdown("""
<style>
.stApp {
    background-color: #F5F3ED;
    color: #202C28;
}
[data-testid="stSidebar"] {
    background-color: #103D30;
}
[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}
.stMarkdown, .stText, p, h1, h2, h3 {
    direction: rtl;
    text-align: right;
}
textarea {
    direction: rtl;
    text-align: right;
}
.hero {
    background: linear-gradient(135deg,#103D30,#23634D);
    padding: 40px;
    border-radius: 18px;
    color: white;
    text-align: center;
    direction: rtl;
    margin-bottom: 25px;
}
.hero h1 {
    color: white;
    text-align: center;
    font-size: 48px;
}
.hero p {
    color: #E9E0C8;
    text-align: center;
    font-size: 19px;
}
.feature {
    background: white;
    border: 1px solid #DDD9CE;
    border-right: 5px solid #B99B59;
    padding: 22px;
    border-radius: 12px;
    margin-bottom: 15px;
    direction: rtl;
    text-align: right;
    min-height: 150px;
}
.feature h3 {
    color: #103D30;
}
.stButton > button {
    background-color: #103D30;
    color: white;
    border-radius: 8px;
    width: 100%;
    border: none;
}
</style>
""", unsafe_allow_html=True)

# =========================
# Navigation
# =========================

st.sidebar.title("🛡️ بصيرة")
st.sidebar.caption("BASEERA | Media Verification")

page = st.sidebar.radio(
    "أقسام المنصة",
    [
        "الرئيسية",
        "تحليل الأخبار",
        "التحقق من الوسائط",
        "أساليب التضليل",
        "مختبر الوعي الإعلامي",
        "المصادر الموثوقة"
    ]
)

st.sidebar.markdown("---")
st.sidebar.markdown(
    "مبادرة طلابية في الإعلام والاتصال"
)
st.sidebar.caption("المملكة العربية السعودية")

# =========================
# Home
# =========================

if page == "الرئيسية":

    st.markdown("""
    <div class="hero">
        <h1>بصيرة | BASEERA</h1>
        <p>الحقيقة تبدأ بالتحقق</p>
        <p>منصة تفاعلية لتعزيز الوعي الإعلامي
        ومواجهة التضليل الرقمي</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("## نحو مجتمع أكثر وعيًا")

    st.write("""
    مبادرة إعلامية طلابية تهدف إلى تعزيز
    مهارات التحقق من المحتوى الرقمي،
    والتوعية بأساليب التضليل المدعومة
    بالذكاء الاصطناعي، وترسيخ المسؤولية
    الإعلامية قبل تداول المعلومات.
    """)

    features = [
        ("🔍 تحليل الأخبار",
         "فحص المؤشرات اللغوية والادعاءات التي تحتاج إلى تحقق."),
        ("🖼️ التحقق من الوسائط",
         "أدوات للتحقق من الصور ومقاطع الفيديو وسياقها."),
        ("🤖 أساليب التضليل",
         "التعرف على التزييف العميق واستنساخ الأصوات."),
        ("🎯 مختبر الوعي",
         "اختبار تفاعلي لقياس مهارات التحقق الإعلامي."),
        ("📚 المصادر الموثوقة",
         "الوصول إلى المصادر الرسمية وأدوات التحقق."),
        ("🛡️ المسؤولية الإعلامية",
         "تعزيز ثقافة التحقق قبل النشر والمشاركة.")
    ]

    cols = st.columns(3)

    for i, (title, desc) in enumerate(features):
        with cols[i % 3]:
            st.markdown(
                f"""
                <div class="feature">
                <h3>{title}</h3>
                <p>{desc}</p>
                </div>
                """,
                unsafe_allow_html=True
            )

    st.info(
        "تحقق قبل أن تصدق، وفكر قبل أن تشارك."
    )

# =========================
# News Analysis
# =========================

elif page == "تحليل الأخبار":

    st.title("🔍 مختبر تحليل الأخبار")

    st.write("""
    أدخل نصًا متداولًا لفحص بعض المؤشرات
    اللغوية التي تستدعي التحقق الإعلامي.
    """)

    news = st.text_area(
        "نص الخبر أو الادعاء",
        height=220,
        placeholder="ألصق النص هنا...",
        max_chars=15000
    )

    if st.button("فحص المحتوى"):

        if not news.strip():
            st.warning("يرجى إدخال نص أولًا.")

        else:

            indicators = {
                "لغة مثيرة للاستعجال": [
                    "عاجل", "خطير", "كارثة",
                    "انشر بسرعة", "قبل الحذف"
                ],
                "ادعاءات غير منسوبة بوضوح": [
                    "مصادر خاصة", "مصدر مجهول",
                    "يقال", "تسريبات", "مصادر مطلعة"
                ],
                "لغة قطعية تحتاج إلى أدلة": [
                    "مؤكد 100", "بلا شك",
                    "الحقيقة الكاملة", "دون أي شك"
                ],
                "عبارات تحث على المشاركة": [
                    "انشر الخبر", "شارك فورًا",
                    "أرسل للجميع", "انشرها"
                ]
            }

            findings = []

            for category, words in indicators.items():
                matches = [
                    word for word in words
                    if word in news
                ]
                if matches:
                    findings.append(
                        (category, matches)
                    )

            c1, c2, c3 = st.columns(3)

            c1.metric("عدد الكلمات", len(news.split()))
            c2.metric("فئات المؤشرات", len(findings))
            c3.metric(
                "الروابط المذكورة",
                len(re.findall(r"https?://\S+", news))
            )

            st.subheader("نتائج الفحص الأولي")

            if findings:
                for category, matches in findings:
                    st.warning(
                        category + ": " +
                        "، ".join(matches)
                    )
            else:
                st.info("""
                لم تظهر مؤشرات من القاموس المستخدم.
                وهذا لا يثبت صحة الخبر.
                """)

            st.subheader("خطوات التحقق المقترحة")

            st.markdown("""
            - تحديد المصدر الأصلي للادعاء.
            - مراجعة تاريخ النشر وسياق الحدث.
            - البحث عن أدلة مستقلة وموثوقة.
            - مراجعة البيانات الرسمية ذات الصلة.
            - عدم مشاركة المحتوى قبل التحقق.
            """)

            query = quote_plus(news[:250])

            st.link_button(
                "البحث عن الادعاء",
                "https://www.google.com/search?q=" + query
            )

            st.caption(
                "الفحص يعتمد على قواعد لغوية أولية، "
                "ولا يمثل حكمًا على صحة الخبر "
                "أو كشفًا مؤكدًا للذكاء الاصطناعي."
            )

# =========================
# Media Verification
# =========================

elif page == "التحقق من الوسائط":

    st.title("🖼️ التحقق من الصور والفيديو")

    uploaded = st.file_uploader(
        "رفع صورة لفحصها بصريًا",
        type=["jpg", "jpeg", "png", "webp"]
    )

    if uploaded is not None:
        st.image(
            uploaded,
            caption="الصورة المرفوعة"
        )

        st.write("اسم الملف:", uploaded.name)
        st.write(
            "حجم الملف:",
            round(uploaded.size / 1024, 2),
            "KB"
        )

        st.info("""
        عرض الصورة لا يثبت أصالتها.
        استخدم البحث العكسي للتحقق من
        مصدرها وتاريخها وسياقها.
        """)

    st.subheader("قائمة التحقق البصري")

    items = [
        "تحققت من المصدر الأصلي",
        "راجعت تاريخ الصورة أو الفيديو",
        "استخدمت البحث العكسي عن الصور",
        "قارنت المحتوى بمصادر مستقلة",
        "تحققت من سياق الحدث"
    ]

    completed = sum(
        st.checkbox(item, key=f"media_{i}")
        for i, item in enumerate(items)
    )

    st.progress(completed / len(items))

    st.write(
        f"اكتمال إجراءات التحقق: "
        f"{completed} من {len(items)}"
    )

    st.caption(
        "هذا المؤشر يقيس اكتمال الخطوات "
        "وليس نسبة صحة المحتوى."
    )

    st.link_button(
        "Google Lens",
        "https://lens.google.com/"
    )

    st.link_button(
        "InVID - التحقق من الفيديو",
        "https://www.invid-project.eu/"
    )

    st.link_button(
        "Content Credentials",
        "https://contentcredentials.org/verify"
    )

# =========================
# AI Misinformation
# =========================

elif page == "أساليب التضليل":

    st.title("🤖 التضليل في عصر الذكاء الاصطناعي")

    techniques = [
        (
            "التزييف العميق | Deepfake",
            "إنتاج مقاطع مرئية اصطناعية أو معدلة "
            "قد تنسب أقوالًا أو أفعالًا غير حقيقية لأشخاص.",
            "مراجعة المصدر الأصلي ومقارنة المقطع "
            "بالتسجيلات الموثوقة."
        ),
        (
            "استنساخ الأصوات | Voice Cloning",
            "توليد أصوات اصطناعية تشبه أصوات أشخاص حقيقيين.",
            "التحقق عبر قناة اتصال مستقلة "
            "وعدم الاعتماد على الصوت وحده."
        ),
        (
            "الصور الاصطناعية | Synthetic Images",
            "إنتاج صور واقعية المظهر لأحداث غير حقيقية.",
            "البحث العكسي وفحص منشأ الصورة وسياقها."
        ),
        (
            "الحسابات الآلية | Social Bots",
            "استخدام حسابات آلية أو منسقة لتضخيم "
            "انتشار محتوى معين.",
            "فحص مصدر الادعاء وعدم اعتبار كثرة "
            "التفاعل دليلًا على صحته."
        ),
        (
            "انتحال الهوية الإعلامية",
            "نشر محتوى مزيف يشبه منشورات المؤسسات الرسمية.",
            "الرجوع إلى الموقع أو الحساب الرسمي مباشرة."
        )
    ]

    for title, description, verification in techniques:

        with st.expander(title):
            st.markdown("**التعريف**")
            st.write(description)
            st.markdown("**كيف تتحقق؟**")
            st.write(verification)

    st.info("""
    لا يُنسب أي نشاط تضليلي إلى جهة معينة
    دون أدلة موثقة ومستقلة.
    """)

# =========================
# Interactive Quiz
# =========================

elif page == "مختبر الوعي الإعلامي":

    st.title("🎯 اختبر وعيك الإعلامي")

    st.caption(
        "جميع السيناريوهات التالية افتراضية "
        "ومخصصة للتوعية الإعلامية."
    )

    questions = [
        (
            "وصلتك رسالة عاجلة من مصدر مجهول "
            "تطلب منك نشرها فورًا. ماذا تفعل؟",
            ["أنشرها فورًا",
             "أتحقق من مصدرها قبل النشر",
             "أعتبرها صحيحة لكثرة تداولها"],
            1
        ),
        (
            "هل الصورة الواقعية المظهر "
            "تُعد دليلًا كافيًا على وقوع الحدث؟",
            ["نعم", "لا", "إذا حصلت على إعجابات كثيرة"],
            1
        ),
        (
            "ما الأداة المناسبة للبحث العكسي عن الصور؟",
            ["Google Lens", "آلة حاسبة", "برنامج كتابة"],
            0
        ),
        (
            "هل يمكن للذكاء الاصطناعي تقليد صوت إنسان؟",
            ["لا", "نعم", "فقط في الأفلام"],
            1
        ),
        (
            "هل غياب مؤشرات التضليل اللغوية "
            "يثبت صحة الخبر؟",
            ["نعم", "لا", "دائمًا"],
            1
        )
    ]

    answers = []

    with st.form("awareness_quiz"):

        for i, (question, options, correct) in enumerate(questions):

            answer = st.radio(
                f"{i + 1}. {question}",
                options,
                index=None,
                key=f"q_{i}"
            )

            answers.append(answer)

        submitted = st.form_submit_button(
            "عرض النتيجة"
        )

    if submitted:

        if any(answer is None for answer in answers):
            st.warning("يرجى الإجابة عن جميع الأسئلة.")

        else:

            score = sum(
                answers[i] == options[correct]
                for i, (_, options, correct)
                in enumerate(questions)
            )

            st.metric(
                "نتيجتك",
                f"{score} / {len(questions)}"
            )

            st.progress(score / len(questions))

            for i, (question, options, correct) in enumerate(questions):

                if answers[i] == options[correct]:
                    st.success(f"السؤال {i+1}: إجابة صحيحة")
                else:
                    st.error(
                        f"السؤال {i+1}: الإجابة الصحيحة هي "
                        + options[correct]
                    )

            st.caption(
                "اختبار توعوي مبسط وليس مقياسًا "
                "علميًا معتمدًا للوعي الإعلامي."
            )

# =========================
# Trusted Sources
# =========================

elif page == "المصادر الموثوقة":

    st.title("📚 دليل المصادر وأدوات التحقق")

    st.subheader("المصادر الرسمية السعودية")

    sources = [
        ("وكالة الأنباء السعودية - واس",
         "https://www.spa.gov.sa/"),
        ("وزارة الإعلام",
         "https://media.gov.sa/"),
        ("وزارة الداخلية",
         "https://www.moi.gov.sa/"),
        ("الهيئة الوطنية للأمن السيبراني",
         "https://nca.gov.sa/"),
        ("الهيئة السعودية للبيانات والذكاء الاصطناعي",
         "https://sdaia.gov.sa/")
    ]

    for name, url in sources:
        st.link_button(name, url)

    st.subheader("أدوات التحقق والتثقيف الإعلامي")

    st.link_button(
        "Google Fact Check Explorer",
        "https://toolbox.google.com/factcheck/explorer"
    )

    st.link_button(
        "UNESCO - التربية الإعلامية والمعلوماتية",
        "https://www.unesco.org/en/media-information-literacy"
    )

    st.info("""
    قارن الادعاءات بالمصادر الأصلية
    والأدلة المستقلة، وميز بين الخبر
    والرأي والمعلومات غير المؤكدة.
    """)

# =========================
# Footer
# =========================

st.markdown("---")

st.markdown("""
<div style="text-align:center;direction:rtl;color:#52645C;">
    <b>بصيرة | BASEERA</b><br>
    مبادرة طلابية في الإعلام والاتصال<br>
    الوعي الإعلامي مسؤولية مجتمعية<br>
    2026
</div>
""", unsafe_allow_html=True)
