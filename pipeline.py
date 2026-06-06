"""Starter pipeline scaffold for Melanoma portfolio work.

This module is intentionally lightweight and production-minded:
- typed configuration
- logging
- explicit dataset path checks
- clear extension points for full thesis implementation
"""

from __future__ import annotations

import logging
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class ProjectConfig:
    dataset_path: str | None = None
    random_state: int = 42


class ProjectPipeline:
    def __init__(self, config: ProjectConfig | None = None) -> None:
        self.config = config or ProjectConfig()
        self.logger = self._build_logger()

    @staticmethod
    def _build_logger() -> logging.Logger:
        logger = logging.getLogger("oncology-ai-melanoma-vit")
        if not logger.handlers:
            handler = logging.StreamHandler()
            handler.setFormatter(logging.Formatter("[%(levelname)s] %(message)s"))
            logger.addHandler(handler)
        logger.setLevel(logging.INFO)
        logger.propagate = False
        return logger

    def validate_dataset(self) -> None:
        if self.config.dataset_path is None:
            self.logger.info("No dataset path provided yet. Add a local dataset path to start experiments.")
            return
        data_path = Path(self.config.dataset_path)
        if not data_path.exists():
            raise FileNotFoundError(f"Dataset path not found: {data_path}")
        self.logger.info("Dataset path validated: %s", data_path)

    def run(self) -> None:
        self.logger.info("Starting project scaffold for Melanoma")
        self.validate_dataset()
        self.logger.info("Scaffold ready. Implement domain-specific preprocessing, model training, and evaluation next.")


def main() -> None:
    pipeline = ProjectPipeline()
    pipeline.run()


if __name__ == "__main__":
    main()
