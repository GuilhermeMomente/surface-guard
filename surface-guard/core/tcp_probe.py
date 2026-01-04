
import socket
PORTS = [80,443,22]

def probe_tcp(host):
    res = {}
    for p in PORTS:
        s = socket.socket()
        s.settimeout(1)
        try:
            s.connect((host,p))
            res[p] = "open"
        except:
            res[p] = "closed"
        finally:
            s.close()
    return res
