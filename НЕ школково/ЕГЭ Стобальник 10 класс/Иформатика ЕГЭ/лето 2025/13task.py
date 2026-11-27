from ipaddress import *

for x in range(0, 256):
    net = ip_network('128.0.'+str(x)+'.5/255.255.240.0', 0)
    for ad in net:
        ad2 = bin(int(ad))[2:].zfill(32)
        if ad2[:16].count('1') > ad2[16:].count('1'):
            break
    else:

        print(x)