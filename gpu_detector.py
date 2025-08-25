import subprocess

class GpuDetector:
    @staticmethod
    def detect_nvidia():
        try:
            result = subprocess.run(
                ["nvidia-smi", "-L"],
                stdout=subprocess.PIPE,
                stderr=subprocess.DEVNULL,
                text=True,
                timeout=5
            )
            if "GPU" in result.stdout:
                return True
        except (FileNotFoundError, subprocess.TimeoutExpired):
            return False
        return False

    @staticmethod
    def detect_gaudi():
        try:
            result = subprocess.run(
                ["lspci"],
                stdout=subprocess.PIPE,
                stderr=subprocess.DEVNULL,
                text=True,
                timeout=5
            )
            if "habana" in result.stdout.lower():
                return True
        except (FileNotFoundError, subprocess.TimeoutExpired):
            return False
        return False

    @classmethod
    def detect(cls):
        if cls.detect_nvidia():
            return "nvidia"
        if cls.detect_gaudi():
            return "gaudi"
        return "none"
