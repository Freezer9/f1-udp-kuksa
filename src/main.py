import asyncio
import logging
from lib.processor import F1DataProcessor


def main():
    with open("certificates/jwt/actuate-provide-all.token", "r") as f:
        token_str = f.read().strip()
    root_cert_path = "certificates/CA.pem"

    processor = F1DataProcessor(
        host="192.168.1.10",
        enable_kuksa=True,
        kuksa_host="127.0.0.1",
        kuksa_port=55555,
        token=token_str,
        root_certificates=root_cert_path
    )

    try:
        print("Starting F1 WebSocket Server...")
        asyncio.run(processor.start())
    except KeyboardInterrupt:
        print("\nStopping F1 WebSocket Server...")


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    main()
