import pytest

from gradual_todo_app.cli import main


class TestCliMain:
    def test_main_prints_to_stdout(
        self,
        capsys: pytest.CaptureFixture[str],
    ) -> None:
        main()

        assert capsys.readouterr().out == "Hello From Gradual Typing!\n"
