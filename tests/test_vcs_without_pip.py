# fetchcode is a free software tool from nexB Inc. and others.
# Visit https://github.com/aboutcode-org/fetchcode for support and download.
#
# Copyright (c) nexB Inc. and others. All rights reserved.
# http://nexb.com and http://aboutcode.org
#
# This software is licensed under the Apache License version 2.0.
#
# You may not use this software except in compliance with the License.
# You may obtain a copy of the License at:
# http://apache.org/licenses/LICENSE-2.0
# Unless required by applicable law or agreed to in writing, software distributed
# under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR
# CONDITIONS OF ANY KIND, either express or implied. See the License for the
# specific language governing permissions and limitations under the License.

import subprocess
import sys

import pytest

BLOCK_PIP = """
import sys

class PipBlocker:
    def find_spec(self, name, path=None, target=None):
        if name.partition(".")[0] == "pip":
            raise ModuleNotFoundError(f"No module named {name!r}", name=name)

sys.meta_path.insert(0, PipBlocker())
"""


@pytest.mark.parametrize("module", ["fetchcode.vcs", "fetchcode.vcs.git"])
def test_import_does_not_need_pip_installed(module):
    # Use a new interpreter as pip may already be imported in this one.
    code = f"{BLOCK_PIP}\nimport {module}"
    result = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True)
    assert result.returncode == 0, result.stderr


def test_vendored_vcs_package_registers_all_backends():
    code = (
        f"{BLOCK_PIP}\n"
        "from fetchcode.vcs.pip._internal.vcs import vcs\n"
        "print(*sorted(backend.name for backend in vcs.backends))"
    )
    result = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True)
    assert result.returncode == 0, result.stderr
    assert result.stdout.split() == ["bzr", "git", "hg", "svn"]
