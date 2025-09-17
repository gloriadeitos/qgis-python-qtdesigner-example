import os
import ctypes
import struct


class LicenseChecker:
    def __init__(self):
        self.info1 = ""
        self.info2 = ""
        self.info3 = ""
        self.info4 = ""

    def check_license(self):
        if not self.read_license_file():
            return False

        information2 = self.get_info2()
        information4 = self.get_info4()

        return self.info2 == information2 and self.info4 == information4

    def read_license_file(self):
        license_file_name = os.path.join(
            os.environ['SystemRoot'], "System32", "Engefoto_License.dat")

        if not os.path.exists(license_file_name):
            return False

        with open(license_file_name, "r", encoding="ascii") as file:
            # file_key = file.read().strip()[:-2]
            file_key = file.read().strip()

        password = "#EngefotoLicenseFile#"
        file_key = self.encrypt_decrypt_string(file_key, password)

        parts = file_key.split(',')
        if len(parts) != 4:
            return False

        self.info1, self.info2, self.info3, self.info4 = parts
        return True

    def encrypt_decrypt_string(self, input_str, password):
        output_bytes = bytearray()
        pwd_bytes = password.encode('ascii')
        pwd_len = len(pwd_bytes)

        for i, byte in enumerate(input_str.encode('ascii')):
            output_bytes.append(byte ^ pwd_bytes[i % pwd_len])

        return output_bytes.decode('ascii')

    def get_info2(self):
        return os.environ['COMPUTERNAME']

    def get_info4(self):
        serial_number = ctypes.c_uint()
        ctypes.windll.kernel32.GetVolumeInformationW("C:\\", None, 0,
                                                     ctypes.byref(serial_number), None, None, None, 0)
        return f"{serial_number.value:X}"
