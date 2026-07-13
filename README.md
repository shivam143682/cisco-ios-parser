# Cisco IOS Configuration Parser

This Python application parses a Cisco IOS configuration file to extract key network device details, including hostname, interface information (names, descriptions, IP addresses), and VLANs. The extracted data is then structured into a JSON format.

## Features

-   **Hostname Extraction**: Identifies and extracts the device hostname.
-   **Interface Details**: Parses interface names, descriptions, IP addresses, and subnet masks.
-   **VLAN Information**: Extracts VLAN IDs and their corresponding names.
-   **Structured JSON Output**: Presents all extracted data in a clean, readable JSON format.
-   **Robust Parsing**: Utilizes regular expressions for accurate data extraction.
-   **Logging**: Implements Python's `logging` module for operational insights and debugging.
-   **Exception Handling**: Gracefully handles file-related errors.
-   **Type Hinting**: Enhances code readability and maintainability with type annotations.

## Folder Structure

The project is organized into the following directory structure:

```
cisco-ios-parser/
├── data/
│   ├── sample_ios.conf
│   └── config_output.json
├── logs/
│   └── parser.log
├── src/
│   └── parser.py
└── README.md
```

-   `data/`: Contains sample input configuration files (`.conf`) and the generated JSON output (`.json`).
-   `logs/`: Stores application logs generated during parsing.
-   `src/`: Contains the main Python script (`parser.py`) for parsing the configuration.
-   `README.md`: This file, providing an overview and instructions.

## Getting Started

### Prerequisites

-   Python 3.x installed on your system.

### Installation

No special installation is required beyond having Python 3.x. Simply clone this repository or download the files.

### Usage

1.  **Place your Cisco IOS configuration file** in the `data/` directory. For demonstration, `sample_ios.conf` is already provided.

2.  **Run the parser script** from the root of the `cisco-ios-parser` directory:

    ```bash
    python3 src/parser.py data/sample_ios.conf
    ```

    Replace `data/sample_ios.conf` with the path to your configuration file if it's different.

3.  **View the output**: The parsed JSON output will be saved to `data/config_output.json`, and detailed logs will be available in `logs/parser.log`.

## Example

Given `data/sample_ios.conf`:

```cisco
hostname Core-Switch-01
!
interface GigabitEthernet0/1
 description Uplink to Firewall
 ip address 192.168.1.1 255.255.255.252
!
interface Vlan10
 description Marketing VLAN
 ip address 10.0.10.254 255.255.255.0
!
vlan 10
 name Marketing
!
end
```

The `data/config_output.json` will contain:

```json
{
    "hostname": "Core-Switch-01",
    "interfaces": [
        {
            "name": "GigabitEthernet0/1",
            "description": "Uplink to Firewall",
            "ip_address": "192.168.1.1",
            "subnet_mask": "255.255.255.252"
        },
        {
            "name": "Vlan10",
            "description": "Marketing VLAN",
            "ip_address": "10.0.10.254",
            "subnet_mask": "255.255.255.0"
        }
    ],
    "vlans": [
        {
            "id": "10",
            "name": "Marketing"
        }
    ]
}
```

## Logging

All parsing activities, including information messages, warnings, and errors, are logged to `logs/parser.log`. This file is useful for debugging and monitoring the parsing process.

## Contributing

Feel free to fork the repository, make improvements, and submit pull requests. For major changes, please open an issue first to discuss what you would like to change.

## License

This project is open-source and available under the MIT License. See the LICENSE file for more details. (Note: A LICENSE file is not included in this example, but would typically be present in a real project.)
