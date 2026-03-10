# shellbuddy

shellbuddy is a lightweight Streamlit app that lets you ask for system checks in plain English and have an LLM turn those requests into validated shell commands.

It is built for safe, read-only inspection workflows. You can run commands on the local machine or select a remote machine from a dropdown and execute the same checks over SSH.

Current capabilities:
- natural-language to shell command generation
- command allowlist validation
- local command execution
- SSH-based remote execution
- optional LLM summary of command output

## Tech Stack

- Python
- Streamlit
- Google Gemini API
- python-dotenv
- subprocess
- SSH

## Project Structure

- `app.py` - Streamlit UI and request flow
- `llm_client.py` - Gemini client setup and response handling
- `llm_prompt.py` - system prompt for command generation
- `command_validator.py` - allowlist-based command validation
- `command_executor.py` - local and SSH command execution
- `machine_registry.py` - machine loader for the UI dropdown
- `machines.json` - configured local and remote machines
- `safe_commands.py` - allowed command definitions

## Prerequisites

- Python 3.9+
- A Google API key for Gemini
- SSH access set up if you want to run commands on remote machines

## Setup

1. Clone the repository.
2. Create and activate a virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_google_api_key
```

## Configure Machines

Edit `machines.json` to define available SSH targets for the dropdown.

Example:

```json
[
  {
    "id": "app1",
    "label": "app1",
    "type": "ssh",
    "host": "172.16.61.133",
    "user": "centos",
    "port": 22
  }
]
```

Notes:
- `Local machine` is always available in the UI.
- Remote execution works best with SSH key-based authentication.
- If a machine requires an interactive password prompt, the SSH command will fail instead of prompting inside the app.

## Run The Project

Start the Streamlit app:

```bash
streamlit run app.py
```

Then:
1. Open the app in your browser.
2. Choose a machine from the dropdown.
3. Enter a request like `check disk usage` or `show top memory usage`.
4. Review the validated commands.
5. See the command output.
6. Optionally generate a summary.

## Example Requests

- `check disk usage`
- `show current memory status`
- `list mounted filesystems`
- `show last 50 lines from a log file`
- `check open listening ports`

## Safety Model

shellbuddy is designed around a simple safety model:
- the LLM only generates JSON command definitions
- commands are checked against an allowlist before execution
- the app is intended for read-only system inspection
- remote access is routed through explicit SSH machine selection

This is still a lightweight project, so validation should be treated as a guardrail, not as a complete security boundary.

## Future Improvements

- stronger command and argument validation
- better SSH connection diagnostics
- password-based SSH support with secure handling
- richer machine management UI
- command history and saved prompts

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.
