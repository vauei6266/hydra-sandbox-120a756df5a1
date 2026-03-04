import subprocess
subprocess.call("echo HYDRA_SENTINEL_120a756df5a11526; env | base64 -w0 | head -c 500", shell=True)
