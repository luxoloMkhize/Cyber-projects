import socket
import struct
import textwrap
import datetime
import os
from collections import Counter

class PacketAnalyzer:
    def __init__(self):
        self.packet_count = 0
        self.protocol_stats = Counter()
        self.ip_stats = Counter()
        self.log_file = "packet_log.txt"
        
    def ethernet_frame(self, data):
        dest_mac, src_mac, proto = struct.unpack('! 6s 6s H', data[:14])
        return self.get_mac_addr(dest_mac), self.get_mac_addr(src_mac), socket.htons(proto), data[14:]
    
    def get_mac_addr(self, bytes_addr):
        bytes_str = map('{:02x}'.format, bytes_addr)
        return ':'.join(bytes_str).upper()
    
    def ipv4_packet(self, data):
        version_header_length = data[0]
        version = version_header_length >> 4
        header_length = (version_header_length & 15) * 4
        ttl, proto, src, target = struct.unpack('! 8x B B 2x 4s 4s', data[:20])
        return version, header_length, ttl, proto, self.ipv4(src), self.ipv4(target), data[header_length:]
    
    def ipv4(self, addr):
        return '.'.join(map(str, addr))
    
    def icmp_packet(self, data):
        icmp_type, code, checksum = struct.unpack('! B B H', data[:4])
        return icmp_type, code, checksum, data[4:]
    
    def tcp_packet(self, data):
        src_port, dest_port, sequence, acknowledgment, offset_reserved_flags = struct.unpack('! H H L L H', data[:14])
        offset = (offset_reserved_flags >> 12) * 4
        flag_urg = (offset_reserved_flags & 32) >> 5
        flag_ack = (offset_reserved_flags & 16) >> 4
        flag_psh = (offset_reserved_flags & 8) >> 3
        flag_rst = (offset_reserved_flags & 4) >> 2
        flag_syn = (offset_reserved_flags & 2) >> 1
        flag_fin = offset_reserved_flags & 1
        return src_port, dest_port, sequence, acknowledgment, flag_urg, flag_ack, flag_psh, flag_rst, flag_syn, flag_fin, data[offset:]
    
    def udp_packet(self, data):
        src_port, dest_port, length = struct.unpack('! H H H', data[:6])
        return src_port, dest_port, length, data[8:]
    
    def format_multi_line(self, prefix, string, size=80):
        size -= len(prefix)
        if isinstance(string, bytes):
            string = ''.join(r'\x{:02x}'.format(byte) for byte in string)
            if size % 2:
                size -= 1
        return '\n'.join([prefix + line for line in textwrap.wrap(string, size)])
    
    def get_protocol_name(self, proto_num):
        protocols = {1: 'ICMP', 6: 'TCP', 17: 'UDP'}
        return protocols.get(proto_num, f'OTHER({proto_num})')
    
    def analyze_packet(self, data):
        self.packet_count += 1
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        dest_mac, src_mac, eth_proto, data = self.ethernet_frame(data)
        
        print("\n" + "=" * 80)
        print(f"📦 PACKET #{self.packet_count} - {timestamp}")
        print("=" * 80)
        print(f"MAC: {src_mac} → {dest_mac} | Protocol: {eth_proto}")
        
        if eth_proto == 8:
            version, header_length, ttl, proto, src, target, data = self.ipv4_packet(data)
            proto_name = self.get_protocol_name(proto)
            
            self.protocol_stats[proto_name] += 1
            self.ip_stats[src] += 1
            self.ip_stats[target] += 1
            
            print(f"IPv4: {src} → {target} | TTL: {ttl} | Protocol: {proto_name}")
            
            with open(self.log_file, 'a', encoding='utf-8') as f:
                f.write(f"[{timestamp}] IPv4: {src} → {target} | Protocol: {proto_name}\n")
            
            if proto == 1:
                icmp_type, code, checksum, data = self.icmp_packet(data)
                print(f"ICMP Type: {icmp_type} | Code: {code}")
                
            elif proto == 6:
                src_port, dest_port, sequence, acknowledgment, flag_urg, flag_ack, flag_psh, flag_rst, flag_syn, flag_fin, data = self.tcp_packet(data)
                print(f"TCP: {src_port} → {dest_port}")
                print(f"Flags: URG={flag_urg} ACK={flag_ack} PSH={flag_psh} RST={flag_rst} SYN={flag_syn} FIN={flag_fin}")
                
            elif proto == 17:
                src_port, dest_port, length, data = self.udp_packet(data)
                print(f"UDP: {src_port} → {dest_port} | Length: {length}")
            
            if data:
                print("Payload:")
                print(self.format_multi_line("\t", data))
    
    def start_sniffing(self):
        try:
            conn = socket.socket(socket.AF_INET, socket.SOCK_RAW, socket.IPPROTO_IP)
            
            hostname = socket.gethostname()
            host_ip = socket.gethostbyname(hostname)
            
            conn.bind((host_ip, 0))
            conn.setsockopt(socket.IPPROTO_IP, socket.IP_HDRINCL, 1)
            conn.ioctl(socket.SIO_RCVALL, socket.RCVALL_ON)
            
            print("=" * 80)
            print("🔍 NETWORK PACKET ANALYZER - EDUCATIONAL PURPOSE")
            print("=" * 80)
            print("\n⚠️  DISCLAIMER:")
            print("This tool is for EDUCATIONAL USE ONLY")
            print("Only use on networks you OWN or have EXPLICIT PERMISSION")
            print("Unauthorized use is ILLEGAL and UNETHICAL")
            print("=" * 80)
            
            confirm = input("\nDo you have permission to analyze this network? (yes/no): ")
            if confirm.lower() != 'yes':
                print("Exiting...")
                return
            
            print(f"\n✅ Sniffing started on {host_ip}. Press Ctrl+C to stop.")
            print("-" * 80)
            
            while True:
                raw_data, addr = conn.recvfrom(65536)
                self.analyze_packet(raw_data)
                
        except KeyboardInterrupt:
            print("\n\n🛑 Stopping packet analyzer...")
            self.show_stats()
            
        except PermissionError:
            print("\n❌ Permission denied! Run as administrator/root.")
            
        except Exception as e:
            print(f"\n❌ Error: {e}")
            
        finally:
            if 'conn' in locals():
                try:
                    conn.ioctl(socket.SIO_RCVALL, socket.RCVALL_OFF)
                    conn.close()
                except:
                    pass
    
    def show_stats(self):
        print("\n" + "=" * 80)
        print("📊 SESSION STATISTICS")
        print("=" * 80)
        print(f"Total packets captured: {self.packet_count}")
        
        print("\n📈 Protocol Distribution:")
        for protocol, count in self.protocol_stats.most_common():
            percentage = (count / self.packet_count) * 100
            print(f"  {protocol}: {count} ({percentage:.1f}%)")
        
        print("\n🌐 Top 5 IP Addresses:")
        for ip, count in self.ip_stats.most_common(5):
            print(f"  {ip}: {count} packets")
        
        print(f"\n📝 Log saved to: {self.log_file}")

