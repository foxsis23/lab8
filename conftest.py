import os
import subprocess
import time
import paramiko
import pytest

server_ip = os.getenv('IPERF_HOST', '127.0.0.1')
username = os.getenv('IPERF_USER', os.getenv('USER'))
password = os.getenv('IPERF_PASS', '')


@pytest.fixture(scope='function')
def server():
    """Підключається по ssh і піднімає iperf-сервер; після тесту зупиняє і закриває ssh."""
    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    ssh.connect(server_ip, username=username, password=password, timeout=10)
    ssh.exec_command('iperf -s')
    time.sleep(1)
    yield ssh
    ssh.exec_command('pkill -x iperf')
    ssh.close()


@pytest.fixture(scope='function')
def client(server):
    """Запускає iperf-клієнт, повертає (stdout, stderr)."""
    p = subprocess.Popen(['iperf', '-c', server_ip, '-i', '1', '-t', '5'],
                         stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    out, err = p.communicate()
    return out, err
