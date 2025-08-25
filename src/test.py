import asyncio
import logging
from datetime import datetime
from kuksa_client.grpc import VSSClient, Datapoint
from constant.vss_path import VSSPath
from pathlib import Path


async def test_data():
    with open("certificates/jwt/actuate-provide-all.token", "r") as f:
        token_str = f.read().strip()

    try:
        client = VSSClient(
            host="127.0.0.1",
            port=55555,
            token=token_str,
            root_certificates=Path("certificates/CA.pem"),
        )
        client.connect()
        print("✓ Connected to KUKSA DataBroker")

        client.set_current_values({
            VSSPath.VEHICLE_FUEL_LEVEL: Datapoint(
                value=40,
                timestamp=datetime.now()
            )
        }
        )

        client.set_current_values({
            VSSPath.VEHICLE_SPEED: Datapoint(
                value=120,
                timestamp=datetime.now()
            )
        })

        response = client.get_current_values([VSSPath.VEHICLE_FUEL_LEVEL])

        print(f"Response: {response}")

        client.disconnect()

    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(test_data())
