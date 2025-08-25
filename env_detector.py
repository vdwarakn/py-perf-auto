import os
import subprocess

class EnvRuntimeDetector:
    @staticmethod
    def detect():
        if os.path.exists("/.dockerenv"):
            return "container"
        try:
            with open("/proc/1/cgroup", "r") as f:
                content = f.read()
                if any(word in content for word in ["docker", "containerd", "kubepods"]):
                    return "container"
        except FileNotFoundError:
            pass

        try:
            result = subprocess.run(
                ["systemd-detect-virt", "--vm"], stdout=subprocess.PIPE,
                stderr=subprocess.DEVNULL, text=True)
            if result.returncode == 0:
                return "vm"
        except FileNotFoundError:
            pass

        try:
            with open("/sys/class/dmi/id/product_name", "r") as f:
                product_name = f.read().lower()
                vm_indicators = ["kvm", "virtualbox", "vmware", "hyper-v", "qemu"]
                if any(vm in product_name for vm in vm_indicators):
                    return "vm"
        except FileNotFoundError:
            pass

        return "baremetal"
