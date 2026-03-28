Secure Digital Document Protection System:
A system to protect digital documents using encryption, watermarking, and tamper detection. It ensures documents are secure, authentic, and traceable if leaked.

Features:

Security (Cryptography):
AES encryption for protecting documents
RSA/ECC to secure encryption keys
Digital signature for authenticity
SHA-256 hashing for integrity

Watermarking:
Invisible watermark embedded into the document
Contains:
Document ID
Timestamp
Issuer ID

Verification:
Upload document to verify authenticity
Extract watermark data
Check digital signature
Detect tampering

Leak Detection:
Identify original receiver of leaked document
Generate a simple forensic report

How It Works:
Document is encrypted using AES
AES key is secured using RSA/ECC
Watermark is embedded into the document
Document is shared securely
On verification:
Watermark is extracted
Signature is verified
Tampering is detected

Tech Stack:
Python
OpenCV
NumPy
Cryptography libraries

Run the Project:
git clone https://github.com/your-username/secure-doc-protection.git
cd secure-doc-protection
pip install -r requirements.txt
python main.py

Evaluation Metrics:
PSNR (image quality)
Encryption time
Watermark extraction accuracy
Embedding capacity

Use Cases:
Academic certificates
Business documents
Secure file sharing

Author:
J Akhil Joy
Md Afthab Raza Hussain
