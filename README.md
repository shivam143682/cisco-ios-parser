# Cisco IOS Configuration Parser

This is a small Python script I wrote to pull the useful bits out of a
Cisco IOS config file — hostname, interfaces (with their descriptions
and IP addressing), and VLANs — and turn all of that into a proper
JSON file instead of a wall of `show run` text.

I built this mainly to save myself from manually copy-pasting config
details into spreadsheets whenever I needed a quick inventory of a
device. Once it's JSON, it's easy to feed into whatever else you're
using — a CMDB, a script, a report, doesn't matter.

## What it does

- **Pulls the hostname** straight off the `hostname` line.
- **Walks every interface block** and grabs the name, description (if
  one's configured), and the IP address/subnet mask (if the interface
  has one).
- **Grabs VLAN definitions** too — VLAN ID and the name that goes with
  it — since those are usually just as important as the interface data
  when you're documenting a switch.
- **Writes everything out as JSON** so it's actually usable elsewhere.
- **Logs what it's doing** using Python's built-in `logging` module,
  so if a config doesn't parse the way you expect, you've got
  something to look at besides a blank stare.
- **Doesn't fall over on bad input** — if the file doesn't exist or
  something else goes wrong while reading it, it fails with a clear
  error message instead of a raw traceback.
- **Type hints throughout**, mostly so future-me (or anyone else
  poking at this) can tell what each function expects and returns
  without having to read the whole implementation.

Regex does the heavy lifting for extraction — Cisco configs are
predictable enough in structure that a handful of patterns cover the
common cases without needing a full parsing library.

## Folder structure

```
cisco-ios-parser/
├── data/
│   ├── sample_ios.conf      # example input config to try things out on
│   └── config_output.json   # generated after you run the parser
├── logs/
│   └── parser.log           # created automatically on first run
├── src/
│   └── parser.py            # the actual script
└── README.md
```

I split things this way so it's obvious at a glance what's input,
what's output, and what's log noise — you can wipe out `data/` or
`logs/` at any time without touching the code.

## Getting started

### What you need

Just Python 3.x. Nothing from `pip` is required — everything used
here (`re`, `json`, `logging`, `argparse`, `pathlib`, etc.) ships with
the standard library.

### Running it

From the root of the project:

```bash
python3 src/parser.py data/sample_ios.conf
```

Swap `data/sample_ios.conf` for the path to whatever config you
actually want to parse. The script doesn't care where the file lives
as long as you point it there.

### What you'll get

- The parsed data lands in `data/config_output.json`.
- A running log of what happened (info messages, warnings if
  something looked off, errors if a file couldn't be read) goes to
  `logs/parser.log`.

## Example

Given this as `data/sample_ios.conf`:

```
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

`data/config_output.json` comes out looking like this:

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

Nothing fancy — just the hostname up top, an `interfaces` list, and a
separate `vlans` list, since those two things live in different parts
of a real config and it felt cleaner to keep them apart in the output
too.

## About the logging

Every run writes to `logs/parser.log` rather than just printing to the
console, since I wanted a record I could go back and check later if a
config didn't parse the way I expected. It logs the normal stuff
(file opened, hostname found, X interfaces parsed, X VLANs parsed) as
well as anything that goes sideways — a missing file, an interface
block that didn't have the fields expected, that kind of thing.

## Things I'd still like to add

- Sub-interface and trunk/VLAN-tagging support
- Handling for `ip address ... secondary`
- A `--format` flag so you're not locked into JSON if you'd rather have
  CSV or YAML
- Some actual unit tests instead of just running it against sample
  configs and eyeballing the output

