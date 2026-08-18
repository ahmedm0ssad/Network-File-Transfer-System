import socket
import select
import struct
import time

import matplotlib.pyplot as plt

def plot_packet_id_vs_time(packet_ids, times, retransmitted_packets, retransmission_count, window_size, timeout_interval):
    plt.scatter(times, packet_ids, c='b', label='Received Packet ID')

    if retransmitted_packets:
        plt.scatter(retransmitted_packets[0], retransmitted_packets[1], c='r', label='Retransmitted Packet ID')

    plt.xlabel('Time (seconds)')
    plt.ylabel('Packet ID')
    plt.title('Received Packet ID vs. Time')
    plt.legend()

    plt.text(0.5, 0.9, f"Retransmission Count: {retransmission_count}", transform=plt.gca().transAxes)
    plt.text(0.5, 0.85, f"Window Size: {window_size}", transform=plt.gca().transAxes)
    plt.text(0.5, 0.8, f"Timeout Interval: {timeout_interval}", transform=plt.gca().transAxes)

    plt.show()

def divide_into_chunks(filename, MSS):
    with open(filename, 'rb') as img:
        while True:
            chunk = img.read(MSS)
            if not chunk:
                break
            yield chunk

def create_packets(chunks, file_id):
    packets = []
    for i, chunk in enumerate(chunks):
        # If this is the last chunk, set the trailer to 0xFFFF
        trailer = 0xFFFF if i == len(chunks) - 1 else 0x00000000

        # Calculate the length of the chunk
        chunk_size = len(chunk)

        # Pack the packet ID, file ID, chunk size, chunk data, and trailer
        packet = struct.pack('HHI{}sI'.format(chunk_size), i, file_id, chunk_size, chunk, trailer)

        packets.append(packet)

    return packets

def send_packets(sock, packets, receiver_ip, receiver_port, window_size, timeout=1):
    # Initialize lists to store packet IDs and times
    sent_packet_ids = []
    sent_times = []
    # Initialize a list to store retransmitted packets and their times
    retransmitted_packets = ([], [])

    base = 0
    next_seq_num = 0
    num_packets = len(packets)

    # Record the start time
    start_time = time.time()

    # Initialize the number of packets and bytes
    num_bytes = sum(len(packet) for packet in packets)

    # Initialize the number of retransmissions
    num_retransmissions = 0

    while base < num_packets:
        while next_seq_num < base + window_size and next_seq_num < num_packets:
            sock.sendto(packets[next_seq_num], (receiver_ip, receiver_port))
            sent_packet_ids.append(next_seq_num)
            sent_times.append(time.time())
            print(f"Sent packet {next_seq_num}")
            next_seq_num += 1

        try:
            while True:
                ready = select.select([sock], [], [], timeout)
                if ready[0]:
                    
                    try:
                        ack, _ = sock.recvfrom(1024)
                    except ConnectionResetError:
                        print("Connection was forcibly closed by the remote host.")
                        continue
                    ack_num = int(ack.decode())
                    print(f"Received ACK for packet {ack_num}")
                    if ack_num >= base:
                        base = ack_num + 1

                if base == next_seq_num:
                    break
        except socket.timeout:
            print("Timeout, resending packets in the window")
            for i in range(base, next_seq_num):
                retransmitted_packets[0].append(i)
                retransmitted_packets[1].append(time.time())
            next_seq_num = base  # Resend all packets in the window

    # Record the end time
    end_time = time.time()

    # Calculate the elapsed time
    elapsed_time = end_time - start_time

    # Calculate the average transfer rate
    avg_transfer_rate_bytes = num_bytes / elapsed_time
    avg_transfer_rate_packets = num_packets / elapsed_time

    # Print the file transfer information
    print(f"Transfer start time: {start_time}")
    
    print(f"Transfer end time: {end_time}")
    
    print(f"Elapsed time: {elapsed_time}")
    
    print(f"Number of bytes: {num_bytes}")
    
    print(f"Number of retransmissions: {num_retransmissions}")
    
    print(f"Average transfer rate (bytes/sec): {avg_transfer_rate_bytes}")
    
    print(f"Average transfer rate (packets/sec): {avg_transfer_rate_packets}")

    sock.close()
    
    plot_packet_id_vs_time(sent_packet_ids, sent_times, retransmitted_packets, num_retransmissions, window_size, timeout)



receiver_ip = socket.gethostname()
receiver_port = 555
window_size = 4
MSS = 64
timeout = 1

# For small file
small = "small_file.jpeg"
file_id_small = 0

chunks_small = list(divide_into_chunks(small, MSS))
packets_small = create_packets(chunks_small, file_id_small)

sock_small = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock_small.settimeout(timeout)

send_packets(sock_small, packets_small, receiver_ip, receiver_port, window_size, timeout)


# ?========================================================================================

# For medium file
medium = "medium_file.jpeg"
file_id_medium = 1

chunks_medium = list(divide_into_chunks(medium, MSS))
packets_medium = create_packets(chunks_medium, file_id_medium)

sock_medium = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock_medium.settimeout(timeout)

send_packets(sock_medium, packets_medium, receiver_ip, receiver_port, window_size, timeout)

# ?========================================================================================

# For large file
large = "large_file.jpeg"
file_id_large = 2

chunks_large = list(divide_into_chunks(large, MSS))
packets_large = create_packets(chunks_large, file_id_large)

sock_large = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock_large.settimeout(timeout)

send_packets(sock_large, packets_large, receiver_ip, receiver_port, window_size, timeout)

# ?========================================================================================