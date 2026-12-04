from tinytuya import OutletDevice
from dotenv import load_dotenv
from os import getenv

load_dotenv()

smart_plug_3d_printer = OutletDevice(
    dev_id=getenv('DEV_ID'),
    address=getenv('ADDRESS'),
    local_key=getenv('LOCAL_KEY'),
    version=3.5
)

data = smart_plug_3d_printer.status()
print('set_status() result %r' % data)
