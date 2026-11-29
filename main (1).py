"""
MindLab — The Science and Philosophy of the Human Mind
A beginner-friendly Streamlit application written in Python 3.

Run:
    python3 -m pip install streamlit
    python3 -m streamlit run main.py
"""

import random
import time
import streamlit as st

st.set_page_config(
    page_title="MindLab | Explore the Human Mind",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ----------------------------- Styling ---------------------------------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@500;600;700&display=swap');
    html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
    .stApp { background: #10141d; color: #eee9df; }
    [data-testid="stSidebar"] { background: #171d29; border-right: 1px solid #30394a; }
    h1, h2, h3 { font-family: 'Playfair Display', serif !important; color: #f1e8d7 !important; }
    p, li, label { color: #d4d5d8; }
    .hero {
        padding: 2.2rem 2.4rem; border: 1px solid #3b4658; border-radius: 22px;
        background: linear-gradient(125deg, #202b3d 0%, #18202d 60%, #292337 100%);
        margin-bottom: 1.4rem;
    }
    .eyebrow { color: #c9b68c; letter-spacing: .18em; font-size: .72rem; font-weight: 700; }
    .hero h1 { font-size: 3.2rem; margin: .25rem 0 .2rem 0; }
    .hero p { color: #c6cbd3; font-size: 1.04rem; max-width: 760px; }
    .panel {
        background: #1a2230; border: 1px solid #344052; border-radius: 16px;
        padding: 1.15rem 1.25rem; margin: .35rem 0 .9rem 0;
    }
    .tag { color: #d4c39e; font-size: .75rem; letter-spacing: .1em; text-transform: uppercase; }
    .muted { color: #aeb6c3; font-size: .9rem; }
    div.stButton > button {
        border-radius: 10px; border: 1px solid #8c7b5d; background: #c5b18a;
        color: #171b22; font-weight: 700; min-height: 2.6rem;
    }
    div.stButton > button:hover { background: #dfcda8; color: #11151d; border-color: #dfcda8; }
    [data-testid="stMetric"] {
        background: #1a2230; border: 1px solid #344052; padding: 14px; border-radius: 14px;
    }
    [data-testid="stProgressBar"] > div > div { background: #c5b18a; }
    .quote { border-left: 3px solid #c5b18a; padding: .3rem 0 .3rem 1rem; color: #e5dccb; font-family: 'Playfair Display', serif; font-size: 1.15rem; }
    a { color: #d8c49a !important; }
    </style>
    """,
    unsafe_allow_html=True,
)

# ----------------------------- Session state ---------------------------------
defaults = {
    "completed_lessons": [],
    "completed_experiments": [],
    "saved_questions": [],
    "memory_sequence": [],
    "memory_started": False,
    "memory_show": False,
    "attention_answered": False,
    "attention_score": None,
    "reflection": "",
}
for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# ----------------------------- Content ----------------------------------------
LESSONS = {
    "Neurons: the building blocks": {
        "area": "Neuroscience",
        "time": "5 min",
        "intro": "Your nervous system is made of specialised cells called neurons. They receive, process and transmit information.",
        "sections": [
            ("How neurons communicate", "Neurons communicate at contact points called synapses. Electrical signals travel along a neuron; chemical messengers called neurotransmitters can carry signals across many synapses."),
            ("Networks, not single cells", "A thought or memory is not stored in one tiny 'thought cell'. Mental abilities depend on activity across networks of connected neurons, together with the body's ongoing interaction with the environment."),
            ("Why this matters", "Studying neurons helps scientists investigate perception, movement, learning and memory. But explaining the activity of neurons is not automatically the same as explaining subjective experience."),
        ],
        "question": "What might a network explain that one neuron cannot?",
    },
    "Memory: reconstructing the past": {
        "area": "Cognitive Science",
        "time": "6 min",
        "intro": "Memory is not a perfect recording. Remembering involves encoding, storing and retrieving information, and each stage can be influenced by attention and context.",
        "sections": [
            ("Encoding", "Encoding is the process of transforming information into a form that can be retained. Meaningful connections and attention can make information easier to remember."),
            ("Retrieval", "Retrieval brings stored information back into awareness. Cues and context can help, but remembering is also reconstructive: details can be incomplete or influenced by later information."),
            ("A useful distinction", "Working memory keeps a limited amount of information available for immediate use. Long-term memory supports information retained over longer periods."),
        ],
        "question": "Why might two people remember the same event differently?",
    },
    "Perception: the brain's interpretation": {
        "area": "Cognitive Science",
        "time": "6 min",
        "intro": "Perception is not simply a camera-like copy of the outside world. The brain combines sensory information with context, expectations and prior learning.",
        "sections": [
            ("Sensation and perception", "Sensation concerns detecting signals such as light or sound. Perception involves organising and interpreting those signals."),
            ("Context changes meaning", "The same image, sound or sentence can be interpreted differently depending on what surrounds it. This is one reason visual illusions are scientifically useful."),
            ("A careful conclusion", "Illusions show that perception can be influenced by context. They do not mean that reality is imaginary or that the brain can freely invent anything."),
        ],
        "question": "When could expectations help perception, and when could they mislead it?",
    },
    "Consciousness: the difficult question": {
        "area": "Philosophy of Mind",
        "time": "7 min",
        "intro": "Consciousness is often used to refer to subjective experience: what it is like to see a colour, hear music or feel curious.",
        "sections": [
            ("The explanatory challenge", "Neuroscience can study brain activity associated with awareness, attention and report. Philosophers also ask why and how physical processes are accompanied by subjective experience."),
            ("Different questions", "The question 'Which brain processes support awareness?' is not identical to 'Why is there something it feels like to be aware?' Keeping these questions separate makes discussions clearer."),
            ("A live debate", "There is no universally accepted solution to the philosophical problem of consciousness. Different theories explain different aspects of the evidence and face different challenges."),
        ],
        "question": "What evidence would help distinguish a theory of consciousness from a competing theory?",
    },
    "Attention: selecting information": {
        "area": "Cognitive Science",
        "time": "5 min",
        "intro": "The world contains more information than we can process in detail at once. Attention helps prioritise some information over other information.",
        "sections": [
            ("Selective attention", "Attention can prioritise a voice in a noisy room, a moving object or a task you are trying to complete."),
            ("Limits and switching", "Switching between demanding tasks has costs. What feels like doing two things at once can involve rapidly shifting attention."),
            ("Practical implication", "Reducing unnecessary interruptions can make it easier to stay with a complex task. Breaks also matter for sustainable learning."),
        ],
        "question": "What kinds of tasks deserve your undivided attention?",
    },
}

QUESTIONS = [
    {
        "q": "If a person's memories changed substantially, would they still be the same person?",
        "area": "Personal identity",
        "prompts": ["What makes someone the same person over time?", "Are memories necessary, or merely important?", "Could a person change while remaining themselves?"],
    },
    {
        "q": "Can a machine understand something, or can it only process symbols?",
        "area": "Artificial intelligence",
        "prompts": ["How would you define understanding?", "What evidence could demonstrate it?", "Does behaviour alone settle the question?"],
    },
    {
        "q": "If perception is influenced by the brain, how can we learn about the world beyond our perceptions?",
        "area": "Reality and perception",
        "prompts": ["How do measurement and repeatability help?", "Can other observers check a claim?", "What is the difference between a useful model and reality itself?"],
    },
    {
        "q": "Could a collection of simple parts produce something with genuinely new properties?",
        "area": "Emergence",
        "prompts": ["What does the whole do that the parts do not do alone?", "Can the new property be predicted from the parts?", "How might this apply to brains or ecosystems?"],
    },
    {
        "q": "Does having more choices always make someone freer?",
        "area": "Free will",
        "prompts": ["What does freedom mean in this question?", "Can constraints sometimes help decision-making?", "How would you investigate the claim?"],
    },
]

# ----------------------------- Sidebar ----------------------------------------
with st.sidebar:
    st.markdown("## 🧠 MindLab")
    st.caption("THE SCIENCE & PHILOSOPHY OF THE MIND")
    page = st.radio(
        "NAVIGATION",
        ["Home", "Learn", "Experiment", "Explore", "Apply", "My Notebook", "About"],
        label_visibility="collapsed",
    )
    st.divider()
    done_count = len(st.session_state.completed_lessons)
    exp_count = len(st.session_state.completed_experiments)
    st.metric("Learning progress", f"{done_count} lessons")
    st.progress(min(done_count / max(len(LESSONS), 1), 1.0))
    st.caption(f"{exp_count} experiments completed")
    st.caption("A personal learning project — not a diagnostic tool.")

# ----------------------------- Home ------------------------------------------
if page == "Home":
    st.markdown(
        """
        <div class="hero">
          <div class="eyebrow">A FIELD GUIDE TO THE HUMAN MIND</div>
          <h1>MindLab.</h1>
          <p>Explore the science of how we think, perceive, remember and experience the world —
          then question what it all means.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.subheader("Start with a question")
    st.markdown('<div class="quote">How do billions of individual neurons give rise to one unified experience?</div>', unsafe_allow_html=True)
    st.write("")
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown('<div class="panel"><div class="tag">01 · Learn</div><h3>Build foundations</h3><p class="muted">Short introductions to neuroscience, cognition and philosophy of mind.</p></div>', unsafe_allow_html=True)
        if st.button("Explore lessons", key="home_learn", use_container_width=True):
            st.session_state["nav_jump"] = "Learn"
            st.rerun()
    with c2:
        st.markdown('<div class="panel"><div class="tag">02 · Experiment</div><h3>Try it yourself</h3><p class="muted">Small activities about memory, attention and perception.</p></div>', unsafe_allow_html=True)
        if st.button("Try an experiment", key="home_exp", use_container_width=True):
            st.session_state["nav_jump"] = "Experiment"
            st.rerun()
    with c3:
        st.markdown('<div class="panel"><div class="tag">03 · Explore</div><h3>Think deeply</h3><p class="muted">Open-ended questions with prompts for building an argument.</p></div>', unsafe_allow_html=True)
        if st.button("Explore questions", key="home_explore", use_container_width=True):
            st.session_state["nav_jump"] = "Explore"
            st.rerun()
    st.subheader("A few starting points")
    a, b = st.columns(2)
    with a:
        st.info("**Neuroscience** — How do neurons communicate, and how do networks process information?")
        st.info("**Cognitive science** — How do attention, memory and language shape thinking?")
    with b:
        st.info("**Philosophy of mind** — What is consciousness, and what counts as an explanation?")
        st.info("**Complex systems** — How can large-scale patterns emerge from many interacting parts?")
    if "nav_jump" in st.session_state:
        target = st.session_state.pop("nav_jump")
        st.caption(f"Choose **{target}** from the navigation on the left to continue.")

# ----------------------------- Learn ------------------------------------------
elif page == "Learn":
    st.title("The Learning Library")
    st.write("Short, introductory lessons. Each lesson is a starting point, not a substitute for a textbook or research paper.")
    areas = ["All", "Neuroscience", "Cognitive Science", "Philosophy of Mind"]
    chosen_area = st.selectbox("Filter by subject", areas)
    available = [(name, item) for name, item in LESSONS.items() if chosen_area == "All" or item["area"] == chosen_area]
    for name, item in available:
        with st.expander(f"{name}  ·  {item['area']}  ·  {item['time']}"):
            st.write(item["intro"])
            for heading, paragraph in item["sections"]:
                st.markdown(f"**{heading}**")
                st.write(paragraph)
            st.markdown(f"**Think about it:** {item['question']}")
            if name not in st.session_state.completed_lessons:
                if st.button("Mark lesson complete", key=f"lesson_{name}"):
                    st.session_state.completed_lessons.append(name)
                    st.success("Lesson added to your progress.")
                    st.rerun()
            else:
                st.success("Completed")

# ----------------------------- Experiment -------------------------------------
elif page == "Experiment":
    st.title("The Experiment Room")
    st.write("Try these simple demonstrations. They are educational activities, not clinical or validated psychological tests.")
    tab1, tab2, tab3 = st.tabs(["Memory", "Attention", "Perception"])

    with tab1:
        st.subheader("A short memory challenge")
        st.write("You will see a list of words. Study them briefly, then try to recall as many as you can.")
        if st.button("Generate a new word list", key="new_memory"):
            words = ["RIVER", "LANTERN", "ORCHARD", "PENCIL", "CLOUD", "MARBLE", "GARDEN", "CLOCK"]
            random.shuffle(words)
            st.session_state.memory_sequence = words[:7]
            st.session_state.memory_started = True
            st.session_state.memory_show = True
        if st.session_state.memory_show and st.session_state.memory_sequence:
            st.info("Study these words. When you're ready, hide them and enter what you remember.")
            st.markdown("### " + " · ".join(st.session_state.memory_sequence))
            if st.button("Hide words", key="hide_words"):
                st.session_state.memory_show = False
                st.rerun()
        if st.session_state.memory_started and not st.session_state.memory_show:
            recalled = st.text_input("Enter the words you remember, separated by commas", key="recall_input")
            if st.button("Check my recall", key="check_recall"):
                answers = {x.strip().upper() for x in recalled.split(",") if x.strip()}
                correct = answers.intersection(set(st.session_state.memory_sequence))
                st.metric("Words recalled", f"{len(correct)} / {len(st.session_state.memory_sequence)}")
                st.write("You recalled:", ", ".join(sorted(correct)) if correct else "No matching words this round.")
                st.caption("This is a casual demonstration. Results can vary with attention, distractions and practice.")
                if "Memory challenge" not in st.session_state.completed_experiments:
                    st.session_state.completed_experiments.append("Memory challenge")

    with tab2:
        st.subheader("Selective attention: the colour-word effect")
        st.write("Name the **ink colour**, not the word itself. The mismatch can make the task feel harder.")
        options = [
            ("BLUE", "red"), ("GREEN", "blue"), ("RED", "green"),
            ("YELLOW", "purple"), ("PURPLE", "orange"), ("ORANGE", "yellow")
        ]
        if "attention_trial" not in st.session_state:
            st.session_state.attention_trial = random.choice(options)
        word, ink = st.session_state.attention_trial
        st.markdown(
            f'<div style="font-size:3rem;font-weight:800;text-align:center;padding:1rem;color:{ink};">{word}</div>',
            unsafe_allow_html=True,
        )
        choice = st.radio("What colour is the ink?", ["red", "blue", "green", "purple", "orange", "yellow"], horizontal=True)
        if st.button("Submit colour", key="attention_submit"):
            st.session_state.attention_answered = True
            st.session_state.attention_score = choice == ink
        if st.session_state.attention_answered:
            if st.session_state.attention_score:
                st.success("Correct — you identified the ink colour.")
            else:
                st.warning(f"The ink colour was {ink}.")
            if st.button("Try another", key="attention_again"):
                st.session_state.attention_trial = random.choice(options)
                st.session_state.attention_answered = False
                st.rerun()
            if "Colour-word task" not in st.session_state.completed_experiments:
                st.session_state.completed_experiments.append("Colour-word task")
        st.caption("The classic Stroop task is more carefully standardised; this is a simplified demonstration.")

    with tab3:
        st.subheader("Perception is interpretation")
        st.write("Look at the two statements below. The wording and context can change what you notice.")
        st.markdown('<div class="panel"><h3>THE OBJECTIVE VIEW</h3><p class="muted">A cup is on a table. The room is quiet. A window is open.</p></div>', unsafe_allow_html=True)
        st.markdown('<div class="panel"><h3>THE EXPECTANT VIEW</h3><p class="muted">You are waiting for someone. A cup is on a table. The room is quiet. A window is open.</p></div>', unsafe_allow_html=True)
        st.write("The physical details are the same, but your goal may change which detail feels important.")
        reflection = st.text_area("What did you notice first, and why?", key="perception_reflection")
        if st.button("Save reflection", key="save_perception"):
            st.session_state.reflection = reflection
            if "Perception reflection" not in st.session_state.completed_experiments:
                st.session_state.completed_experiments.append("Perception reflection")
            st.success("Reflection saved in this session's notebook.")

# ----------------------------- Explore ----------------------------------------
elif page == "Explore":
    st.title("The Question Observatory")
    st.write("Big questions rarely have quick answers. Use these prompts to develop a position, consider objections and identify what evidence might matter.")
    for i, item in enumerate(QUESTIONS):
        with st.expander(f"{item['area']}  ·  {item['q']}"):
            st.markdown("**Prompts to investigate**")
            for prompt in item["prompts"]:
                st.write(f"• {prompt}")
            response = st.text_area("Your initial thoughts", key=f"thought_{i}", height=120)
            if st.button("Save question to notebook", key=f"save_q_{i}"):
                entry = {"question": item["q"], "area": item["area"], "response": response}
                st.session_state.saved_questions = [
                    x for x in st.session_state.saved_questions if x["question"] != item["q"]
                ]
                st.session_state.saved_questions.append(entry)
                st.success("Saved to My Notebook.")

    st.subheader("Build a stronger argument")
    st.markdown(
        """
        1. **Define** the key terms in the question.
        2. **State** your position in one clear sentence.
        3. **Give reasons** and identify the evidence behind them.
        4. **Consider an objection** that a thoughtful person might raise.
        5. **Revise** your position if the objection exposes a weakness.
        """
    )

# ----------------------------- Apply ------------------------------------------
elif page == "Apply":
    st.title("Cognitive Science in Everyday Life")
    st.write("Use ideas from the field to ask better questions about ordinary experiences.")
    topics = {
        "Studying and learning": [
            ("Active recall", "Try retrieving information from memory before looking at your notes. Then check and correct your understanding."),
            ("Spacing", "Revisit material across multiple sessions rather than relying on one long review session."),
            ("Interleaving", "Once you understand the basics, mix related problem types so you practise choosing an appropriate approach."),
        ],
        "Music and emotion": [
            ("Prediction", "Music often creates expectations through rhythm, repetition and changes in harmony. A surprising change can feel especially noticeable."),
            ("Memory", "A song can become associated with a place, person or period of life. Hearing it later may bring related memories to mind."),
            ("Individual differences", "People can respond differently to the same music. Context, culture, familiarity and personal associations all matter."),
        ],
        "Technology and attention": [
            ("Notifications", "An interruption can pull attention away from a task, and returning to the original task may take effort."),
            ("Interface design", "Clear labels, predictable navigation and readable layouts reduce the amount of effort needed to use a tool."),
            ("Ethical design", "A useful product should respect users' time, privacy and ability to make informed choices."),
        ],
    }
    selected = st.selectbox("Choose an area", list(topics.keys()))
    for heading, body in topics[selected]:
        st.markdown(f"### {heading}")
        st.write(body)
    st.divider()
    st.subheader("A small design challenge")
    problem = st.text_area("Describe a small problem you have noticed in everyday life.")
    idea = st.text_area("How could a cognitive-science idea help address it?")
    if st.button("Save design idea"):
        if problem.strip() or idea.strip():
            st.session_state.saved_questions.append({
                "question": "Everyday design idea",
                "area": selected,
                "response": f"Problem: {problem}\n\nIdea: {idea}",
            })
            st.success("Added to My Notebook for this session.")
        else:
            st.warning("Write at least a short problem or idea first.")

# ----------------------------- Notebook ---------------------------------------
elif page == "My Notebook":
    st.title("My Notebook")
    st.write("Your notes and progress are stored in the current app session. They are not saved to a permanent account or database.")
    st.subheader("Progress")
    m1, m2 = st.columns(2)
    m1.metric("Lessons completed", len(st.session_state.completed_lessons))
    m2.metric("Activities tried", len(st.session_state.completed_experiments))
    if st.session_state.completed_lessons:
        st.markdown("**Completed lessons**")
        for item in st.session_state.completed_lessons:
            st.write(f"✓ {item}")
    if st.session_state.completed_experiments:
        st.markdown("**Experiments**")
        for item in st.session_state.completed_experiments:
            st.write(f"✓ {item}")
    if st.session_state.reflection:
        st.subheader("Perception reflection")
        st.write(st.session_state.reflection)
    st.subheader("Saved questions and ideas")
    if st.session_state.saved_questions:
        for item in st.session_state.saved_questions:
            with st.expander(f"{item['area']} · {item['question']}"):
                st.write(item["response"] or "No written response yet.")
    else:
        st.caption("No saved notes yet. Visit Explore or Apply to add something.")
    st.info("Note: refreshing or restarting the app may clear this session's notes. A future version can add persistent storage and user-controlled export.")

# ----------------------------- About ------------------------------------------
elif page == "About":
    st.title("About MindLab")
    st.markdown(
        """
        MindLab is an educational prototype for exploring the human mind through
        neuroscience, cognitive science and philosophy.

        **What this app is**
        - A learning and reflection tool.
        - A collection of simple educational demonstrations.
        - A starting point for asking researchable questions.

        **What this app is not**
        - It is not a medical, mental-health or diagnostic tool.
        - Its activities are not validated psychological assessments.
        - Its simplified explanations do not represent scientific consensus on every open question.

        **A note on scientific thinking**

        MindLab aims to distinguish established findings, active scientific research and philosophical speculation.
        When developing this project further, add references from textbooks, review papers and reputable research institutions.
        """
    )
    st.subheader("Suggested places to begin researching")
    st.markdown(
        """
        - [The BrainFacts resource library](https://www.brainfacts.org/) — introductory neuroscience.
        - [The Society for Neuroscience](https://www.sfn.org/) — neuroscience research and education.
        - [Stanford Encyclopedia of Philosophy](https://plato.stanford.edu/) — in-depth philosophy entries.
        - [OpenStax Psychology](https://openstax.org/details/books/psychology-2e) — accessible psychology textbook.
        """
    )
    st.caption("MindLab prototype · Built with Python 3 and Streamlit")
