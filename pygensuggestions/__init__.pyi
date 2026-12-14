from collections.abc import Iterable, Sized
from typing import AnyStr, Final, Literal, overload

from ty_extensions import Intersection

from . import lib as lib

__all__ = ('suggest',)

@overload
def suggest(
    candidates: Intersection[Sized, Iterable[AnyStr]],
    item: AnyStr,
    /,
    *,
    skip_identical: bool = True,
    respect_bounds: Literal[False],
) -> AnyStr | None: ...
@overload
def suggest(
    candidates: list[AnyStr],
    item: AnyStr,
    /,
    *,
    skip_identical: bool = True,
    respect_bounds: Literal[True] = ...,
) -> AnyStr | None: ...

__version__: Final[str]
