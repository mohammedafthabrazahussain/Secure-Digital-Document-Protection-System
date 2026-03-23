import cv2
import numpy as np

# ---------------- TEXT ↔ BITS ----------------

def text_to_bits(text):
    return ''.join(format(ord(i), '08b') for i in text)

def bits_to_text(bits):
    chars = [bits[i:i+8] for i in range(0, len(bits), 8)]
    return ''.join(chr(int(c, 2)) for c in chars)

# ---------------- EMBEDDING ----------------

def embed_watermark(image_path, watermark_text, output_path):
    img = cv2.imread(image_path, 0)
    img = np.float32(img)

    dct = cv2.dct(img)

    bits = text_to_bits(watermark_text)

    # 🔁 Repeat bits for robustness
    bits = ''.join([b * 3 for b in bits])

    # Capacity
    max_bits = (dct.shape[0] // 8) * (dct.shape[1] // 8)
    print("Max Embedding Capacity:", max_bits)

    bits = bits[:max_bits]

    idx = 0

    for i in range(0, dct.shape[0], 8):
        for j in range(0, dct.shape[1], 8):

            if idx >= len(bits):
                break

            block = dct[i:i+8, j:j+8]

            # Skip incomplete blocks
            if block.shape[0] != 8 or block.shape[1] != 8:
                continue

            if bits[idx] == '1':
                block[4,4] += 80
                block[3,3] -= 80
            else:
                block[4,4] -= 80
                block[3,3] += 80

            dct[i:i+8, j:j+8] = block
            idx += 1

        if idx >= len(bits):
            break

    watermarked = cv2.idct(dct)
    watermarked = np.clip(watermarked, 0, 255)
    watermarked = np.uint8(watermarked)

    cv2.imwrite(output_path, watermarked)

# ---------------- EXTRACTION ----------------

def extract_watermark(image_path, length):
    img = cv2.imread(image_path, 0)
    img = np.float32(img)

    dct = cv2.dct(img)

    bits = ""

    rows, cols = dct.shape

    for i in range(0, rows, 8):
        for j in range(0, cols, 8):

            if len(bits) >= length:
                break

            block = dct[i:i+8, j:j+8]

            # ✅ Skip incomplete blocks (fix cropping crash)
            if block.shape[0] != 8 or block.shape[1] != 8:
                continue

            try:
                if (block[4,4] - block[3,3]) > 10:
                    bits += '1'
                else:
                    bits += '0'
            except:
                continue

    # 🔁 Majority voting
    clean_bits = ""

    for i in range(0, len(bits), 3):
        chunk = bits[i:i+3]

        if len(chunk) < 3:
            continue

        if chunk.count('1') > chunk.count('0'):
            clean_bits += '1'
        else:
            clean_bits += '0'

    clean_bits = clean_bits[:len(clean_bits) - (len(clean_bits) % 8)]

    return bits_to_text(clean_bits)