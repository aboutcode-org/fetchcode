# fetchcode is a free software tool from nexB Inc. and others.
# Visit https://github.com/aboutcode-org/fetchcode for support and download.

# Copyright (c) nexB Inc. and others. All rights reserved.
# http://nexb.com and http://aboutcode.org

# This software is licensed under the Apache License version 2.0.

# You may not use this software except in compliance with the License.
# You may obtain a copy of the License at:
# http://apache.org/licenses/LICENSE-2.0
# Unless required by applicable law or agreed to in writing, software distributed
# under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR
# CONDITIONS OF ANY KIND, either express or implied. See the License for the
# specific language governing permissions and limitations under the License.

import json
import os
from pathlib import Path
from unittest import mock

import pytest
import requests
import yaml
from packageurl import PackageURL

from fetchcode.package_versions import get_npm_registry_url
from fetchcode.package_versions import versions

FETCHCODE_REGEN_TEST_FIXTURES = os.getenv("FETCHCODE_REGEN_TEST_FIXTURES", False)

data_location = Path(__file__).parent / "data" / "package_versions"


def get_json_data(file):
    with file.open(encoding="utf-8") as f:
        return json.load(f)


def check_results_against_json(
    result,
    expected_file,
    regen=FETCHCODE_REGEN_TEST_FIXTURES,
):
    expected_data = get_json_data(expected_file)
    result_dict = [i.to_dict() for i in result]
    if regen:
        with expected_file.open(encoding="utf-8", mode="w") as f:
            json.dump(result_dict, f, indent=4)

    assert all([a in result_dict for a in expected_data])


@mock.patch("fetchcode.package_versions.get_response")
def test_get_launchpad_versions_from_purl(mock_get_response):
    side_effect = [get_json_data(data_location / "launchpad_mock_data.json")]
    purl = "pkg:deb/ubuntu/dpkg"
    expected_file = data_location / "launchpad.json"
    mock_get_response.side_effect = side_effect
    result = list(versions(purl))
    check_results_against_json(result, expected_file)


@mock.patch("fetchcode.package_versions.get_response")
def test_get_pypi_versions_from_purl(mock_get_response):
    side_effect = [get_json_data(data_location / "pypi_mock_data.json")]
    purl = "pkg:pypi/Djblets"
    expected_file = data_location / "pypi.json"
    mock_get_response.side_effect = side_effect
    result = list(versions(purl))
    check_results_against_json(result, expected_file)


@mock.patch("fetchcode.package_versions.get_response")
def test_get_cargo_versions_from_purl(mock_get_response):
    side_effect = [get_json_data(data_location / "cargo_mock_data.json")]
    purl = "pkg:cargo/yprox"
    expected_file = data_location / "cargo.json"
    mock_get_response.side_effect = side_effect
    result = list(versions(purl))
    check_results_against_json(result, expected_file)


@mock.patch("fetchcode.package_versions.get_response")
def test_get_gem_versions_from_purl(mock_get_response):
    side_effect = [get_json_data(data_location / "gem_mock_data.json")]
    purl = "pkg:gem/ruby-advisory-db-check"
    expected_file = data_location / "gem.json"
    mock_get_response.side_effect = side_effect
    result = list(versions(purl))
    check_results_against_json(result, expected_file)


def test_get_npm_registry_url():
    purl1 = PackageURL.from_string("pkg:npm/%40angular/animation")
    purl2 = PackageURL.from_string("pkg:npm/core")

    result_url1 = get_npm_registry_url(purl1)
    result_url2 = get_npm_registry_url(purl2)

    expected_url1 = "https://registry.npmjs.org/@angular/animation"
    expected_url2 = "https://registry.npmjs.org/core"

    assert result_url1 == expected_url1
    assert result_url2 == expected_url2


