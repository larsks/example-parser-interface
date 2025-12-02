from pydantic import BaseModel
from pydantic import ConfigDict

from pathlib import Path
from enum import StrEnum


class NetworkMode(StrEnum):
    HOST = "host"


class BlockingType(StrEnum):
    COMPLETION = "completion"


class StrictBase(BaseModel):
    model_config: ConfigDict = ConfigDict(extra="forbid")


class ParserConfig(StrictBase):
    port: int
    target_nodeip: str = "127.0.0.1"
    log: bool = True


class EphemeralMountSpec(StrictBase):
    target: str
    size: str


class MountType(StrEnum):
    BIND = "bind"


class SysMountSpec(StrictBase):
    target: str
    source: str
    type: MountType
    read_only: bool


class RunParams(StrictBase):
    label: str
    image: str
    command: list[str] = ["bash", "-c"]
    command_args: list[str] = []
    blocking: BlockingType = BlockingType.COMPLETION
    network_mode: NetworkMode | None = None
    ephemeral_mounts: list[EphemeralMountSpec] = []
    sys_mounts: list[SysMountSpec] = []
    files_to_copy: list[str | Path] = []
    folders_to_copy: list[str | Path] = []
    log: bool = True
    env: dict[str, str] = {}
