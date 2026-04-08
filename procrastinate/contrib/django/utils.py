from __future__ import annotations

import importlib.metadata
import importlib.util
from typing import Any

from django.db import connections


def connector_params(alias: str = "default") -> dict[str, Any]:
    """
    Returns parameters for in a format that is suitable to be passed to a
    connector constructor (see `howto/django`).

    Parameters
    ----------
    alias :
        Alias of the database, to read in the keys of settings.DATABASES,
        by default ``default``.

    Returns
    -------
    :
        Provide these keyword arguments when instantiating your connector
    """
    pass


def package_is_installed(name: str) -> bool:
    pass


def package_is_version(name: str, major: int) -> bool:
    """
    Check if package's (PEP440) version matches given major version number
    """
    pass
