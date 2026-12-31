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
from fetchcode.package_versions import parse_goproxy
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


class FakeGoProxyHTTPResponse:
    def __init__(self, url, text=None, json_data=None, status_code=200):
        self.url = url
        self.text = text or ""
        self._json_data = json_data
        self.status_code = status_code

    def raise_for_status(self):
        if self.status_code >= 400:
            raise requests.HTTPError(f"{self.status_code} for {self.url}", response=self)

    def json(self):
        return self._json_data


def make_mock_goproxy_get(handlers_by_url):
    """
    Return a mocked ``requests.get`` callable and recorded URL list.
    """
    requested_urls = []

    def fake_get(url, *args, **kwargs):
        requested_urls.append(url)
        outcome = handlers_by_url.get(url)
        if isinstance(outcome, Exception):
            raise outcome
        if callable(outcome):
            return outcome(url)
        if isinstance(outcome, FakeGoProxyHTTPResponse):
            return outcome
        return FakeGoProxyHTTPResponse(url, status_code=404)

    return fake_get, requested_urls


@pytest.mark.parametrize("env_value", [None, "", "   "])
def test_get_golang_versions_default_proxy_when_unset_or_empty(monkeypatch, env_value):
    if env_value is None:
        monkeypatch.delenv("GOPROXY", raising=False)
    else:
        monkeypatch.setenv("GOPROXY", env_value)

    list_url = "https://proxy.golang.org/github.com/blockloop/scan/@v/list"
    info_url = "https://proxy.golang.org/github.com/blockloop/scan/@v/v1.0.0.info"
    fake_get, requested_urls = make_mock_goproxy_get(
        {
            list_url: FakeGoProxyHTTPResponse(list_url, text="v1.0.0\n"),
            info_url: FakeGoProxyHTTPResponse(
                info_url,
                json_data={"Version": "v1.0.0", "Time": "2018-02-22T03:48:05Z"},
            ),
        }
    )

    with mock.patch("fetchcode.package_versions.requests.get", side_effect=fake_get):
        result = list(versions("pkg:golang/github.com/blockloop/scan"))

    assert [v.value for v in result] == ["v1.0.0"]
    assert requested_urls == [list_url, info_url]


@pytest.mark.parametrize(
    "goproxy_env",
    [
        "https://goproxy.example.com",
        "https://goproxy.example.com/",
        "https://goproxy.example.com///",
    ],
)
def test_get_golang_versions_custom_proxy_and_trailing_slash_normalization(
    monkeypatch, goproxy_env
):
    monkeypatch.setenv("GOPROXY", goproxy_env)

    list_url = "https://goproxy.example.com/github.com/private/mod/@v/list"
    info_url = "https://goproxy.example.com/github.com/private/mod/@v/v1.2.3.info"
    fake_get, requested_urls = make_mock_goproxy_get(
        {
            list_url: FakeGoProxyHTTPResponse(list_url, text="v1.2.3\n"),
            info_url: FakeGoProxyHTTPResponse(
                info_url,
                json_data={"Version": "v1.2.3", "Time": "2024-01-10T12:00:00Z"},
            ),
        }
    )

    with mock.patch("fetchcode.package_versions.requests.get", side_effect=fake_get):
        result = list(versions("pkg:golang/github.com/private/mod"))

    assert len(result) == 1
    assert result[0].value == "v1.2.3"
    assert requested_urls == [list_url, info_url]


@pytest.mark.parametrize("status_code", [404, 410])
def test_get_golang_versions_comma_fallback_on_404_and_410(monkeypatch, status_code):
    monkeypatch.setenv("GOPROXY", "https://proxy1.example.com,https://proxy2.example.com")

    list_url_1 = "https://proxy1.example.com/github.com/example/pkg/@v/list"
    list_url_2 = "https://proxy2.example.com/github.com/example/pkg/@v/list"
    info_url_2 = "https://proxy2.example.com/github.com/example/pkg/@v/v0.5.0.info"
    fake_get, requested_urls = make_mock_goproxy_get(
        {
            list_url_1: FakeGoProxyHTTPResponse(list_url_1, status_code=status_code),
            list_url_2: FakeGoProxyHTTPResponse(list_url_2, text="v0.5.0\n"),
            info_url_2: FakeGoProxyHTTPResponse(
                info_url_2,
                json_data={"Version": "v0.5.0", "Time": "2023-05-01T00:00:00Z"},
            ),
        }
    )

    with mock.patch("fetchcode.package_versions.requests.get", side_effect=fake_get):
        result = list(versions("pkg:golang/github.com/example/pkg"))

    assert [v.value for v in result] == ["v0.5.0"]
    assert requested_urls == [list_url_1, list_url_2, info_url_2]


