import network, socket
from time import sleep

wlan = network.WLAN(network.STA_IF)
wlan.active(True)
wlan.connect("YOUR_WIFI_NAME", "YOUR_PASSWORD")
while not wlan.isconnected():
    sleep(1)

server = socket.socket()
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind(("0.0.0.0", 80))
server.listen(1)
print("Open http://" + wlan.ipconfig("addr4")[0])

PAGE = b"""HTTP/1.0 200 OK\r
Content-Type: text/html\r
\r
<h2>Admin Login</h2>
<form method="POST">
<input name="user" placeholder="Username">
<input name="pass" type="password" placeholder="Password">
<button>Log in</button>
</form>"""

while True:
    client, addr = server.accept()
    try:
        client.settimeout(5)
        request = client.readline()
        length = 0
        while True:
            line = client.readline()
            if not line or line == b"\r\n":
                break
            if line.lower().startswith(b"content-length:"):
                length = int(line.split(b":")[1])
        if request.startswith(b"POST"):
            data = client.read(min(length, 200))
            entry = "{} tried: {}".format(addr[0], data.decode())
            print(entry)
            with open("log.txt", "a") as f:
                f.write(entry + "\n")
        client.write(PAGE)
    except OSError as e:
        print("Error:", e)
    finally:
        client.close()
