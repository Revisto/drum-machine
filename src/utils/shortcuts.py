# utils/shortcuts.py
#
# Copyright 2025 revisto
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.
#
# SPDX-License-Identifier: GPL-3.0-or-later

import re
import sys
from typing import List

_PRIMARY_RE = re.compile(r"<primary>", re.IGNORECASE)


def platform_accels(accels: List[str]) -> List[str]:
    """Map <primary> to the Command key on macOS

    GTK resolves <primary> to Control on every platform, so macOS
    accelerators have to use <Meta> (the Command key) explicitly.
    """
    if sys.platform != "darwin":
        return accels
    return [_PRIMARY_RE.sub("<Meta>", accel) for accel in accels]