@pytest.mark.parametrize(
    "error_outcome,expected_exc",
    [
        (
            FakeGoProxyHTTPResponse("https://proxy1.example.com", status_code=500),
            requests.HTTPError,
        ),
        (requests.ConnectionError("connection failed"), requests.ConnectionError),
    ],
)
def test_get_golang_versions_comma_does_not_fallback_on_500_or_network_error(
    monkeypatch, error_outcome, expected_exc
):
    monkeypatch.setenv("GOPROXY", "https://proxy1.example.com,https://proxy2.example.com")

    list_url_1 = "https://proxy1.example.com/github.com/private/pkg/@v/list"
    fake_get, requested_urls = make_mock_goproxy_get({list_url_1: error_outcome})

    with mock.patch("fetchcode.package_versions.requests.get", side_effect=fake_get):
        with pytest.raises(expected_exc):
            list(versions("pkg:golang/github.com/private/pkg"))

    assert requested_urls == [list_url_1]


@pytest.mark.parametrize(
    "error_outcome",
    [
        FakeGoProxyHTTPResponse("https://proxy1.example.com", status_code=500),
        FakeGoProxyHTTPResponse("https://proxy1.example.com", status_code=404),
        requests.ConnectionError("network unreachable"),
    ],
)
def test_get_golang_versions_pipe_fallback_on_http_and_network_errors(monkeypatch, error_outcome):
    monkeypatch.setenv("GOPROXY", "https://proxy1.example.com|https://proxy2.example.com")

    list_url_1 = "https://proxy1.example.com/github.com/example/pkg/@v/list"
    list_url_2 = "https://proxy2.example.com/github.com/example/pkg/@v/list"
    info_url_2 = "https://proxy2.example.com/github.com/example/pkg/@v/v2.0.0.info"
    fake_get, requested_urls = make_mock_goproxy_get(
        {
            list_url_1: error_outcome,
            list_url_2: FakeGoProxyHTTPResponse(list_url_2, text="v2.0.0\n"),
            info_url_2: FakeGoProxyHTTPResponse(
                info_url_2,
                json_data={"Version": "v2.0.0", "Time": "2025-01-01T00:00:00Z"},
            ),
        }
    )

    with mock.patch("fetchcode.package_versions.requests.get", side_effect=fake_get):
        result = list(versions("pkg:golang/github.com/example/pkg"))

    assert [v.value for v in result] == ["v2.0.0"]
    assert requested_urls == [list_url_1, list_url_2, info_url_2]


