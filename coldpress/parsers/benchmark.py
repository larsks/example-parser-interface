from typing import override

from .base import BaseParser
from .. import models


class BenchmarkParser(BaseParser):
    image_map: dict[str, str] = {
        "guidellm": "ghcr.io/vllm-project/guidellm:nightly",
    }

    @override
    def create_params(self, config: models.ParserConfig) -> models.RunParams:
        port = config.port
        target_nodeip = config.target_nodeip
        command_args = [
            "benchmark",
            "--target",
            f"http://{target_nodeip}:{port}",
            "--output-path",
            "/tmp/result/benchmarks.json",
            "--disable-progress",
        ]

        return models.RunParams(
            label="guidellm-benchmark",
            image=self.image_map["guidellm"],
            network_mode=models.NetworkMode.HOST,
            ephemeral_mounts=[
                models.EphemeralMountSpec(target="/tmp/result", size="100Mi")
            ],
            files_to_copy=["benchmarks.json"],
            log=config.log,
            env={"HOME": "/tmp"},
            command=["guidellm"],
            command_args=command_args,
        )
