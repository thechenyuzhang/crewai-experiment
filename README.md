# CrewAI · What changed between the note and the report?

A researcher writes ten bullets. A reporting analyst expands each into a section. The risky part of that handoff is easy to miss once the prose reads smoothly.

## Audit a single sentence

Here is a fictional example for a manual review exercise.

| Draft stage | Text |
| --- | --- |
| Research note | “The team released a model in May.” |
| Report | “The team released a faster model in May.” |

The word **faster** creates a second claim. I would check the release date against the announcement, then look for a measurement with a named baseline, workload and hardware. Without that comparison I would remove the adjective.

The crew registers no search tool. Supplying the current year gives the researcher a time frame but leaves this evidence check to the reader. No generated report is included here.

## Read the pipeline

| Stage | Where to look | What to check |
| --- | --- | --- |
| Inputs | [main.py](src/crewai_experiment/main.py) | Run, training and evaluation use the same topic (`AI LLMs`) and current calendar year. |
| Roles | [agents.yaml](src/crewai_experiment/config/agents.yaml) | The researcher selects developments and the analyst expands them. |
| Prompts | [tasks.yaml](src/crewai_experiment/config/tasks.yaml) | The first task requests ten bullets. The second asks for Markdown sections. |
| Execution | [crew.py](src/crewai_experiment/crew.py) | CrewAI runs the tasks sequentially and writes `report.md`. |

## Check the command interface offline

```sh
PYTHONPATH=src python -m unittest discover -s tests -v
```

The tests replace the crew factory with a mock. They check template inputs, replay IDs, missing arguments and invalid iteration counts. The standard library is sufficient. These tests do not evaluate a generated report.

<details>
<summary>Install CrewAI and run a live workflow</summary>

The [package configuration](pyproject.toml) targets Python 3.10 through 3.12 and CrewAI 0.x. Install the project in an isolated environment using `python -m pip install -e .`, configure the provider credentials privately and run `run_crew` from the intended output directory. For the OpenAI configuration, keep `OPENAI_API_KEY` outside source control.

The installed commands `train COUNT FILENAME`, `replay TASK_ID` and `test COUNT MODEL` invoke CrewAI operations. The last command evaluates the crew with a model. All live operations can incur provider charges. Preserve any existing report before starting a new run.

For background, see the [CrewAI documentation](https://docs.crewai.com) and [upstream project](https://github.com/crewAIInc/crewAI).

</details>
