import socket
import struct
import time

def create_udp_receiver(sender_ip_address, sender_port_number):
    # Create a UDP socket
    udp_receiver = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    # Bind the socket to the sender's IP address and port number
    udp_receiver.bind((sender_ip_address, sender_port_number))
    return udp_receiver

def open_output_file(output_filename):
    # Open the output file in binary write mode
    output_file = open(output_filename, 'wb')
    return output_file

def receive_packet(udp_receiver, buffer_size):
    # Receive a packet
    packet, sender_address = udp_receiver.recvfrom(buffer_size)
    return packet, sender_address

def unpack_packet(packet):
    # Unpack the packet to get the packet ID, file ID, and chunk size
    packet_id, file_id, chunk_size = struct.unpack('HHI', packet[:8])
    # Unpack the rest of the packet to get the data and trailer
    packet_data, trailer = struct.unpack('{}sI'.format(chunk_size), packet[8:])
    return packet_id, packet_data, trailer

def write_data_to_file(output_file, packet_data):
    # Write the received data to the output file
    output_file.write(packet_data)

def send_acknowledgment(udp_receiver, packet_id, sender_address):
    # Send an acknowledgment back to the sender
    acknowledgment = str(packet_id).encode()
    udp_receiver.sendto(acknowledgment, sender_address)

def receive_packets(sender_ip_address, sender_port_number, output_filename):
    udp_receiver = create_udp_receiver(sender_ip_address, sender_port_number)
    output_file = open_output_file(output_filename)
    transfer_start_time = time.time()
    total_packets_received = 0 # to calculate the Stats at the end 
    total_bytes_received = 0 # to calculate the Stats at the end 

    while True:
        print("Waiting for a packet....")
        
        packet, sender_address = receive_packet(udp_receiver, 1024)
        
        packet_id, packet_data, trailer = unpack_packet(packet)
        
        print(f"Received packet ID: {packet_id}")
        
        write_data_to_file(output_file, packet_data)
        
        total_packets_received += 1 # to calculate the Stats at the end 
        
        total_bytes_received += len(packet_data) # to calculate the Stats at the end 
        
        send_acknowledgment(udp_receiver, packet_id, sender_address)

        if trailer == 0xFFFF:
            output_file.close()
            break

    transfer_end_time = time.time()
    
    Whole_time = transfer_end_time - transfer_start_time                                # Elapsed Time
    
    avg_transfer_rate_bytes = total_bytes_received / Whole_time
    
    avg_transfer_rate_packets = total_packets_received / Whole_time

    print(f"Transfer start time: {transfer_start_time}")
    
    print(f"Transfer end time: {transfer_end_time}")
    
    print(f"Whole time: {Whole_time}")
    
    print(f"Total packets received: {total_packets_received}")
    
    print(f"Total bytes received: {total_bytes_received}")
    
    print(f"Average transfer rate (bytes/sec): {avg_transfer_rate_bytes}")
    
    print(f"Average transfer rate (packets/sec): {avg_transfer_rate_packets}")


local_hostname = socket.gethostname()
local_port = 555

small_file = "Received\\small_received_file.jpeg"

receive_packets(local_hostname, local_port, small_file)
# ?========================================================================================

medium_file = "Received\\medium_received_file.jpeg"

receive_packets(local_hostname, local_port, medium_file)
# ?========================================================================================

large_file = "Received\\large_received_file.jpeg"

receive_packets(local_hostname, local_port, large_file)

# ?========================================================================================
