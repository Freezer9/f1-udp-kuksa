# F1 UDP to VSS Kuksa Converter

This repository provides a converter/parser for Automotive Grade Linux (AGL) that translates F1 UDP data to VSS format for Kuksa.

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/f1-udp-can.git
cd f1-udp-can
```

### 2. Set Up a Virtual Environment (Optional but Recommended)

```bash
python -m venv venv
source venv/bin/activate  # On Windows use `venv\Scripts\activate`
pip install --upgrade pip
```

### 3. Install Requirements

```bash
pip install -r requirements.txt
```

### 4. Run the Converter

To start converting F1 UDP data to Kuksa VSS:

```bash
python main.py
```

### 5. Test the Connection

To test the Kuksa connection:

```bash
python test.py
```

## License

See [LICENSE](LICENSE) for details.
