import subprocess
import shlex
from pathlib import Path


class AdbTool:
    def __init__(self, adb_path):
        self.adb_path = str(adb_path)
        self._active_procs = set()

    def run(self, args, serial=None, timeout=30):
        cmd = [self.adb_path]
        if serial:
            cmd += ["-s", serial]
        cmd += [str(a) for a in (args if isinstance(args, list) else shlex.split(args))]
        try:
            proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
            self._active_procs.add(proc)
            try:
                out, err = proc.communicate(timeout=timeout)
            finally:
                self._active_procs.discard(proc)
            return proc.returncode, out or "", err or ""
        except FileNotFoundError:
            return -1, "", f"No se encontró {self.adb_path}"
        except subprocess.TimeoutExpired:
            proc.kill()
            self._active_procs.discard(proc)
            return -1, "", "Tiempo de espera agotado"

    def kill_all(self):
        for proc in list(self._active_procs):
            try:
                proc.kill()
            except Exception:
                pass
        self._active_procs.clear()

    def _devices(self):
        rc, out, err = self.run(["devices"])
        devices = []
        lines = out.splitlines()
        for line in lines[1:]:
            line = line.strip()
            if not line:
                continue
            parts = line.split("\t")
            if len(parts) >= 2:
                devices.append((parts[0], parts[1]))
        return devices

    def devices(self):
        return self._devices()

    def install(self, apk_path, serial=None, replace=True):
        flags = ["-r"] if replace else []
        return self.run(["install", *flags, str(apk_path)], serial=serial)

    def uninstall(self, package, serial=None, keep_data=False):
        flags = ["-k"] if keep_data else []
        return self.run(["uninstall", *flags, package], serial=serial)

    def shell(self, command, serial=None):
        return self.run(["shell", str(command)], serial=serial)

    def push(self, local, remote, serial=None):
        return self.run(["push", str(local), str(remote)], serial=serial)

    def pull(self, remote, local, serial=None):
        return self.run(["pull", str(remote), str(local)], serial=serial)

    def reboot(self, serial=None, mode=None):
        args = ["reboot"]
        if mode in ("recovery", "bootloader"):
            args.append(mode)
        return self.run(args, serial=serial)

    def screencap(self, serial=None, save_path=None):
        rc, out, err = self.run(["shell", "screencap", "-p"], serial=serial)
        if rc == 0 and save_path:
            data = out.replace("\r\n", "\n").encode()
            Path(save_path).parent.mkdir(parents=True, exist_ok=True)
            Path(save_path).write_bytes(data)
        return rc, out, err

    def packages(self, serial=None):
        rc, out, err = self.run(["shell", "pm", "list", "packages"], serial=serial)
        pkgs = []
        for line in out.splitlines():
            line = line.strip()
            if line.startswith("package:"):
                pkgs.append(line[len("package:"):])
        return pkgs

    def connect(self, host, port=5555):
        return self.run(["connect", f"{host}:{port}"])

    def disconnect(self, host=None):
        args = ["disconnect"]
        if host:
            args.append(host)
        return self.run(args)

    def logcat(self, serial=None, tail=0):
        cmd = ["logcat"]
        if tail and tail > 0:
            cmd += ["-t", str(tail)]
        return self.run(cmd, serial=serial)