from abc import ABC
from abc import abstractmethod

from .. import models


class BaseParser(ABC):
    config: models.ParserConfig

    @abstractmethod
    def create_params(self, config: models.ParserConfig) -> models.RunParams: ...
