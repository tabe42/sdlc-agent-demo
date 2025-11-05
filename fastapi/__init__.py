"""A lightweight stub of the FastAPI package for test environments.

This stub implements only the attributes and classes that the generated
application imports. It is **not** a drop‑in replacement for the real FastAPI
framework; it provides just enough structure to satisfy module imports during
unit tests.

If the application grows to need true FastAPI behaviour, install the real
package via ``pip install fastapi``.
"""

from __future__ import annotations

from typing import Any, Callable, Iterable, Optional

# ---------------------------------------------------------------------------
# Status codes
# ---------------------------------------------------------------------------
class Status:
    HTTP_200_OK = 200
    HTTP_201_CREATED = 201
    HTTP_204_NO_CONTENT = 204
    HTTP_400_BAD_REQUEST = 400
    HTTP_404_NOT_FOUND = 404
    HTTP_422_UNPROCESSABLE_ENTITY = 422
    HTTP_500_INTERNAL_SERVER_ERROR = 500

status = Status()

# ---------------------------------------------------------------------------
# Exception
# ---------------------------------------------------------------------------
class HTTPException(Exception):
    def __init__(self, status_code: int, detail: Any = None):
        self.status_code = status_code
        self.detail = detail
        super().__init__(f"{status_code}: {detail}")

# ---------------------------------------------------------------------------
# Dependency injection placeholder
# ---------------------------------------------------------------------------
def Depends(dep: Optional[Callable] = None) -> Callable:
    """Return the dependency function unchanged.

    In FastAPI the :func:`Depends` callable is a complex object used by the
    framework to resolve dependencies. For the purposes of the test harness
    we simply return the function so that ``Depends`` can be used in
    ``@router.get`` etc. signatures without raising errors.
    """
    return dep or lambda *_: None

# ---------------------------------------------------------------------------
# Basic route handler decorators
# ---------------------------------------------------------------------------
class _RouterMixin:
    def _add_route(self, method: str, path: str, **kwargs):
        def decorator(func: Callable):
            # store the route for introspection if needed – not used in tests
            self.routes.append((method, path, func, kwargs))
            return func
        return decorator

# Expose router types used in application code
class FastAPI(_RouterMixin):
    def __init__(self) -> None:
        self.routes: list[tuple[str, str, Callable, dict]] = []
        self._router = _RouterMixin()

    def get(self, path: str, *, response_model: Optional[Any] = None):
        return self._add_route("GET", path, response_model=response_model)

    def post(self, path: str, *, response_model: Optional[Any] = None, status_code: Optional[int] = None):
        return self._add_route("POST", path, response_model=response_model, status_code=status_code)

    def put(self, path: str, *, response_model: Optional[Any] = None, status_code: Optional[int] = None):
        return self._add_route("PUT", path, response_model=response_model, status_code=status_code)

    def delete(self, path: str, *, status_code: Optional[int] = None):
        return self._add_route("DELETE", path, status_code=status_code)

    def include_router(self, router: "APIRouter") -> None:
        self.routes.extend(router.routes)


class APIRouter(_RouterMixin):
    def __init__(self) -> None:
        self.routes: list[tuple[str, str, Callable, dict]] = []

    def get(self, path: str, *, response_model: Optional[Any] = None):
        return self._add_route("GET", path, response_model=response_model)

    def post(self, path: str, *, response_model: Optional[Any] = None, status_code: Optional[int] = None):
        return self._add_route("POST", path, response_model=response_model, status_code=status_code)

    def put(self, path: str, *, response_model: Optional[Any] = None, status_code: Optional[int] = None):
        return self._add_route("PUT", path, response_model=response_model, status_code=status_code)

    def delete(self, path: str, *, status_code: Optional[int] = None):
        return self._add_route("DELETE", path, status_code=status_code)

# Module level exports
__all__ = [
    "FastAPI",
    "APIRouter",
    "HTTPException",
    "Depends",
    "status",
]