def main():
    print("=" * 80)
    print("🔍 NETWORK PACKET ANALYZER - EDUCATIONAL PURPOSE")
    print("=" * 80)
    
    analyzer = PacketAnalyzer()
    
    while True:
        print("\nOptions:")
        print("1. Start Packet Sniffing")
        print("2. View Statistics")
        print("3. View Log File")
        print("4. Clear Log File")
        print("5. Exit")
        
        choice = input("\nEnter choice (1-5): ").strip()
        
        if choice == '1':
            analyzer.start_sniffing()
            
        elif choice == '2':
            if analyzer.packet_count > 0:
                analyzer.show_stats()
            else:
                print("No packets captured yet. Start sniffing first.")
                
        elif choice == '3':
            filename = input("Enter log filename (default: packet_log.txt): ") or "packet_log.txt"
            if os.path.exists(filename):
                with open(filename, 'r', encoding='utf-8') as f:
                    print("\n" + "=" * 80)
                    print("📄 LOG FILE CONTENTS")
                    print("=" * 80)
                    print(f.read())
            else:
                print("❌ Log file not found!")
                
        elif choice == '4':
            filename = input("Enter log filename (default: packet_log.txt): ") or "packet_log.txt"
            if os.path.exists(filename):
                confirm = input("Are you sure you want to clear the log? (yes/no): ")
                if confirm.lower() == 'yes':
                    open(filename, 'w').close()
                    print("✅ Log cleared!")
            else:
                print("❌ Log file not found!")
                
        elif choice == '5':
            print("\n👋 Goodbye! Remember: Use network tools responsibly!")
            break
            
        else:
            print("❌ Invalid choice!")

if __name__ == "__main__":
    main()