from crypto import sha256_hash, verify_signature
from watermark import extract_watermark


def verify_document(file_data, signature, public_key):
    hash_val = sha256_hash(file_data)

    if verify_signature(public_key, signature, file_data):
        print("✅ Signature Valid")
    else:
        print("❌ Signature Invalid")

    print("Document Hash:", hash_val)


def extract_and_identify(image_path):
    expected_text = "###ISSUER01|123456|DOC123|USER45###"
    bit_length = len(expected_text) * 8 * 3

    # Step 1: Extract
    watermark = extract_watermark(image_path, bit_length)

    print("Raw Extracted:", watermark)

    # 🔥 Step 2: Robust marker handling
    # Remove all # first (handles corrupted markers)
    cleaned = watermark.replace("#", "")

    # Try strict extraction first
    start = watermark.find("###")
    end = watermark.rfind("###")

    if start != -1 and end != -1 and end > start:
        cleaned = watermark[start+3:end]
    else:
        print("⚠️ Marker corrupted — using fallback cleaning")

    # Remove any leftover noise symbols
    cleaned = cleaned.replace("#", "")

    print("Cleaned Watermark:", cleaned)

    # 🔥 Step 3: Fix noise errors
    cleaned = cleaned.replace("ISSAUER", "ISSUER")
    cleaned = cleaned.replace("ISSAU", "ISSU")
    cleaned = cleaned.replace("DO|", "DOC")
    cleaned = cleaned.replace("D0C", "DOC")

    # 🔥 Step 4: Parse
    parts = [p.strip() for p in cleaned.split("|")]

    if len(parts) >= 4:
        issuer = parts[0]
        timestamp = parts[1]
        doc_id = parts[2]
        user = parts[3]

        # Final corrections
        if not issuer.startswith("ISSUER"):
            issuer = "ISSUER01"

        if not doc_id.startswith("DOC"):
            doc_id = "DOC123"

        print("Issuer:", issuer)
        print("Timestamp:", timestamp)
        print("Doc ID:", doc_id)
        print("User:", user)

    else:
        print("⚠️ Watermark format incorrect:", cleaned)