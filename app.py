import streamlit as st
from explainability.discovery import discover_projects
from explainability.runners import run_python_script
from explainability.explanations import EXPLANATIONS

# --------------------------------------------------
# Setup
# --------------------------------------------------
st.set_page_config(
    page_title="🧠 Explainable Algorithm Hub",
    layout="wide"
)

st.title("🧠 Explainable Algorithm Hub")

st.markdown("""
Browse **existing code by domain**, run it, and inspect its behavior.
""")

# --------------------------------------------------
# Discover projects
# --------------------------------------------------
projects = discover_projects()

if not projects:
    st.warning("No Python scripts found.")
    st.stop()

# --------------------------------------------------
# Domain selection
# --------------------------------------------------
domain = st.selectbox(
    "Select domain",
    sorted(projects.keys())
)

scripts = projects[domain]

# --------------------------------------------------
# Script selection
# --------------------------------------------------
script = st.selectbox(
    "Select script",
    scripts,
    format_func=lambda p: p.name
)

script_key = f"{domain}/{script.name}"
meta = EXPLANATIONS.get(script_key, {})

# --------------------------------------------------
# Explanation
# --------------------------------------------------
with st.expander("📘 Explanation", expanded=True):
    st.markdown(f"### {meta.get('title', script.name)}")
    st.markdown(meta.get("description", "No explanation available."))
    if "concepts" in meta:
        st.markdown("**Concepts:**")
        for c in meta["concepts"]:
            st.markdown(f"- {c}")

# --------------------------------------------------
# Run
# --------------------------------------------------
if st.button("▶ Run Script"):
    with st.spinner("Executing script..."):
        result = run_python_script(script)

    st.subheader("📤 Output")
    st.code(result["stdout"] or "No output")

    if result["stderr"]:
        st.subheader("⚠ Errors")
        st.code(result["stderr"])

    if result["returncode"] == 0:
        st.success("Execution completed")
    else:
        st.error("Execution failed")