import re

REGEXP = re.compile(
    r'\[\s*\d+\]\s+([\d.]+)\s*-\s*([\d.]+)\s+sec\s+'
    r'([\d.]+)\s+([KMG]?)Bytes\s+([\d.]+)\s+([KMG]?)bits/sec')
BYTES = {'': 1 / 1024 ** 2, 'K': 1 / 1024, 'M': 1, 'G': 1024}
BITS = {'': 1e-6, 'K': 1e-3, 'M': 1, 'G': 1e3}


def parser(text):
    """Повертає список інтервалів iperf: Interval, Transfer (МБайт), Bitrate (Мбіт/с)."""
    result = []
    for m in REGEXP.finditer(text):
        start, end, tr, tu, br, bu = m.groups()
        result.append({'Interval': f'{start}-{end}',
                       'Transfer': round(float(tr) * BYTES[tu], 2),
                       'Bitrate': round(float(br) * BITS[bu], 2)})
    return result
