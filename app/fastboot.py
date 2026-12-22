import subprocess
import shlex


COMMON_PARTITIONS = [
    "boot", "recovery", "dtbo", "vbmeta", "vbmeta_system", "vbmeta_vendor",
    "system", "vendor", "product", "system_ext", "odm", "userdata",
    "cache", "metadata", "super", "logo", "dtb", "kernel", "ramdisk"
]


class FastbootTool:
    def __init__(self, fastboot_path):
        self.fastboot_path = str(fastboot_path)
        self._active_procs = set()

    def run(self, args, serial=None, timeout=120):
        cmd = [self.fastboot_path]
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
            return -1, "", f"No se encontró {self.fastboot_path}"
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

    def devices(self):
        rc, out, err = self.run(["devices"])
        devs = []
        for line in out.splitlines():
            line = line.strip()
            if not line or line.startswith("List of devices"):
                continue
            parts = line.split()
            if parts:
                devs.append(parts[0])
        return devs

    def flash(self, partition, file_path, serial=None):
        return self.run(["flash", partition, str(file_path)], serial=serial)

    def erase(self, partition, serial=None):
        return self.run(["erase", partition], serial=serial)

    def getvar(self, variable, serial=None):
        return self.run(["getvar", variable], serial=serial)

    def unlock(self, serial=None):
        return self.run(["flashing", "unlock"], serial=serial)

    def lock(self, serial=None):
        return self.run(["flashing", "lock"], serial=serial)

    def unlock_critical(self, serial=None):
        return self.run(["flashing", "unlock_critical"], serial=serial)

    def lock_critical(self, serial=None):
        return self.run(["flashing", "lock_critical"], serial=serial)

    def get_unlock_ability(self, serial=None):
        return self.run(["flashing", "get_unlock_ability"], serial=serial)

    def reboot(self, serial=None, mode=None):
        args = ["reboot"]
        if mode in ("bootloader", "emergency"):
            args.append(mode)
        return self.run(args, serial=serial)

    def reboot_bootloader(self, serial=None):
        return self.run(["reboot-bootloader"], serial=serial)

    def boot(self, kernel_path, serial=None):
        return self.run(["boot", str(kernel_path)], serial=serial)

    def flash_all(self, serial=None):
        return self.run(["flashall"], serial=serial)

    def update(self, zip_path, serial=None):
        return self.run(["update", str(zip_path)], serial=serial)