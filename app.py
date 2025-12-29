import streamlit as st
from datetime import datetime, timedelta

# Professional Avatars
CHATBOT_AVATAR = "https://www.shutterstock.com/image-illustration/3d-ai-chatbot-head-chat-600nw-2699788035.jpg"  # Sleek 3D AI assistant
USER_AVATAR = "https://media.istockphoto.com/id/1191487541/vector/personal-info-data-icon-identification-card-icon-personal-info-data-icon-user-or-profile.jpg?s=612x612&w=0&k=20&c=Sx-EKSpX-KUcAT4bGqWvtv3xW5M1-HX84QxF8IJsY0A="  # Clean professional user profile icon

st.set_page_config(page_title="NBEEDU-Capsule", layout="centered")
st.title("🏦 NBEEDU-Capsule")
st.subheader("AI Learning Assistant for HR Employees")

# ---------------- ROLE + LEVEL BASED COURSES ----------------
ROLE_COURSES = {
    "Recruitment": {
        "Beginner": ["Basics of Talent Acquisition in Banking", "Job Description Writing & Interview Skills", "Sourcing Candidates Effectively", "Egyptian Labor Law for Hiring"],
        "Intermediate": ["Advanced Recruitment Strategies", "Employer Branding in Financial Sector", "Behavioral & Competency-Based Interviewing", "Diversity Hiring Best Practices"],
        "Advanced": ["Strategic Workforce Planning", "Talent Pipeline Development", "Executive Search in Banking", "AI in Recruitment (Ethical Use)"]
    },
    "Payroll": {
        "Beginner": ["Payroll Fundamentals in Egyptian Banks", "Salary Structure & Tax Basics", "Social Insurance & Labor Law Compliance", "Payroll Software Introduction"],
        "Intermediate": ["Advanced Payroll Processing", "Overtime, Bonuses & Deductions", "End-of-Service Calculations", "Payroll Audit Preparation"],
        "Advanced": ["International Payroll (Expat Staff)", "Payroll Analytics & Cost Optimization", "Compensation Strategy Alignment", "Automation & Payroll Systems Integration"]
    },
    "HR Operations": {
        "Beginner": ["HR Administration Basics", "Employee File Management", "Onboarding & Offboarding Processes", "HR Documentation Standards"],
        "Intermediate": ["HRIS Systems & Data Management", "Employee Life Cycle Management", "Visa & Work Permit Processing (Egypt)", "Policy Implementation"],
        "Advanced": ["HR Digital Transformation", "Process Optimization & Automation", "HR Metrics & Reporting", "Change Management in HR Ops"]
    },
    "Employee Relations": {
        "Beginner": ["Introduction to Employee Relations", "Grievance Handling Basics", "Workplace Communication", "Conflict Resolution 101"],
        "Intermediate": ["Disciplinary Procedures & Investigations", "Mediation Techniques", "Employee Engagement Strategies", "Labor Dispute Prevention"],
        "Advanced": ["Crisis Management in ER", "Union Relations (if applicable)", "Culture Building & Retention", "Legal Risk Mitigation"]
    },
    "Learning & Development": {
        "Beginner": [
            "Introduction to HR",
            "HR Fundamentals",
            "Introduction to L&D"
        ],
        "Intermediate": [
            "Learning Program Design",
            "E-Learning & LMS Basics",
            "Training Evaluation (Kirkpatrick Model)",
            "Soft Skills Training"
        ],
        "Advanced": [
            "Leadership Development Programs",
            "Succession Planning Integration",
            "Learning Culture Strategy",
            "ROI of Training Initiatives"
        ]
    }
}

GENERAL_COURSES = {
    "Beginner": ["Introduction to Bank HR Policies", "Egyptian Labor Law Basics", "Payroll Fundamentals in Banking", "Onboarding & Employee Documentation"],
    "Intermediate": ["Performance Management & KPI Setting", "Employee Relations & Conflict Resolution", "Compliance with CBE Guidelines", "HR Analytics Introduction"],
    "Advanced": ["Strategic HR Planning in Banking", "Talent Management & Succession Planning", "Leadership Development", "Advanced HR Compliance"]
}

