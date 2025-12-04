import asyncio
import logging
from kuksa_client.grpc import VSSClient
from constant.vss_path import VSSPath
from pathlib import Path


async def listen_to_signals():
    with open("certificates/jwt/actuate-provide-all.token", "r") as f:
        token_str = f.read().strip()

    client = VSSClient(
        host="127.0.0.1",
        port=55555,
        token=token_str,
        root_certificates=Path("certificates/CA.pem"),
    )
    client.connect()
    print("✓ Connected to KUKSA DataBroker")

    def on_change(path, value):
        print(f"[{path}] = {value.value}")

    client.subscribe_current_values(
        [VSSPath.VEHICLE_SPEED],
        callback=on_change
    )

    print("Listening for value changes. Press Ctrl+C to exit.")
    try:
        while True:
            await asyncio.sleep(1)
    except KeyboardInterrupt:
        print("\nDisconnecting from KUKSA DataBroker...")

        client.disconnect()
        print("Disconnected.")

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(listen_to_signals())
