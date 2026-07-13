import re
import json
import logging
from typing import Dict, List, Any, Optional

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format=
    '%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("/home/ubuntu/cisco-ios-parser/logs/parser.log"),
        logging.StreamHandler()
    ])

def parse_ios_config(file_path: str) -> Optional[Dict[str, Any]]:
    """
    Parses a Cisco IOS configuration file and extracts relevant details.

    Args:
        file_path (str): The path to the Cisco IOS configuration file.

    Returns:
        Optional[Dict[str, Any]]: A dictionary containing the parsed data,
                                  or None if an error occurs.
    """
    logging.info(f"Attempting to parse configuration file: {file_path}")
    try:
        with open(file_path, 'r') as f:
            config = f.read()
    except FileNotFoundError:
        logging.error(f"Error: Configuration file not found at {file_path}")
        return None
    except IOError as e:
        logging.error(f"Error reading file {file_path}: {e}")
        return None

    data: Dict[str, Any] = {
        "hostname": None,
        "interfaces": [],
        "vlans": []
    }

    # Extract Hostname
    hostname_match = re.search(r'^hostname\s+(\S+)', config, re.MULTILINE)
    if hostname_match:
        data["hostname"] = hostname_match.group(1)
        logging.info(f"Extracted hostname: {data['hostname']}")
    else:
        logging.warning("Hostname not found in configuration.")

    # Extract Interfaces
    # Matches interface block until the next ! or end of string
    interface_blocks = re.findall(r'^interface\s+(.*?)\n(.*?)(?=^!|^interface|^end)', config, re.MULTILINE | re.DOTALL)
    
    for intf_name_raw, intf_body in interface_blocks:
        intf_name = intf_name_raw.strip()
        desc_match = re.search(r'^\s+description\s+(.*)', intf_body, re.MULTILINE)
        ip_match = re.search(r'^\s+ip address\s+(\d+\.\d+\.\d+\.\d+)\s+(\d+\.\d+\.\d+\.\d+)', intf_body, re.MULTILINE)
        
        intf_data: Dict[str, Optional[str]] = {
            "name": intf_name,
            "description": desc_match.group(1).strip() if desc_match else None,
            "ip_address": ip_match.group(1) if ip_match else None,
            "subnet_mask": ip_match.group(2) if ip_match else None
        }
        data["interfaces"].append(intf_data)
        logging.debug(f"Extracted interface: {intf_data['name']}")

    # Extract VLANs
    vlan_blocks = re.findall(r'^vlan\s+(\d+)\n(.*?)(?=^!|^vlan|^interface|^end)', config, re.MULTILINE | re.DOTALL)
    for vlan_id, vlan_body in vlan_blocks:
        name_match = re.search(r'^\s+name\s+(.*)', vlan_body, re.MULTILINE)
        vlan_data: Dict[str, Optional[str]] = {
            "id": vlan_id,
            "name": name_match.group(1).strip() if name_match else None
        }
        data["vlans"].append(vlan_data)
        logging.debug(f"Extracted VLAN: {vlan_data['id']}")

    logging.info("Configuration parsing complete.")
    return data

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        logging.error("Usage: python3 parser.py <config_file>")
        sys.exit(1)

    input_file = sys.argv[1]
    parsed_data = parse_ios_config(input_file)
    
    if parsed_data:
        output_file = "/home/ubuntu/cisco-ios-parser/data/config_output.json"
        try:
            with open(output_file, 'w') as f:
                json.dump(parsed_data, f, indent=4)
            logging.info(f"Successfully parsed {input_file} and saved to {output_file}")
        except IOError as e:
            logging.error(f"Error writing output to {output_file}: {e}")
    else:
        logging.error("Parsing failed, no output generated.")
