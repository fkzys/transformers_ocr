"""
Validated data contract for the FIFO protocol.

 Copyright (C) Ren Tatsumoto <tatsu at autistici.org> and contributors
 Copyright (C) 2026 fkzys <fkzys@proton.me>
                    https://github.com/fkzys/transformers_ocr

 SPDX-License-Identifier: GPL-3.0-or-later

 You should have received a copy of the GNU General Public License
 along with this program.  If not, see <https://www.gnu.org/licenses/>.
"""

import dataclasses
import json

VALID_ACTIONS = frozenset({"recognize", "hold", "stop"})


@dataclasses.dataclass
class OcrCommand:
    action: str
    file_path: str | None
    delete_after: bool = False

    def as_json(self) -> str:
        return json.dumps(dataclasses.asdict(self))

    def validate(self) -> "OcrCommand":
        if self.action not in VALID_ACTIONS:
            raise ValueError(f"Invalid action: {self.action!r}")
        if self.action != "stop" and not self.file_path:
            raise ValueError(
                f"file_path is required for action {self.action!r}"
            )
        if self.file_path is not None and not isinstance(self.file_path, str):
            raise TypeError(
                f"file_path must be a string, got {type(self.file_path)}"
            )
        return self