@mock.patch("fetchcode.package_versions.get_response")
def test_get_npm_versions_from_purl(mock_get_response):
    side_effect = [get_json_data(data_location / "npm_mock_data.json")]
    purl = "pkg:npm/%40angular/animation"
    expected_file = data_location / "npm.json"
    mock_get_response.side_effect = side_effect
    result = list(versions(purl))
    check_results_against_json(result, expected_file)


@mock.patch("fetchcode.package_versions.get_response")
def test_get_deb_versions_from_purl(mock_get_response):
    side_effect = [get_json_data(data_location / "deb_mock_data.json")]
    purl = "pkg:deb/debian/attr"
    expected_file = data_location / "deb.json"
    mock_get_response.side_effect = side_effect
    result = list(versions(purl))
    check_results_against_json(result, expected_file)


@mock.patch("fetchcode.package_versions.get_response")
def test_get_maven_versions_from_purl(mock_get_response):
    maven_mock_file = data_location / "maven_mock_data.xml"
    with maven_mock_file.open(mode="rb") as f:
        data = f.read()

    side_effect = [data]
    purl = "pkg:maven/org.apache.xmlgraphics/batik-anim"
    expected_file = data_location / "maven.json"
    mock_get_response.side_effect = side_effect
    result = list(versions(purl))
    check_results_against_json(result, expected_file)


@mock.patch("fetchcode.package_versions.get_response")
def test_get_nuget_versions_from_purl(mock_get_response):
    side_effect = [get_json_data(data_location / "nuget_mock_data.json")]
    purl = "pkg:nuget/EnterpriseLibrary.Common"
    expected_file = data_location / "nuget.json"
    mock_get_response.side_effect = side_effect
    result = list(versions(purl))
    check_results_against_json(result, expected_file)


@mock.patch("fetchcode.package_versions.get_response")
def test_get_composer_versions_from_purl(mock_get_response):
    side_effect = [get_json_data(data_location / "composer_mock_data.json")]
    purl = "pkg:composer/laravel/laravel"
    expected_file = data_location / "composer.json"
    mock_get_response.side_effect = side_effect
    result = list(versions(purl))
    check_results_against_json(result, expected_file)


@mock.patch("fetchcode.package_versions.get_response")
def test_get_hex_versions_from_purl(mock_get_response):
    side_effect = [get_json_data(data_location / "hex_mock_data.json")]
    purl = "pkg:hex/jason"
    expected_file = data_location / "hex.json"
    mock_get_response.side_effect = side_effect
    result = list(versions(purl))
    check_results_against_json(result, expected_file)


@mock.patch("fetchcode.package_versions.get_response")
def test_get_conan_versions_from_purl(mock_get_response):
    with open(data_location / "conan_mock_data.yml", "r") as file:
        data = yaml.safe_load(file)

    side_effect = [data]
    purl = "pkg:conan/openssl"
    expected_file = data_location / "conan.json"
    mock_get_response.side_effect = side_effect
    result = list(versions(purl))
    check_results_against_json(result, expected_file)


@mock.patch("fetchcode.utils.github_response")
def test_get_github_versions_from_purl(mock_github_response):
    github_mock_directory = data_location / "github"
    side_effect = []
    sorted_version_files = sorted(github_mock_directory.glob("*.json"))
    for path in sorted_version_files:
        side_effect.append(get_json_data(path))

    purl = "pkg:github/nexB/scancode-toolkit"
    expected_file = data_location / "github.json"
    mock_github_response.side_effect = side_effect
    result = list(versions(purl))
    check_results_against_json(result, expected_file)


@mock.patch("fetchcode.package_versions.get_response")
def test_get_golang_versions_from_purl(mock_get_response):
    golang_version_list_file = data_location / "golang/golang_mock_meta_data.txt"
    side_effect = []
    with golang_version_list_file.open(encoding="utf-8") as f:
        version_list = f.read()
        side_effect.append(version_list)

    for version in version_list.split():
        side_effect.append(
            get_json_data(data_location / f"golang/versions/golang_mock_{version}_data.json")
        )

    purl = "pkg:golang/github.com/blockloop/scan"
    expected_file = data_location / "golang.json"
    mock_get_response.side_effect = side_effect
    result = list(versions(purl))
    check_results_against_json(result, expected_file)


