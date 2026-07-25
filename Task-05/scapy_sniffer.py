from scapy.all import sniff, IP, TCP, UDP, ICMP
import datetime
import os

class ScapySniffer:
    def __init__(self):
        self.packet_count = 0
        self.log_file = "scapy_log.txt"
        
    def packet_handler(self, packet):
        self.packet_count += 1
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        print(f"\n[{timestamp}] Packet #{self.packet_count}")
        
        if IP in packet:
            src_ip = packet[IP].src
            dst_ip = packet[IP].dst
            proto = packet[IP].proto
            
            proto_name = {1: "ICMP", 6: "TCP", 17: "UDP"}.get(proto, f"OTHER({proto})")
            
            print(f"  IP: {src_ip} -> {dst_ip} | {proto_name}")
            
            with open(self.log_file, 'a', encoding='utf-8') as f:
                f.write(f"[{timestamp}] {src_ip} -> {dst_ip} | {proto_name}\n")
            
            if TCP in packet:
                print(f"  TCP Port: {packet[TCP].sport} -> {packet[TCP].dport}")
            elif UDP in packet:
                print(f"  UDP Port: {packet[UDP].sport} -> {packet[UDP].dport}")
    
    def start(self):
        print("=" * 60)
        print("SCAPY PACKET SNIFFER")
        print("=" * 60)
        print("\n⚠️  EDUCATIONAL USE ONLY")
        
        confirm = input("\nContinue? (yes/no): ")
        if confirm.lower() != 'yes':
            return
        
        print("\n✅ Sniffing started. Press Ctrl+C to stop.")
        print("-" * 60)
        
        try:
            sniff(prn=self.packet_handler, store=0)
        except KeyboardInterrupt:
            print(f"\n\n📊 Total packets captured: {self.packet_count}")
            print(f"📝 Log saved to: {self.log_file}")
        except Exception as e:
            print(f"❌ Error: {e}")
            
def main():
    sniffer = ScapySniffer()
    
    while True:
        print("\n" + "=" * 60)
        print("OPTIONS")
        print("=" * 60)
        print("1. Start Sniffing")
        print("2. View Log")
        print("3. Clear Log")
        print("4. Exit")
        
        choice = input("\nChoice: ").strip()
        
        if choice == '1':
            sniffer.start()
        elif choice == '2':
            if os.path.exists(sniffer.log_file):
                with open(sniffer.log_file, 'r', encoding='utf-8') as f:
                    print("\n" + "=" * 60)
                    print("LOG FILE CONTENTS")
                    print("=" * 60)
                    print(f.read())
            else:
                print("No log file yet. Start sniffing first.")
        elif choice == '3':
            if os.path.exists(sniffer.log_file):
                confirm = input("Clear log? (yes/no): ")
                if confirm.lower() == 'yes':
                    open(sniffer.log_file, 'w').close()
                    print("Log cleared!")
            else:
                print("No log file to clear.")
        elif choice == '4':
            print("\nGoodbye! Remember: Use network tools responsibly!")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()