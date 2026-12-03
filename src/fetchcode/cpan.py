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

import urllib.parse

from packageurl import PackageURL

from fetchcode import fetch_json_response
from fetchcode.utils import _http_exists


class CPAN:
    purl_pattern = "pkg:cpan/.*"
    base_url = "https://cpan.metacpan.org/"

    def get_download_url(purl: str):
        """Resolve a versioned, author-scoped CPAN distribution to a verified archive URL."""
        p = PackageURL.from_string(purl)
        author = (p.qualifiers or {}).get("author") or p.namespace
        if not author or not p.version or "::" in p.name:
            return None

        author = author.upper()
        author_path = urllib.parse.quote(author, safe="")
        release_name = urllib.parse.quote(f"{p.name}-{p.version}", safe="")
        api = f"https://fastapi.metacpan.org/v1/release/{author_path}/{release_name}"
        if _http_exists(api):
            data = fetch_json_response(url=api)
            release = data.get("release", data)
            if release:
                url = release.get("download_url")
                if url and _http_exists(url):
                    return url

        first = urllib.parse.quote(author[:1], safe="")
        prefix = urllib.parse.quote(author[:2], safe="")
        for ext in (".tar.gz", ".zip"):
            url = f"{CPAN.base_url}authors/id/{first}/{prefix}/{author_path}/{release_name}{ext}"
            if _http_exists(url):
                return url
