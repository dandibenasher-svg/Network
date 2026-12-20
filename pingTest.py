from scapy.all import *
import sys

server_ip = sys.argv
packet1 = IP(dst=server_ip[1]) / ICMP(id=(1,int(sys.argv[2])))
ans, unans = sr(packet1,timeout=3, verbose=0)
print("Sending " ,sys.argv[2], " packets to", server_ip[1],". Received", len(ans), "reply packets.")

