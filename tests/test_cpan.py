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

from unittest.mock import call
from unittest.mock import patch

import pytest

from fetchcode.cpan import CPAN
from fetchcode.download_urls import download_url

get_download_url = CPAN.get_download_url


@pytest.fixture
def valid_purl():
    return "pkg:cpan/EXAMPLE/Some-Module@1.2.3"


@pytest.mark.parametrize(
    "purl",
    ["pkg:cpan/GDT/URI-PackageURL@2.22", "pkg:cpan/URI-PackageURL@2.22?author=gdt"],
)
@pytest.mark.parametrize("wrapped", [False, True])
def test_success_from_author_scoped_metacpan_api(purl, wrapped):
    api_url = "https://fastapi.metacpan.org/v1/release/GDT/URI-PackageURL-2.22"
    expected_url = "https://cpan.metacpan.org/authors/id/G/GD/GDT/URI-PackageURL-2.22.tar.gz"
    release = {"author": "GDT", "download_url": expected_url}
    payload = {"release": release, "total": 1} if wrapped else release

    with (
        patch("fetchcode.cpan.fetch_json_response", return_value=payload) as mock_fetch,
        patch("fetchcode.cpan._http_exists", return_value=True) as mock_exists,
    ):
        assert download_url(purl) == expected_url
        mock_fetch.assert_called_once_with(url=api_url)
        assert mock_exists.call_args_list == [call(api_url), call(expected_url)]


def test_fallback_to_author_path(valid_purl):
    expected_url = "https://cpan.metacpan.org/authors/id/E/EX/EXAMPLE/Some-Module-1.2.3.tar.gz"

    with (
        patch("fetchcode.cpan.fetch_json_response", side_effect=Exception("API error")),
        patch("fetchcode.cpan._http_exists") as mock_exists,
    ):

        mock_exists.side_effect = lambda url: url.endswith(".tar.gz")

        result = get_download_url(valid_purl)
        assert result == expected_url
        assert mock_exists.call_count >= 1


def test_author_zip_fallback(valid_purl):
    tar_url = "https://cpan.metacpan.org/authors/id/E/EX/EXAMPLE/Some-Module-1.2.3.tar.gz"
    zip_url = "https://cpan.metacpan.org/authors/id/E/EX/EXAMPLE/Some-Module-1.2.3.zip"

    with (
        patch("fetchcode.cpan.fetch_json_response", return_value={}),
        patch("fetchcode.cpan._http_exists") as mock_exists,
    ):

        mock_exists.side_effect = lambda url: url == zip_url

        result = get_download_url(valid_purl)
        assert result == zip_url
        assert mock_exists.call_count == 3
        assert tar_url in [call[0][0] for call in mock_exists.call_args_list]


def test_neither_api_nor_fallback_works(valid_purl):
    with (
        patch("fetchcode.cpan.fetch_json_response", return_value={}),
        patch("fetchcode.cpan._http_exists", return_value=False) as mock_exists,
    ):

        result = get_download_url(valid_purl)
        assert result is None
        assert mock_exists.call_count == 3


@pytest.mark.parametrize(
    "purl",
    [
        "pkg:cpan/EXAMPLE/Some-Module",
        "pkg:cpan/Some-Module@1.2.3",
        "pkg:cpan/EXAMPLE/Some%3A%3AModule@1.2.3",
    ],
)
def test_purl_does_not_identify_an_author_scoped_release(purl):
    with patch("fetchcode.cpan._http_exists", return_value=False) as mock_exists:
        assert get_download_url(purl) is None
        mock_exists.assert_not_called()


def test_missing_metacpan_release_falls_back_to_author_path(valid_purl):
    api_url = "https://fastapi.metacpan.org/v1/release/EXAMPLE/Some-Module-1.2.3"
    tar_url = "https://cpan.metacpan.org/authors/id/E/EX/EXAMPLE/Some-Module-1.2.3.tar.gz"
    with (
        patch("fetchcode.cpan.fetch_json_response", return_value={"release": None}),
        patch("fetchcode.cpan._http_exists", return_value=True) as mock_exists,
    ):
        assert get_download_url(valid_purl) == tar_url
        assert mock_exists.call_args_list == [call(api_url), call(tar_url)]