HOURS_PER_COURSE = 4.0
DEFAULT_VIDEO = "https://www.youtube.com/results?search_query=HR+training"

LEARNING_STYLES = [
    "Short Video",
    "Interactive Text Lectures",
    "Mix of Videos + Text + Quizzes",
    "Step-by-Step Guided Reading + Chat Practice",
    "Audio Recordings / Podcast Style"
]

SUGGESTED_GOALS = [
    "Become a Senior HR Specialist", "Prepare for an HR Manager role", "Master Egyptian Labor Law and Compliance",
    "Specialize in Talent Acquisition & Recruitment", "Excel in Payroll and Benefits Management",
    "Lead Employee Engagement & Culture Initiatives", "Develop expertise in Performance Management",
    "Move into Learning & Development / Training", "Build HR Analytics skills",
    "Obtain an HR Certification (e.g., SHRM, CIPD)"
]

# ---------------- SESSION STATE ----------------
def init_state():
    defaults = {
        "messages": [], "hr_role": None, "years_experience": None, "level": None,
        "learning_goal": None, "learning_style": None, "daily_hours": None,
        "days_per_week": None, "estimated_weeks": None, "completion_date": None,
        "current_course_index": 0, "course_completed": [], "learning_started": False,
        "onboarding_step": "ask_role", "quiz_score": 0, "quizzes_completed": 0,
        "current_quiz": None, "roadmap_approved": False
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

init_state()

# ---------------- SIDEBAR ----------------
if st.session_state.hr_role:
    with st.sidebar:
        st.header("📊 Profile")
        st.write(f"**Role:** {st.session_state.hr_role}")
        st.write(f"**Level:** {st.session_state.level or '—'}")
        if st.session_state.learning_goal:
            st.write(f"**Goal:** {st.session_state.learning_goal}")
        if st.session_state.learning_style:
            st.write(f"**Style:** {st.session_state.learning_style}")
        if st.session_state.daily_hours:
            st.write(f"**Study:** {st.session_state.daily_hours:.2f} hrs/day × {st.session_state.days_per_week} days/week")
            if st.session_state.estimated_weeks:
                st.write(f"**Est. Finish:** ~{st.session_state.estimated_weeks} weeks")
        st.divider()
        st.header("📈 Progress")
        courses = ROLE_COURSES.get(st.session_state.hr_role, GENERAL_COURSES).get(st.session_state.level, [])
        completed = len(st.session_state.course_completed)
        total = len(courses)
        st.write(f"**Courses Done:** {completed}/{total}")
        st.progress(completed / total if total > 0 else 0)
        st.write(f"**Quiz Score:** {st.session_state.quiz_score} points")
        if st.button("🔄 Reset Progress"):
            for key in list(st.session_state.keys()):
                del st.session_state[key]
            init_state()
            st.rerun()

# ---------------- CHAT HISTORY WITH PROFESSIONAL AVATARS ----------------
for msg in st.session_state.messages:
    avatar = CHATBOT_AVATAR if msg["role"] == "assistant" else USER_AVATAR
    with st.chat_message(msg["role"], avatar=avatar):
        st.markdown(msg["content"], unsafe_allow_html=True)

# ---------------- WELCOME ----------------
if not st.session_state.messages:
    welcome = (
        "👋 **Welcome to NBEEDU-Capsule!**\n\n"
        "I'm your personal AI learning coach for HR at our bank.\n\n"
        "**What is your current HR role?**\n"
        "(e.g., Recruitment, Payroll, Learning & Development)"
    )
    st.session_state.messages.append({"role": "assistant", "content": welcome})
    st.session_state.onboarding_step = "waiting_role"
    st.rerun()

# ---------------- INPUT ----------------
user_input = st.chat_input("Type your message...")
if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user", avatar=USER_AVATAR):
        st.markdown(user_input)
    
    lower = user_input.lower().strip()
    response = "I'm here to help!"  # Default fallback

    # ==================== ONBOARDING & LEARNING FLOW ====================
    if st.session_state.onboarding_step == "waiting_role":
        st.session_state.hr_role = user_input.strip().title()
        st.session_state.onboarding_step = "ask_years"
        response = f"Great! You're in **{st.session_state.hr_role}** 👍\n\nHow many years of experience do you have?"

    elif st.session_state.onboarding_step == "ask_years":
        try:
            years = int(user_input.strip())
            st.session_state.years_experience = years
            st.session_state.level = "Beginner" if years <= 2 else "Intermediate" if years <= 7 else "Advanced"
            st.session_state.onboarding_step = "ask_goal"
            response = f"**{st.session_state.level}** level confirmed 🎯\n\nWhat is your main learning goal?\n"
            for g in SUGGESTED_GOALS:
                response += f"• {g}\n"
        except:
            response = "Please enter a number (e.g., 5)."

    elif st.session_state.onboarding_step == "ask_goal":
        goal = user_input.strip()
        if not goal:
            response = "Please share your goal!"
        else:
            st.session_state.learning_goal = goal
            courses = ROLE_COURSES.get(st.session_state.hr_role, GENERAL_COURSES).get(st.session_state.level, [])
            course_list = "\n".join([f"- {c}" for c in courses])
            st.session_state.onboarding_step = "ask_style"
            response = f"**Goal:** {goal} 🚀\n\n**Your courses:**\n{course_list}\n\nHow do you prefer to learn?\n"
            for s in LEARNING_STYLES:
                response += f"• {s}\n"

    elif st.session_state.onboarding_step == "ask_style":
        if user_input.strip() not in LEARNING_STYLES:
            response = "Please choose one of the styles listed above."
        else:
            st.session_state.learning_style = user_input.strip()
            st.session_state.onboarding_step = "ask_hours"
            response = (
                f"**Style:** {st.session_state.learning_style}\n\n"
                "How much time can you dedicate **per day**?\n\n"
                "You can answer in **hours** (e.g., 1, 2, 1.5) or **minutes** (e.g., 30, 45, 60)"
            )

    elif st.session_state.onboarding_step == "ask_hours":
        try:
            text = user_input.strip().lower()
            if "min" in text:
                mins = float(''.join(c for c in text if c.isdigit() or c == '.'))
                hours = mins / 60
            else:
                hours = float(text)
            if hours <= 0 or hours > 10:
                raise ValueError
            st.session_state.daily_hours = round(hours, 2)
            st.session_state.onboarding_step = "ask_days"
            response = f"**{st.session_state.daily_hours} hours/day** ({round(st.session_state.daily_hours * 60)} minutes) — perfect!\n\nHow many **days per week** can you study?"
        except:
            response = "Please enter a valid number (e.g., 1.5, 45 min)."

    elif st.session_state.onboarding_step == "ask_days":
        try:
            d = int(user_input.strip())
            if not 1 <= d <= 7:
                raise ValueError
            st.session_state.days_per_week = d
            weekly_hours = st.session_state.daily_hours * d
            courses = ROLE_COURSES.get(st.session_state.hr_role, GENERAL_COURSES).get(st.session_state.level, [])
            total_hours_needed = len(courses) * HOURS_PER_COURSE
            estimated_weeks = max(1, round(total_hours_needed / weekly_hours))
            completion_date = datetime.now() + timedelta(weeks=estimated_weeks)
            completion_str = completion_date.strftime("%B %d, %Y")
            st.session_state.estimated_weeks = estimated_weeks
            st.session_state.completion_date = completion_str
            pace = "relaxed" if weekly_hours < 5 else "steady" if weekly_hours < 10 else "intensive"
            roadmap = (
                f"**🗺️ Your Personalized Learning Roadmap**\n\n"
                f"**Goal:** {st.session_state.learning_goal}\n"
                f"**Style:** {st.session_state.learning_style}\n"
                f"**Daily Study:** {st.session_state.daily_hours} hrs/day × {d} days/week = **{weekly_hours:.1f} hrs/week** ({pace} pace)\n"
                f"**Total Courses:** {len(courses)}\n"
                f"**Estimated Duration:** ~{estimated_weeks} weeks\n"
                f"**Expected Completion:** Around **{completion_str}**\n\n"
                f"Ready to start? Type **yes**, **start**, or **let's go**!"
            )
            response = roadmap
            st.session_state.onboarding_step = "waiting_approval"
        except:
            response = "Please enter a number between 1 and 7."

    elif st.session_state.onboarding_step == "waiting_approval":
        if any(w in lower for w in ["yes", "start", "approve", "ok", "let's go"]):
            st.session_state.roadmap_approved = True
            st.session_state.learning_started = True
            st.session_state.onboarding_step = "done"
            courses = ROLE_COURSES.get(st.session_state.hr_role, GENERAL_COURSES).get(st.session_state.level, [])
            first = courses[0]
            response = (
                f"**Excellent! Your learning journey begins now.** 🌟\n\n"
                f"**Course 1: {first}**\n\n"
                f"📹 [Recommended Videos]({DEFAULT_VIDEO})\n\n"
                f"After studying, type **finished** or **done** to take the quiz!"
            )
        else:
            response = "No problem! What would you like to change?"

    elif st.session_state.onboarding_step == "done":
        courses = ROLE_COURSES.get(st.session_state.hr_role, GENERAL_COURSES).get(st.session_state.level, [])
        idx = st.session_state.current_course_index

        if any(w in lower for w in ["finished", "done", "complete", "quiz"]):
            if idx in st.session_state.course_completed:
                response = "You've already completed this course! Type **next** to continue."
            else:
                st.session_state.current_quiz = {
                    "question": f"What is one important concept from '{courses[idx]}'?",
                    "options": ["Compliance & Best Practices", "Speed Over Quality", "Ignore Regulations", "Personal Gain"],
                    "answer": 0
                }
                response = f"**Great job!** 🎉\n\nNow, a quick quiz on **{courses[idx]}**:"

        elif "next" in lower:
            if idx + 1 < len(courses):
                st.session_state.current_course_index += 1
                next_course = courses[st.session_state.current_course_index]
                response = (
                    f"**Next Course Unlocked!** ➡️\n\n"
                    f"**{next_course}**\n\n"
                    f"📹 [Watch Recommended Videos]({DEFAULT_VIDEO})\n\n"
                    f"Type **finished** when ready for the quiz!"
                )
            else:
                response = (
                    f"🎉 **Congratulations! You've completed your entire learning path!** 🎉\n\n"
                    f"**Goal Achieved:** {st.session_state.learning_goal}\n"
                    f"**Total Courses:** {len(courses)}\n"
                    f"**Final Score:** {st.session_state.quiz_score} points 🏆\n\n"
                    f"Well done today! You've made excellent progress in your professional development.\n\n"
                    f"Take a well-deserved break and feel proud of your dedication.\n"
                    f"You can always return to review courses or ask HR questions.\n\n"
                    f"Keep growing — you're a key part of our HR team! 🌟\n\n"
                    f"Thank you for your commitment."
                )
        else:
            response = "Keep up the great work! Type **finished** when done with the current course."

    # Append and display response
    st.session_state.messages.append({"role": "assistant", "content": response})
    with st.chat_message("assistant", avatar=CHATBOT_AVATAR):
        st.markdown(response, unsafe_allow_html=True)
    st.rerun()

# ---------------- QUIZ SECTION ----------------
if st.session_state.current_quiz:
    quiz = st.session_state.current_quiz
    course_name = ROLE_COURSES.get(st.session_state.hr_role, GENERAL_COURSES)\
        .get(st.session_state.level, [])[st.session_state.current_course_index]

    st.subheader(f"📝 Quiz: {course_name}")
    st.write(quiz["question"])
    selected = st.radio("Choose your answer:", quiz["options"], index=None, key=f"quiz_{st.session_state.current_course_index}")

    if st.button("Submit Quiz", type="primary"):
        if selected is None:
            st.warning("Please select an answer.")
            st.stop()

        correct_idx = quiz["answer"]
        if quiz["options"].index(selected) == correct_idx:
            st.session_state.quiz_score += 10
            feedback = "✅ **Correct! Excellent work.** +10 points"
            st.success(feedback)
        else:
            correct = quiz["options"][correct_idx]
            feedback = f"❌ **Incorrect.** The correct answer is: **{correct}**"
            st.error(feedback)

        idx = st.session_state.current_course_index
        if idx not in st.session_state.course_completed:
            st.session_state.course_completed.append(idx)

        st.session_state.current_quiz = None
        st.info(f"{feedback}\n\n**Type **next** to go to the next course!** ➡️")
        st.rerun()