# CrewAI experiment · From ten notes to a report

A researcher gets a topic and a year. A reporting analyst gets the researcher's notes and is asked to expand them into sections. This small CrewAI project makes that handoff easy to inspect. It also demonstrates a failure mode of two-stage writing. A polished paragraph can carry forward a mistake from a single bullet.

## Read the pipeline

| Stage | Where to look | What to check |
| --- | --- | --- |
| Inputs | [main.py](src/crewai_experiment/main.py) | Run, training and evaluation use the same topic (`AI LLMs`) and current calendar year. |
| Roles | [agents.yaml](src/crewai_experiment/config/agents.yaml) | The researcher selects developments and the analyst expands them. |
| Prompts | [tasks.yaml](src/crewai_experiment/config/tasks.yaml) | The first task requests ten bullets. The second asks for Markdown sections. |
| Execution | [crew.py](src/crewai_experiment/crew.py) | CrewAI runs the tasks sequentially and writes `report.md`. |

For a review exercise, take the third bullet and underline every claim in its corresponding report section that was absent from the bullet. Check those additions against primary sources. The crew config registers no search tool, and supplying a year cannot guarantee fresh information.

## Check the command interface offline

```sh
PYTHONPATH=src python -m unittest discover -s tests -v
```

The tests replace the crew factory with a mock. They check template inputs, replay IDs, missing arguments and invalid iteration counts. The standard library is sufficient. These tests do not evaluate a generated report.

## Live workflow

The [package configuration](pyproject.toml) targets Python 3.10 through 3.12 and CrewAI 0.x. Install the project in an isolated environment using `python -m pip install -e .`, configure the provider credentials privately and run `run_crew` from the intended output directory. For the OpenAI configuration, keep `OPENAI_API_KEY` outside source control.

The installed commands `train COUNT FILENAME`, `replay TASK_ID` and `test COUNT MODEL` invoke CrewAI operations. The last command evaluates the crew with a model. All live operations can incur provider charges. Preserve any existing report before starting a new run.

For background, see the [CrewAI documentation](https://docs.crewai.com) and [upstream project](https://github.com/crewAIInc/crewAI).
