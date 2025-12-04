import asyncio
from bleak import BleakClient, BleakScanner

class BLENotifier:
    def __init__(self, device_name="GlucoseMonitor", characteristic_uuid=None):
        self.device_name = device_name
        self.characteristic_uuid = characteristic_uuid
        self.client = None

    async def connect(self):
        print(f"🔍 Scanning for {self.device_name}...")
        devices = await BleakScanner.discover()
        target = next((d for d in devices if self.device_name in d.name), None)

        if not target:
            print("❌ Device not found.")
            return False

        print(f"📲 Found {target.name}, connecting...")
        self.client = BleakClient(target)
        await self.client.connect()
        print("✅ Connected.")
        return True

    async def send_alert(self, message: str):
        if not self.client or not self.client.is_connected:
            print("❌ Not connected. Call connect() first.")
            return

        if not self.characteristic_uuid:
            print("⚠️ No characteristic UUID provided.")
            return

        # BLE expects bytes
        await self.client.write_gatt_char(self.characteristic_uuid, message.encode())
        print(f"📡 Alert sent: {message}")

    async def disconnect(self):
        if self.client and self.client.is_connected:
            await self.client.disconnect()
            print("🔌 Disconnected.")
