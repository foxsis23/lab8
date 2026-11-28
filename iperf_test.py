import os
import parser

MIN_TRANSFER = float(os.getenv('MIN_TRANSFER', 2))
MIN_BITRATE = float(os.getenv('MIN_BITRATE', 20))


class TestSuite():

    def test_iperf_client_connection(self, client):
        out, err = client
        print(out)
        assert not err, f'iperf client error: {err}'
        intervals = parser.parser(out)
        assert intervals, 'У виводі iperf не знайдено інтервалів'
        for v in intervals:
            assert v['Transfer'] > MIN_TRANSFER, f"Transfer {v['Transfer']} <= {MIN_TRANSFER}"
            assert v['Bitrate'] > MIN_BITRATE, f"Bitrate {v['Bitrate']} <= {MIN_BITRATE}"
