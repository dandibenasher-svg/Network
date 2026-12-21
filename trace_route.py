from scapy.all import *
import sys
import time

count=1
server_ip = sys.argv
packet2 = IP(dst=server_ip[1])/ICMP()
ans2 = sr1(packet2,timeout=3, verbose=0)
google_ip = ans2[IP].src

while True:
    packet1 = IP(ttl=count, dst=server_ip[1]) / ICMP()
    start = time.time()
    ans = sr1(packet1, timeout=3, verbose=0)
    end = time.time()

    if ans is None:
        print("*")
    else:
        print("the ip of router ", count, " is ", str(ans[IP].src), " and it took ", end - start," seconds to get there")
        if ans[IP].src == google_ip:
            break
    count = count + 1
print("destination reached: ",str(ans[IP].src))
