"""
Platform detection and clipboard helpers.

 Copyright (C) Ren Tatsumoto <tatsu at autistici.org> and contributors
 Copyright (C) 2026 fkzys <fkzys@proton.me>
                    https://github.com/fkzys/transformers_ocr

 SPDX-License-Identifier: GPL-3.0-or-later

 You should have received a copy of the GNU General Public License
 along with this program.  If not, see <https://www.gnu.org/licenses/>.
"""

import enum
import os
import shutil

from transformers_ocr.exceptions import MissingProgram


def _is_xorg() -> bool:
    return "WAYLAND_DISPLAY" not in os.environ


class Platform(enum.Enum):
    Xorg = enum.auto()
    Wayland = enum.auto()

    @classmethod
    def current(cls) -> "Platform":
        if _is_xorg():
            return cls.Xorg
        return cls.Wayland


def get_clip_copy_args() -> tuple[str, ...]:
    if _is_xorg():
        return ("xclip", "-selection", "clipboard")
    return ("wl-copy",)


def raise_if_missing(program: str):
    from transformers_ocr import PROGRAM
    if not shutil.which(program):
        raise MissingProgram(
            f"{program} must be installed for {PROGRAM} to work."
        )


def take_fullscreen_screenshot(screenshot_path: str):
    """Capture the entire screen without any selection UI."""
    from transformers_ocr.screengrab import grab_fullscreen
    if not grab_fullscreen(screenshot_path):
        raise RuntimeError(
            "Screen capture failed. "
            "On X11: ensure libX11 is available. "
            "On Wayland: ensure xdg-desktop-portal is running."
        )
