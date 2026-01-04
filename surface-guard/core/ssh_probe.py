
import socket

def probe_ssh(host):
    s = socket.socket()
    s.settimeout(2)
    try:
        s.connect((host,22))
        return {"banner": s.recv(200).decode(errors="ignore")}
    except:
        return {"banner": None}
    finally:
        s.close()