class FakeGoProxyResponse:
    def __init__(self, url, text=None, status_code=200):
        self.url = url
        self.text = text
        self.status_code = status_code

    def raise_for_status(self):
        if self.status_code >= 400:
            message = f"{self.status_code} for {self.url}"
            raise requests.HTTPError(message, response=self)


def get_fake_goproxy(version_list_by_module, status_code=404):
    """
    Return a fake ``requests.get`` that serves a dated ``@v/list`` for each
    module in ``version_list_by_module`` and ``status_code`` for anything else.
    Also return the list of requested URLs.
    """
    requested_urls = []

    def fake_get(url, *args, **kwargs):
        requested_urls.append(url)
        for module, version_list in version_list_by_module.items():
            if url == f"https://proxy.golang.org/{module}/@v/list":
                return FakeGoProxyResponse(url, text=version_list)
        return FakeGoProxyResponse(url, status_code=status_code)

    return fake_get, requested_urls


def test_get_golang_versions_from_purl_resolves_major_version_module_of_a_package():
    fake_get, requested_urls = get_fake_goproxy(
        {
            "github.com/nats-io/nats-server/v2": "v2.9.0 2022-09-09T19:10:15Z\n",
            "github.com/nats-io/nats-server": "v1.4.1 2019-02-07T22:01:26Z\n",
        }
    )
    with mock.patch("fetchcode.package_versions.requests.get", fake_get):
        result = list(versions("pkg:golang/github.com/nats-io/nats-server/v2/server"))

    assert [v.value for v in result] == ["v2.9.0"]
    assert requested_urls == [
        "https://proxy.golang.org/github.com/nats-io/nats-server/v2/server/@v/list",
        "https://proxy.golang.org/github.com/nats-io/nats-server/v2/@v/list",
    ]


def test_get_golang_versions_from_purl_resolves_module_deeper_than_three_elements():
    fake_get, _ = get_fake_goproxy(
        {
            "go.opentelemetry.io/otel/sdk/metric": "v1.28.0 2024-07-02T08:49:17Z\n",
            "go.opentelemetry.io/otel/sdk": "v1.0.0 2021-09-21T08:00:00Z\n",
        }
    )
    purl = "pkg:golang/go.opentelemetry.io/otel/sdk/metric/aggregation"
    with mock.patch("fetchcode.package_versions.requests.get", fake_get):
        result = list(versions(purl))

    assert [v.value for v in result] == ["v1.28.0"]


def test_get_golang_versions_from_purl_tries_next_module_on_gone():
    fake_get, _ = get_fake_goproxy(
        {"github.com/xx/a": "v1.0.0 2021-01-01T00:00:00Z\n"}, status_code=410
    )
    with mock.patch("fetchcode.package_versions.requests.get", fake_get):
        result = list(versions("pkg:golang/github.com/xx/a/b"))

    assert [v.value for v in result] == ["v1.0.0"]


def test_get_golang_versions_from_purl_returns_nothing_when_no_module_is_found():
    fake_get, requested_urls = get_fake_goproxy({})
    with mock.patch("fetchcode.package_versions.requests.get", fake_get):
        result = list(versions("pkg:golang/github.com/xx/a/b"))

    assert result == []
    assert requested_urls == [
        "https://proxy.golang.org/github.com/xx/a/b/@v/list",
        "https://proxy.golang.org/github.com/xx/a/@v/list",
        "https://proxy.golang.org/github.com/xx/@v/list",
    ]


def test_get_golang_versions_from_purl_raises_on_server_error():
    fake_get, _ = get_fake_goproxy({}, status_code=500)
    with (
        mock.patch("fetchcode.package_versions.requests.get", fake_get),
        pytest.raises(requests.HTTPError),
    ):
        list(versions("pkg:golang/github.com/xx/a/b"))
