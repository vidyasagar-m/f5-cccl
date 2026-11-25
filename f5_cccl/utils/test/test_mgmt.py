from unittest.mock import patch

import pytest

from f5_cccl.utils.mgmt import mgmt_root


@pytest.mark.parametrize("ca_certs, expected_verify", [
    (None, False),
    ("", False),
    ("/tmp/bigip-ca.pem", "/tmp/bigip-ca.pem"),
])
def test_mgmt_root_forwards_tls_options(ca_certs, expected_verify):
    with patch("f5_cccl.utils.mgmt.ManagementRoot") as management_root:
        if ca_certs is None:
            result = mgmt_root("bigip", "admin", "password", 443, "tmos")
        else:
            result = mgmt_root("bigip", "admin", "password", 443, "tmos",
                               ca_certs)

    management_root.assert_called_once_with(
        "bigip", "admin", "password", port=443, token="tmos",
        verify=expected_verify)
    assert result is management_root.return_value


def test_mgmt_root_propagates_connection_failure():
    with patch("f5_cccl.utils.mgmt.ManagementRoot",
               side_effect=RuntimeError("connection failed")):
        with pytest.raises(RuntimeError, match="connection failed"):
            mgmt_root("bigip", "admin", "password", 443, "tmos",
                      "/tmp/bigip-ca.pem")
