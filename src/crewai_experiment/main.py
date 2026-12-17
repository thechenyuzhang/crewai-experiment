"""Command entry points for the sequential research and reporting crew."""
import argparse
from datetime import datetime


def inputs():
    """Supply the variables referenced by the research task in every entry point."""
    return {"topic": "AI LLMs", "current_year": str(datetime.now().year)}


def make_crew():
    # Argument errors and --help should work even without the model stack.
    from crewai_experiment.crew import CrewaiExperiment

    return CrewaiExperiment().crew()


def iterations(value):
    count = int(value)
    if count < 1:
        raise argparse.ArgumentTypeError("iterations must be positive")
    return count


def run():
    make_crew().kickoff(inputs=inputs())


def train():
    parser = argparse.ArgumentParser(description="Train the research crew.")
    parser.add_argument("count", type=iterations)
    parser.add_argument("filename")
    args = parser.parse_args()
    make_crew().train(n_iterations=args.count, filename=args.filename, inputs=inputs())


def replay():
    parser = argparse.ArgumentParser(description="Resume from a saved task ID.")
    parser.add_argument("task_id")
    args = parser.parse_args()
    make_crew().replay(task_id=args.task_id)


def test():
    parser = argparse.ArgumentParser(description="Evaluate the research crew.")
    parser.add_argument("count", type=iterations)
    parser.add_argument("model")
    args = parser.parse_args()
    make_crew().test(n_iterations=args.count, openai_model_name=args.model, inputs=inputs())
