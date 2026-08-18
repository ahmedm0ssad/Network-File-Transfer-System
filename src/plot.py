import matplotlib.pyplot as plt

def plot_packet_id_vs_time(packet_ids, times, retransmitted_packets, retransmission_count, window_size, timeout_interval):
    plt.scatter(times, packet_ids, c='b', label='Received Packet ID')

    if retransmitted_packets:
        plt.scatter(retransmitted_packets[0], retransmitted_packets[1], c='r', label='Retransmitted Packet ID')

    plt.xlabel('Time (seconds)')
    plt.ylabel('Packet ID')
    plt.title('Received Packet ID vs. Time')
    plt.legend()

    plt.text(0.05, 0.9, f"Retransmission Count: {retransmission_count}", transform=plt.gca().transAxes)
    plt.text(0.05, 0.85, f"Window Size: {window_size}", transform=plt.gca().transAxes)
    plt.text(0.05, 0.8, f"Timeout Interval: {timeout_interval}", transform=plt.gca().transAxes)

    plt.show()
    
    
    
# Define the parameters
packet_ids = [1, 2, 3, 4, 5]  # Replace with your list of packet IDs
times = [0.1, 0.2, 0.3, 0.4, 0.5]  # Replace with your list of times
retransmitted_packets = ([1, 3], [0.15, 0.35])  # Replace with your list of retransmitted packets and their times
retransmission_count = 2  # Replace with your retransmission count
window_size = 5  # Replace with your window size
timeout_interval = 1  # Replace with your timeout interval

# Call the function
plot_packet_id_vs_time(packet_ids, times, retransmitted_packets, retransmission_count, window_size, timeout_interval)