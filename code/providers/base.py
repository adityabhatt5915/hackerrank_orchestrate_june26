from abc import ABC
from abc import abstractmethod


class VisionProvider(ABC):

    @abstractmethod
    def analyze_claim_images(
        self,
        image_paths,
        claim_context
    ):
        pass