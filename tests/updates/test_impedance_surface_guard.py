# Copyright (C) 2015-2026: The University of Edinburgh, United Kingdom
#
# This file is part of the gprMax source code base.
#
# gprMax is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.

"""Regression tests for non-CPU surface-impedance guard in Updates."""

from types import SimpleNamespace

import pytest

from gprMax.updates.updates import Updates


def test_update_impedance_surfaces_raises_when_present_on_non_cpu_backend():
    updater = SimpleNamespace(grid=SimpleNamespace(impedance_surfaces=object()))

    with pytest.raises(NotImplementedError, match="Surface impedance updates are not supported"):
        Updates.update_impedance_surfaces(updater)


def test_update_impedance_surfaces_noop_when_absent():
    updater = SimpleNamespace(grid=SimpleNamespace(impedance_surfaces=None))
    Updates.update_impedance_surfaces(updater)
