"""Helpers shared by the folder schemas."""

from __future__ import annotations

from pydantic import ValidationError


def flatten(exc: ValidationError) -> list[str]:
    """Turn Pydantic errors into one `dotted.path: message` line each."""
    return [f"{'.'.join(str(p) for p in err['loc']) or 'file'}: {err['msg']}" for err in exc.errors()]
