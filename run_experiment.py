# Watermark: Living_Sin (intricos777-dot) + AI agents (Hermes, Lia, opencode) - collaborative work
"""Run clean plastics experiment."""
from pathlib import Path
import tomllib
from core.engine import EngineConfig
from core.variables import ExperimentDesign, Variable
from core.experiments import run_experiment
from domains.materials import simulate


def load_config(path: str):
    data = tomllib.loads(Path(path).read_text())
    variables = [Variable(**v) for v in data["variable"]]
    design = ExperimentDesign(variables=variables, method=data["experiment"]["method"], trials=data["experiment"]["trials"])
    config = EngineConfig(steps=data["experiment"]["steps"])
    return design, config


def main():
    design, config = load_config("configs/materials.toml")
    df = run_experiment(simulate, design, config, name="clean_plastics")
    print(df[[c for c in df.columns if c not in {"trial_id","seed"}]].describe())


if __name__ == "__main__":
    main()
