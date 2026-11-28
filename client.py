import subprocess
import sys
import parser

server_ip = sys.argv[1] if len(sys.argv) > 1 else '127.0.0.1'


def client(server_ip):
    p = subprocess.Popen(['iperf', '-c', server_ip, '-i', '1', '-t', '5'],
                         stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    out, err = p.communicate()
    return out, err


result, error = client(server_ip)
if error:
    print('ERROR:', error)
    sys.exit(1)
for value in parser.parser(result):
    if value['Transfer'] > 2 and value['Bitrate'] > 20:
        print(value)
