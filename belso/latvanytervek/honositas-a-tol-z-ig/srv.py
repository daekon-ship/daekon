import subprocess, time, socket, atexit
def start():
    try:
        socket.create_connection(("127.0.0.1",8765),timeout=.5).close(); return
    except OSError: pass
    p=subprocess.Popen(["python3","-m","http.server","8765"],cwd="/home/claude/daekon/public",stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    atexit.register(p.terminate)
    for _ in range(50):
        try: socket.create_connection(("127.0.0.1",8765),timeout=.3).close(); return
        except OSError: time.sleep(.1)
