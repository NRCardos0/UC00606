# port-list-validator

Pair exercise from the cybersecurity course at ATEC (UC00606), by Nuno Cardoso and Simão Azevedo.

A small Python script that asks for a comma-separated list of network ports, rejects anything that is not a number or a comma, and points out the ports that are not HTTP (80), HTTPS (443) or SSH (22).

## How to use

```bash
python ex1.py
```

With the input `80,443,8080,22`, it accepts the list and reports `8080` as unusual. The messages are in Portuguese.
