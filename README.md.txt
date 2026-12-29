
FileWatch — File Integrity Monitor



Overview

FileWatch is a beginner-friendly Python project that calculates SHA-256 hashes for files in a local test folder. It demonstrates how cryptographic hashing can help identify changes in file contents.

Features

• Calculates SHA-256 hashes using Python's hashlib module.

• Reads files in 4096-byte chunks.

• Handles missing folders and file-reading errors.

• Demonstrates how a small content change produces a different hash.

• Uses only Python's standard library.

Requirements

• Python 3

• No additional packages required.

How to Run

• Create a folder named test_folder.

• Add several test files.

• Run python filewatch.py.

• Change one character in a file and run the script again.

• Compare the hashes before and after the change.

Security and Ethical Use

Scanning or attacking systems you do not own or do not have explicit permission to test may be illegal. This tool is intended only to monitor files in your own test folder or other locations you are explicitly authorized to monitor.

Limitations

This version calculates and displays hashes but does not save a baseline or automatically alert on changes. A different hash does not necessarily mean a file is malicious; it only indicates that its contents differ.

Learning Outcomes

• Understanding cryptographic hashes and file integrity.

• Reading files in binary mode.

• Using Python's hashlib module.

• Handling file-reading errors.

• Practicing basic defensive cybersecurity concepts.