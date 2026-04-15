def chatbot_response(message):

    message = message.lower()

    if "ddos" in message:
        if "prevent" in message or "mitigation" in message:
            return "To mitigate DDoS attacks, apply rate limiting, traffic filtering, firewall rules, and deploy intrusion detection systems."
        return "DDoS (Distributed Denial of Service) is a flooding attack where attackers overwhelm a network with excessive traffic, causing service disruption."

    elif "port" in message and "scan" in message:
        return "Port Scanning is a reconnaissance technique where attackers scan open ports to identify vulnerabilities in a system."

    elif "brute" in message:
        return "Brute Force attack involves repeated login attempts using multiple password combinations to gain unauthorized access."

    elif "web" in message and "attack" in message:
        return "Web attacks include SQL injection, XSS, and other vulnerabilities targeting web applications."

    elif "collect" in message or "dataset" in message or "data collection" in message:
        return (
            "To collect network traffic data:\n"
            "1. Install Wireshark.\n"
            "2. Capture network traffic.\n"
            "3. Save the capture as a .pcap file.\n"
            "4. Use CICFlowMeter to convert .pcap to CSV.\n"
            "5. Upload the CSV file to this platform for analysis."
        )

    elif "packet rate" in message:
        return "Packet rate represents how many packets are transmitted per second in the network."

    elif "throughput" in message:
        return "Throughput measures the amount of data transferred per second in the network."

    elif "latency" in message:
        return "Latency represents the delay in communication between source and destination."

    else:
        return "I can help you with attack explanations, mitigation strategies, or how to collect network traffic datasets."
