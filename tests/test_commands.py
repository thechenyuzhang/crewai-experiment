"""Exercise argument handling without importing CrewAI or contacting providers."""
import io
import unittest
from contextlib import redirect_stderr
from datetime import datetime
from unittest.mock import patch

from crewai_experiment import main


class CommandTests(unittest.TestCase):
    def test_shared_template_values(self):
        with patch.object(main, "make_crew") as factory:
            crew = factory.return_value
            main.run()
            with patch("sys.argv", ["train", "2", "training.pkl"]):
                main.train()
            with patch("sys.argv", ["test", "3", "example-model"]):
                main.test()

            shared = {"topic": "AI LLMs", "current_year": str(datetime.now().year)}
            crew.kickoff.assert_called_once_with(inputs=shared)
            crew.train.assert_called_once_with(
                n_iterations=2, filename="training.pkl", inputs=shared
            )
            crew.test.assert_called_once_with(
                n_iterations=3, openai_model_name="example-model", inputs=shared
            )

    def test_task_id_passes_through(self):
        with patch.object(main, "make_crew") as factory:
            with patch("sys.argv", ["replay", "example-id"]):
                main.replay()
            factory.return_value.replay.assert_called_once_with(task_id="example-id")

    def test_bad_arguments_stop_before_starting_a_crew(self):
        for entry, argv in [
            (main.train, ["train", "0", "file"]),
            (main.train, ["train", "two", "file"]),
            (main.test, ["test", "-1", "model"]),
            (main.test, ["test", "2"]),
            (main.replay, ["replay"]),
        ]:
            with self.subTest(argv=argv), patch.object(main, "make_crew") as factory:
                with patch("sys.argv", argv), redirect_stderr(io.StringIO()):
                    with self.assertRaises(SystemExit) as exit_info:
                        entry()
                self.assertEqual(exit_info.exception.code, 2)
                factory.assert_not_called()
