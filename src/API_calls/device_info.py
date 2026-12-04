from tinytuya import OutletDevice

class Device:
    def __init__(self, dev_id, address, local_key, version) -> None:
        self.device = OutletDevice(
                        dev_id=dev_id,
                        address=address,
                        local_key=local_key,
                        version=version
        )

    def get_device_info(self):
        return self.device.status()

    def __str__(self):
        return f'{self.device.status()}'

def main():
    ...

if __name__ == '__main__':
    main()
