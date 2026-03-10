import streamlit as st
import json
import time

from llm_prompt import SYSTEM_PROMPT
from llm_client import get_llm_response
from command_validator import validate_command
from command_executor import execute_command
from machine_registry import load_machines

# ----------------------------
# Page Configuration
# ----------------------------
st.set_page_config(
    page_title="ShellBuddy",
    layout="centered"
)

st.title("🛠️ ShellBuddy")
st.caption("Safe, read-only Linux command assistant for local and SSH targets")

# ----------------------------
# Session State Initialization
# ----------------------------
if "command_outputs" not in st.session_state:
    st.session_state.command_outputs = None

if "commands_executed" not in st.session_state:
    st.session_state.commands_executed = False

# ----------------------------
# Execution Target
# ----------------------------
machines = load_machines()
machine_lookup = {machine["label"]: machine for machine in machines}
selected_label = st.selectbox("Choose machine", list(machine_lookup))
selected_machine = machine_lookup[selected_label]

if selected_machine["type"] == "ssh":
    st.caption(
        f"SSH target: {selected_machine.get('user') + '@' if selected_machine.get('user') else ''}"
        f"{selected_machine['host']}:{selected_machine.get('port', 22)}"
    )

# ----------------------------
# User Input
# ----------------------------
user_input = st.text_input(
    "Enter your request (e.g. Check disk usage, Count log lines)"
)

# ----------------------------
# Run Commands Button
# ----------------------------
if st.button("Run Commands"):
    if not user_input.strip():
        st.warning("Please enter a request.")
        st.stop()

    st.session_state.command_outputs = None
    st.session_state.commands_executed = False

    with st.spinner("Analyzing request..."):
        prompt = (
            f"{SYSTEM_PROMPT}\n\n"
            f"Execution target: {selected_machine['label']} ({selected_machine['type']})\n"
            f"User request: {user_input}"
        )
        llm_response = get_llm_response(prompt)

    # ----------------------------
    # Parse LLM JSON
    # ----------------------------
    try:
        parsed = json.loads(llm_response)
        commands = parsed.get("commands", [])
    except Exception:
        st.error("LLM returned invalid JSON.")
        st.code(llm_response)
        st.stop()

    if not commands:
        st.info("No safe commands could be generated for this request.")
        st.stop()

    # ----------------------------
    # Validate Commands
    # ----------------------------
    st.subheader("🔍 Validated Commands")
    valid_commands = []

    for command in commands:
        if validate_command(command):
            valid_commands.append(command)
            st.code(f"$ {command['cmd']} {' '.join(command.get('args', []))}")
        else:
            st.error(f"Blocked command: {command.get('cmd')}")
            st.stop()

    # ----------------------------
    # Execute Commands
    # ----------------------------
    st.subheader("📄 Command Output")
    outputs = []

    start_time = time.time()

    for command in valid_commands:
        stdout, stderr, returncode = execute_command(command, selected_machine)

        outputs.append({
            "machine": selected_machine["label"],
            "command": f"{command['cmd']} {' '.join(command.get('args', []))}",
            "stdout": stdout,
            "stderr": stderr,
            "returncode": returncode,
        })

        st.text(
            f"[{selected_machine['label']}] $ {command['cmd']} {' '.join(command.get('args', []))}"
        )
        st.code(stdout or "(no output)")
        if stderr:
            st.error(stderr)

    duration = round(time.time() - start_time, 2)
    st.caption(f"Executed {len(outputs)} command(s) in {duration}s")

    # Save outputs for summary generation
    st.session_state.command_outputs = outputs
    st.session_state.commands_executed = True

# ----------------------------
# Generate Summary Button (Optional)
# ----------------------------
if st.session_state.commands_executed and st.session_state.command_outputs:
    st.divider()

    if st.button("Generate Summary"):
        with st.spinner("Generating summary..."):
            summary_prompt = f"""
You are an SRE.

Summarize the following command outputs.
Rules:
- Be concise
- Do not assume missing data
- Mention warnings or anomalies only if present

{json.dumps(st.session_state.command_outputs)}
"""
            summary = get_llm_response(summary_prompt)

        st.subheader("🧠 Summary")
        st.write(summary)

# ----------------------------
# Clear Results Button
# ----------------------------
if st.session_state.commands_executed:
    if st.button("Clear Results"):
        st.session_state.command_outputs = None
        st.session_state.commands_executed = False
        st.rerun()
