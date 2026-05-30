from argparse import Namespace

from agentapi.cli import cmd_new


def test_new_project_main_uses_scaffolded_agent(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    args = Namespace(project_name="sample", provider="openai", interactive=False)

    assert cmd_new(args) == 0

    main_py = (tmp_path / "sample" / "main.py").read_text(encoding="utf-8")
    agents_py = (tmp_path / "sample" / "agents.py").read_text(encoding="utf-8")
    tools_py = (tmp_path / "sample" / "tools.py").read_text(encoding="utf-8")

    assert "from agents import assistant" in main_py
    assert "assistant.run(message)" in main_py
    assert "assistant.stream(message)" in main_py
    assert "tools=[get_weather]" in agents_py
    assert "def get_weather" in tools_py
