import matplotlib.pyplot as plt

# Raw metrics (from validation results)
before_packet_rate = 172.78859462402585
after_packet_rate = 69.11543784961034

before_throughput = 61117.88418342388
after_throughput = 24447.153673369554

before_latency = 16955856.65227885
after_latency = 11869099.656595195

metrics = ['Packet Rate (pkts/s)', 'Throughput (bytes/s)', 'Latency (µs)']
before = [before_packet_rate, before_throughput, before_latency]
after = [after_packet_rate, after_throughput, after_latency]

x = range(len(metrics))

plt.figure()
plt.bar(x, before, label='Before Mitigation')
plt.bar(x, after, label='After Mitigation')
plt.xticks(x, metrics)
plt.ylabel('Value')
plt.title('DDoS Mitigation Effectiveness')
plt.legend()
plt.show()
