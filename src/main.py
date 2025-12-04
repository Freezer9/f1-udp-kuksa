import asyncio
import logging
from lib.processor import F1DataProcessor
from lib.can_processor import F1CANProcessor


def main():
    print("Select mode:")
    print("1. KUKSA")
    print("2. CAN (Raspberry Pi)")
    choice = input("Enter 1 or 2: ").strip()

    if choice == "1":
        with open("certificates/jwt/actuate-provide-all.token", "r") as f:
            token_str = f.read().strip()
        root_cert_path = "certificates/CA.pem"

        processor = F1DataProcessor(
            port=20777,
            enable_kuksa=True,
            kuksa_host="127.0.0.1",
            kuksa_port=55555,
            token=token_str,
            root_certificates=root_cert_path
        )

        try:
            print("Starting F1 WebSocket Server (KUKSA mode)...")
            asyncio.run(processor.start())
        except KeyboardInterrupt:
            print("\nStopping F1 WebSocket Server...")

    elif choice == "2":
        processor = F1CANProcessor(
            raspi_ip="192.168.1.2",
            raspi_port=5005,
        )
        try:
            print("Starting F1 UDP to CAN (Raspberry Pi) mode...")
            processor.udp_thread()
        except KeyboardInterrupt:
            print("\nStopping F1 UDP to CAN...")

    else:
        print("Invalid choice. Exiting.")


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    main()
