
import streamlit as st

from task import explain_code_task


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AI Code Explainer",
    page_icon="💻",
    layout="wide"
)


# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>

.stApp {
    background-color: #F3D1DC;
}


/* Main title */

.title {
    text-align: center;
    color: #1F4E79;
    font-size: 44px;
    font-weight: bold;
    margin-top: 10px;
}


/* Subtitle */

.subtitle {
    text-align: center;
    color: #555555;
    font-size: 18px;
    margin-bottom: 30px;
}


/* Cards */

.card {
    background-color: #EAF4FF;
    padding: 20px;
    border-radius: 15px;
    border: 1px solid #D9E2EC;
    margin-bottom: 20px;
}
/* Sidebar background */
[data-testid="stSidebar"] {
    background-color: #1E293B;
}

/* Sidebar text */
[data-testid="stSidebar"] * {
    color: #FFFFFF;
}

/* Section titles */

.section-title {
    color: #1F4E79;
    font-size: 24px;
    font-weight: bold;
}


/* Code box */

.code-box {
    background-color: #F1F5F9;
    color: #EAF4FF;
    padding: 20px;
    border-radius: 10px;
    font-family: monospace;
}


/* Footer */

.footer {
    text-align: center;
    color: #777777;
    margin-top: 40px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# HEADER
# ==========================================

st.markdown(
    '<div class="title">💻 AI Code Explainer</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Convert complex code into simple, plain-English explanations'
    '</div>',
    unsafe_allow_html=True
)


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.header("⚙️ Code Explainer")

    st.write(
        "This application helps non-technical users "
        "understand programming code."
    )

    st.divider()

    st.write("### Supported Languages")

    st.write("🐍 Python")
    st.write("🌐 JavaScript")
    st.write("☕ Java")
    st.write("⚙️ C++")
    st.write("🔧 C")

    st.divider()

    st.info(
        "Paste your code into the editor and click "
        "'Explain Code'."
    )


# ==========================================
# MAIN COLUMNS
# ==========================================

left_column, right_column = st.columns(
    [1, 1]
)


# ==========================================
# CODE INPUT
# ==========================================

with left_column:

    st.markdown(
        '<div class="section-title">'
        '📝 Enter Your Code'
        '</div>',
        unsafe_allow_html=True
    )

    code = st.text_area(
        "Paste your code below:",
        height=450,
        placeholder="""Example:

def greet(name):
    message = "Hello " + name
    print(message)
    return message
""",
        label_visibility="collapsed"
    )


    # Explain button

    explain_button = st.button(
        "🔍 Explain Code",
        use_container_width=True
    )


# ==========================================
# RIGHT SIDE
# ==========================================

with right_column:

    st.markdown(
        '<div class="section-title">'
        '💡 Explanation'
        '</div>',
        unsafe_allow_html=True
    )


    if explain_button:

        # ==========================================
        # CHECK CODE
        # ==========================================

        if not code.strip():

            st.warning(
                "⚠️ Please enter some code first."
            )

        else:

            # ==========================================
            # RUN TASK
            # ==========================================

            with st.spinner(
                "🤖 Analyzing your code..."
            ):

                result = explain_code_task(
                    code
                )


            # ==========================================
            # LANGUAGE
            # ==========================================

            st.success(
                f"💻 Detected Language: "
                f"{result['language']}"
            )


            # ==========================================
            # SUMMARY
            # ==========================================

            st.subheader(
                "📝 Simple Explanation"
            )

            st.info(
                result["summary"]
            )


            # ==========================================
            # STATISTICS
            # ==========================================

            st.subheader(
                "📊 Code Statistics"
            )

            statistics = result["statistics"]

            stat1, stat2, stat3, stat4 = st.columns(4)


            with stat1:

                st.metric(
                    "Total Lines",
                    statistics["total_lines"]
                )


            with stat2:

                st.metric(
                    "Code Lines",
                    statistics["code_lines"]
                )


            with stat3:

                st.metric(
                    "Comments",
                    statistics["comments"]
                )


            with stat4:

                st.metric(
                    "Characters",
                    statistics["characters"]
                )


            # ==========================================
            # STEP-BY-STEP EXPLANATION
            # ==========================================

            st.subheader(
                "🔎 Step-by-Step Explanation"
            )


            for step in result["steps"]:

                st.markdown(
                    f"**Line {step['line']}**"
                )

                st.code(
                    step["code"],
                    language=None
                )

                st.write(
                    "👉 " + step["explanation"]
                )

                st.divider()


# ==========================================
# FOOTER
# ==========================================

st.markdown(
    '<div class="footer">'
    '💻 AI Code Explainer | Simple explanations '
    'for everyone'
    '</div>',
    unsafe_allow_html=True
)

