import subprocess


def ping_host(host: str):
    cmd = f"ping -c 1 {host}"
    output = subprocess.getoutput(cmd)
    return output, cmd
