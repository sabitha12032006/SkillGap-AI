import streamlit as st
from pypdf import PdfReader

from skill_engine import (
    extract_skills,
    calculate_match,
    find_skill_gaps,
    find_strong_skills
)

from roadmap import (
    generate_roadmap,
    recommend_project
)


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="SkillGap AI",
    page_icon="🎯",
    layout="wide"
)


# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

.main {
    background-color: #f7f9fc;
}

.title {
    font-size: 42px;
    font-weight: 800;
    text-align: center;
}

.subtitle {
    text-align: center;
    color: #666;
    font-size: 18px;
    margin-bottom: 40px;
}

.card {
    background: white;
    padding: 25px;
    border-radius: 15px;
    box-shadow: 0px 4px 15px rgba(0,0,0,0.08);
    margin-bottom: 20px;
}

.skill {
    display: inline-block;
    padding: 8px 14px;
    margin: 5px;
    border-radius: 20px;
    background: #e8f5e9;
    color: #1b5e20;
    font-weight: 600;
}

.gap {
    display: inline-block;
    padding: 8px 14px;
    margin: 5px;
    border-radius: 20px;
    background: #ffebee;
    color: #b71c1c;
    font-weight: 600;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown(
    '<div class="title">🎯 SkillGap AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'AI-Powered Career Readiness Analyzer'
    '</div>',
    unsafe_allow_html=True
)


st.write(
    "Upload your resume and provide a job description "
    "to discover your strengths, skill gaps and personalized career roadmap."
)


# --------------------------------------------------
# INPUT SECTION
# --------------------------------------------------

col1, col2 = st.columns(2)


with col1:

    st.subheader("📄 Upload Resume")

    resume_file = st.file_uploader(
        "Upload your resume",
        type=["pdf"]
    )


with col2:

    st.subheader("💼 Job Description")

    job_description = st.text_area(
        "Paste the job description here",
        height=250,
        placeholder="Paste the complete job description..."
    )


# --------------------------------------------------
# PDF EXTRACTION
# --------------------------------------------------

def extract_resume_text(file):

    reader = PdfReader(file)

    text = ""

    for page in reader.pages:

        page_text = page.extract_text()

        if page_text:
            text += page_text

    return text


# --------------------------------------------------
# ANALYZE BUTTON
# --------------------------------------------------

if st.button(
    "🚀 Analyze Career Readiness",
    use_container_width=True
):

    if resume_file is None:

        st.warning("Please upload your resume.")

        st.stop()


    if not job_description.strip():

        st.warning("Please enter the job description.")

        st.stop()


    # Extract resume text

    with st.spinner("Analyzing resume..."):

        resume_text = extract_resume_text(resume_file)


    # Extract skills

    resume_skills = extract_skills(resume_text)

    job_skills = extract_skills(job_description)


    # Calculate score

    score = calculate_match(
        resume_skills,
        job_skills
    )


    # Find strong skills

    strong_skills = find_strong_skills(
        resume_skills,
        job_skills
    )


    # Find gaps

    skill_gaps = find_skill_gaps(
        resume_skills,
        job_skills
    )


    # --------------------------------------------------
    # RESULTS
    # --------------------------------------------------

    st.divider()

    st.header("📊 Career Readiness Analysis")


    # SCORE

    col1, col2, col3 = st.columns(3)


    with col1:

        st.metric(
            "Career Readiness",
            f"{score}%"
        )


    with col2:

        st.metric(
            "Strong Skills",
            len(strong_skills)
        )


    with col3:

        st.metric(
            "Skill Gaps",
            len(skill_gaps)
        )


    # Progress bar

    st.progress(
        score / 100
    )


    # --------------------------------------------------
    # SKILL ANALYSIS
    # --------------------------------------------------

    col1, col2 = st.columns(2)


    with col1:

        st.subheader("✅ Strong Skills")

        if strong_skills:

            for skill in strong_skills:

                st.markdown(
                    f'<span class="skill">✓ {skill}</span>',
                    unsafe_allow_html=True
                )

        else:

            st.info(
                "No matching skills were detected."
            )


    with col2:

        st.subheader("❌ Skill Gaps")

        if skill_gaps:

            for skill in skill_gaps:

                st.markdown(
                    f'<span class="gap">✕ {skill}</span>',
                    unsafe_allow_html=True
                )

        else:

            st.success(
                "🎉 No major skill gaps detected!"
            )


    # --------------------------------------------------
    # ALL DETECTED SKILLS
    # --------------------------------------------------

    st.divider()

    st.subheader("🔍 Skills Detected in Resume")

    if resume_skills:

        st.write(
            ", ".join(resume_skills)
        )

    else:

        st.warning(
            "No recognized skills detected."
        )


    # --------------------------------------------------
    # ROADMAP
    # --------------------------------------------------

    st.divider()

    st.header("🗺️ Personalized Learning Roadmap")


    roadmap = generate_roadmap(skill_gaps)


    if roadmap:

        for item in roadmap:

            st.markdown(
                f"""
                ### WEEK {item['week']}

                **🎯 {item['skill']}**

                📚 Learn: {item['topic']}

                💻 Practice Project: **{item['project']}**

                ---
                """
            )

    else:

        st.success(
            "Your current skill set already covers the detected job requirements!"
        )


    # --------------------------------------------------
    # PROJECT RECOMMENDATION
    # --------------------------------------------------

    st.header("🚀 Recommended Gap-Closing Project")


    project = recommend_project(skill_gaps)


    st.markdown(
        f"""
        <div class="card">

        <h2>💡 {project['title']}</h2>

        <p>{project['description']}</p>

        <b>Skills you'll practice:</b>

        <br><br>

        {" ".join(
            [f"<span class='skill'>{skill}</span>"
             for skill in project['skills']]
        )}

        </div>
        """,
        unsafe_allow_html=True
    )


    # --------------------------------------------------
    # FINAL MESSAGE
    # --------------------------------------------------

    st.divider()

    if score >= 80:

        st.success(
            "🔥 You're highly prepared for this role!"
        )

    elif score >= 60:

        st.info(
            "👍 You're on the right track. "
            "Close the identified skill gaps to become job-ready."
        )

    elif score >= 40:

        st.warning(
            "📚 You have a foundation, but several important "
            "skills need improvement."
        )

    else:

        st.error(
            "🚧 Significant skill gaps detected. "
            "Follow the roadmap to build your career readiness."
        )