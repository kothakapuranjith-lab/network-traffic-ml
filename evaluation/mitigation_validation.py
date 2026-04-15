import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import matplotlib.pyplot as plt
from model.predict_engine import analyze_traffic


def validate_mitigation(csv_path):

    result = analyze_traffic(csv_path)

    before = result["before_metrics"]
    after = result["after_metrics"]

    def plot_metric(metric_name, before_value, after_value):
        plt.figure()
        plt.bar(["Before", "After"], [before_value, after_value])
        plt.title(f"{metric_name} Before vs After Mitigation")
        plt.ylabel(metric_name)

        filename = metric_name.replace(" ", "_").lower() + ".png"
        plt.savefig(f"evaluation/{filename}")
        plt.show()

    # Generating separate graphs
    plot_metric("Packet Rate", before["packet_rate"], after["packet_rate"])
    plot_metric("Throughput", before["throughput"], after["throughput"])
    plot_metric("Latency", before["latency"], after["latency"])

    return result


if __name__ == "__main__":
    output = validate_mitigation(
        "data/Friday-WorkingHours-Afternoon-DDos.pcap_ISCX.csv"
    )

    print("\n--- VALIDATION RESULT ---")
    for key, value in output.items():
        print(f"{key}: {value}")
