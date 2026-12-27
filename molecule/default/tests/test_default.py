import os

import testinfra.utils.ansible_runner

testinfra_hosts = testinfra.utils.ansible_runner.AnsibleRunner(
    os.environ["MOLECULE_INVENTORY_FILE"]).get_hosts("all")


def test_hosts_file(host):
    f = host.file("/etc/hosts")

    assert f.exists
    assert f.user == "root"
    assert f.group == "root"


def test_lighttpd_installed(host):
    assert host.package("lighttpd").is_installed


def test_lighttpd_config(host):
    assert host.file("/etc/lighttpd/lighttpd.conf").exists
    assert host.file("/etc/lighttpd/sites-enabled/default.conf").exists
