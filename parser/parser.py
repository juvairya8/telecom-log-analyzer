import re
import pandas as pd

def parse_logs(file_path):

    logs = []

    pattern = r'%(\w+)-(\d)-(\w+):\s+(.*)'

    with open(file_path, 'r', errors='ignore') as file:

        for line in file:

            match = re.search(pattern, line)

            if match:

                logs.append({

                    "event_type": match.group(1),

                    "severity": match.group(2),

                    "event_code": match.group(3),

                    "message": match.group(4)

                })

    return pd.DataFrame(logs)