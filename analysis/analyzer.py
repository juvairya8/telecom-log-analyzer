def count_events(df):

    return df['event_type'].value_counts()

def detect_anomalies(df):

    anomalies = []

    for _, row in df.iterrows():

        msg = row['message']

        if "HOG" in msg:
            anomalies.append("Process Hogging Detected")

        if "down" in msg.lower():
            anomalies.append("Interface Down Detected")

        if "expired" in msg.lower():
            anomalies.append("License Expired")

    return anomalies