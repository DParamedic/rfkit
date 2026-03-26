from typing import Any

from numpy.typing import NDArray

class Network:
    def __init__(self, freq: NDArray, s_params: NDArray):
        self.freq = freq
        self.s_params = s_params

    @classmethod
    def from_dict(cls, kwargs: dict[str, Any]):
        return cls(**kwargs)