def test_get_golang_versions_info_follows_proxy_policy_and_does_not_leak_private_modules(
    monkeypatch,
):
    # Private proxy without public fallback must raise instead of hitting proxy.golang.org
    monkeypatch.setenv("GOPROXY", "https://private.corp.local")
    list_url = "https://private.corp.local/github.com/corp/secret/@v/list"
    info_url = "https://private.corp.local/github.com/corp/secret/@v/v1.0.0.info"
    fake_get, requested_urls = make_mock_goproxy_get(
        {
            list_url: FakeGoProxyHTTPResponse(list_url, text="v1.0.0\n"),
            info_url: FakeGoProxyHTTPResponse(info_url, status_code=404),
        }
    )

    with mock.patch("fetchcode.package_versions.requests.get", side_effect=fake_get):
        with pytest.raises(requests.HTTPError):
            list(versions("pkg:golang/github.com/corp/secret"))

    assert requested_urls == [list_url, info_url]
    assert not any("proxy.golang.org" in url for url in requested_urls)

    # Comma policy on .info: falls back on 404, does not fall back on 500
    monkeypatch.setenv("GOPROXY", "https://p1.example.com,https://p2.example.com")
    p1_list = "https://p1.example.com/github.com/corp/mod/@v/list"
    p1_info = "https://p1.example.com/github.com/corp/mod/@v/v1.0.0.info"
    p2_info = "https://p2.example.com/github.com/corp/mod/@v/v1.0.0.info"
    fake_get_fallback, requested_urls_fallback = make_mock_goproxy_get(
        {
            p1_list: FakeGoProxyHTTPResponse(p1_list, text="v1.0.0\n"),
            p1_info: FakeGoProxyHTTPResponse(p1_info, status_code=404),
            p2_info: FakeGoProxyHTTPResponse(
                p2_info,
                json_data={"Version": "v1.0.0", "Time": "2024-02-02T00:00:00Z"},
            ),
        }
    )

    with mock.patch("fetchcode.package_versions.requests.get", side_effect=fake_get_fallback):
        result = list(versions("pkg:golang/github.com/corp/mod"))

    assert [v.value for v in result] == ["v1.0.0"]
    assert requested_urls_fallback == [p1_list, p1_info, p2_info]

    # Comma policy on .info must NOT fall back on 500
    fake_get_500, requested_urls_500 = make_mock_goproxy_get(
        {
            p1_list: FakeGoProxyHTTPResponse(p1_list, text="v1.0.0\n"),
            p1_info: FakeGoProxyHTTPResponse(p1_info, status_code=500),
        }
    )
    with mock.patch("fetchcode.package_versions.requests.get", side_effect=fake_get_500):
        with pytest.raises(requests.HTTPError):
            list(versions("pkg:golang/github.com/corp/mod"))

    assert requested_urls_500 == [p1_list, p1_info]

    # Pipe policy on .info: falls back on network error
    monkeypatch.setenv("GOPROXY", "https://p1.example.com|https://p2.example.com")
    fake_get_pipe, requested_urls_pipe = make_mock_goproxy_get(
        {
            p1_list: FakeGoProxyHTTPResponse(p1_list, text="v1.0.0\n"),
            p1_info: requests.ConnectionError("timeout"),
            p2_info: FakeGoProxyHTTPResponse(
                p2_info,
                json_data={"Version": "v1.0.0", "Time": "2024-03-03T00:00:00Z"},
            ),
        }
    )
    with mock.patch("fetchcode.package_versions.requests.get", side_effect=fake_get_pipe):
        result_pipe = list(versions("pkg:golang/github.com/corp/mod"))

    assert [v.value for v in result_pipe] == ["v1.0.0"]
    assert requested_urls_pipe == [p1_list, p1_info, p2_info]


def test_get_golang_versions_off_makes_no_http_requests(monkeypatch):
    monkeypatch.setenv("GOPROXY", "off")
    with mock.patch("fetchcode.package_versions.requests.get") as mock_get:
        result = list(versions("pkg:golang/github.com/blockloop/scan"))

    assert result == []
    mock_get.assert_not_called()


def test_get_golang_versions_direct_never_constructs_http_url(monkeypatch, caplog):
    monkeypatch.setenv("GOPROXY", "direct")
    with mock.patch("fetchcode.package_versions.requests.get") as mock_get:
        result = list(versions("pkg:golang/github.com/blockloop/scan"))

    assert result == []
    mock_get.assert_not_called()
    assert "GOPROXY 'direct' mode is not supported" in caplog.text

    # direct is terminal: must not continue to later proxies after it
    monkeypatch.setenv("GOPROXY", "direct,https://proxy.golang.org")
    with mock.patch("fetchcode.package_versions.requests.get") as mock_get_later:
        result_with_later = list(versions("pkg:golang/github.com/blockloop/scan"))

    assert result_with_later == []
    mock_get_later.assert_not_called()

    # Fallback into direct after a 404 on a private proxy must not build https://direct
    # or leak to https://proxy.golang.org
    monkeypatch.setenv("GOPROXY", "https://private.corp.local,direct")
    private_list = "https://private.corp.local/github.com/corp/mod/@v/list"
    fake_get, requested_urls = make_mock_goproxy_get(
        {private_list: FakeGoProxyHTTPResponse(private_list, status_code=404)}
    )
    with mock.patch("fetchcode.package_versions.requests.get", side_effect=fake_get):
        result_after_404 = list(versions("pkg:golang/github.com/corp/mod"))

    assert result_after_404 == []
    assert requested_urls == [private_list]


def test_parse_goproxy_rejects_invalid_entries():
    assert parse_goproxy("OFF") == [("off", None)]
    assert parse_goproxy("DIRECT") == [("direct", None)]
    with pytest.raises(ValueError):
        parse_goproxy("not-a-valid-proxy")
