#!/usr/bin/env python3
"""
Thin wrapper installed as /usr/bin/transformers_ocr.
The package lives in /usr/lib/transformers_ocr/.

 Copyright (C) Ren Tatsumoto <tatsu at autistici.org> and contributors
 Copyright (C) 2026 fkzys <fkzys@proton.me>
                    https://github.com/fkzys/transformers_ocr

 SPDX-License-Identifier: GPL-3.0-or-later

 You should have received a copy of the GNU General Public License
 along with this program.  If not, see <https://www.gnu.org/licenses/>.
"""

import os
import sys

# Add the package directory to sys.path so that `import transformers_ocr`
# works regardless of which Python interpreter runs this script (system,
# venv, bwrap, etc.).
_PKGLIB = os.path.join(
    os.path.dirname(os.path.realpath(__file__)),
    "..", "lib", "transformers_ocr",
)
if os.path.isdir(_PKGLIB) and _PKGLIB not in sys.path:
    sys.path.insert(0, _PKGLIB)

from transformers_ocr.cli import main  # noqa: E402


if __name__ == "__main__":
    main()
