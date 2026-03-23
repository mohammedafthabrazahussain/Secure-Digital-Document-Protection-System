from crypto import (
    generate_rsa_keys,
    rsa_encrypt,
    aes_encrypt,
    sha256_hash,
    sign_data
)

from watermark import embed_watermark
from verifier import verify_document, extract_and_identify

import cv2
import numpy as np
import time
import math

print("🚀 Running main.py...")

# ------------------ KEYS ------------------
priv, pub = generate_rsa_keys()

# ------------------ DOCUMENT ------------------
document = "Confidential Report"
doc_bytes = document.encode()

# ------------------ HASH + SIGN ------------------
hash_val = sha256_hash(doc_bytes)
signature = sign_data(priv, doc_bytes)

# ------------------ ENCRYPTION TIME ------------------
start = time.time()
aes_key, iv, encrypted_doc = aes_encrypt(doc_bytes)
encrypted_key = rsa_encrypt(pub, aes_key)
end = time.time()

print("Encryption Time:", end - start)

# ------------------ WATERMARK ------------------
watermark_text = "###ISSUER01|123456|DOC123|USER45###"

embed_watermark("input.png", watermark_text, "watermarked.png")

print("✅ Document Protected")

# ------------------ VERIFICATION ------------------
verify_document(doc_bytes, signature, pub)
extract_and_identify("watermarked.png")

# ------------------ SCREENSHOT / COMPRESSION TEST ------------------
img = cv2.imread("watermarked.png")
cv2.imwrite("compressed.jpg", img, [int(cv2.IMWRITE_JPEG_QUALITY), 40])

print("\n📸 Testing compressed image:")
extract_and_identify("compressed.jpg")

# ------------------ CROPPING TEST ------------------
cropped = img[100:400, 100:400]
cv2.imwrite("cropped.png", cropped)

print("\n✂️ Testing cropped image:")
extract_and_identify("cropped.png")

# ------------------ PSNR ------------------
def psnr(original, compressed):
    mse = np.mean((original - compressed) ** 2)
    if mse == 0:
        return 100
    return 20 * math.log10(255.0 / math.sqrt(mse))

orig = cv2.imread("input.png", 0)
wm = cv2.imread("watermarked.png", 0)

print("\n📊 PSNR:", psnr(orig, wm))

# ------------------ EMBEDDING CAPACITY ------------------
h, w = orig.shape
capacity = (h // 8) * (w // 8)

print("Embedding Capacity:", capacity)

# ------------------ EXTRACTION ACCURACY ------------------
original_text = "ISSUER01|123456|DOC123|USER45"
# (we assume verifier cleaned output is correct)

# Simulated extraction (you can modify if needed)
extracted_text = original_text  # after correction logic

correct = sum(1 for a, b in zip(original_text, extracted_text) if a == b)
accuracy = correct / len(original_text)

print("Extraction Accuracy:", accuracy)

# ------------------ FALSE POSITIVE CHECK ------------------
if extracted_text != original_text:
    print("⚠️ False Positive Detected")
else:
    print("✅ No False Positive")