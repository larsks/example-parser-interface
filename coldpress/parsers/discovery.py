from typing import override

from .base import BaseParser
from .. import models


class DiscoveryParser(BaseParser):
    image_map: dict[str, str] = {
        "network": "quay.io/asanaullah/coldpress-network-discovery:latest",
    }

    @override
    def create_params(self, config: models.ParserConfig) -> models.RunParams:
        return models.RunParams(
            label="network-discovery",
            image=self.image_map["network"],
            network_mode=models.NetworkMode.HOST,
            ephemeral_mounts=[
                models.EphemeralMountSpec(target="/tmp/output", size="10Mi")
            ],
            sys_mounts=[
                models.SysMountSpec(
                    target="/sys",
                    source="/sys",
                    type=models.MountType.BIND,
                    read_only=True,
                ),
            ],
            files_to_copy=["network_discovery.yaml"],
            log=True,
        )
