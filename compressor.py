def compress(data):
    if not data:
        return ""

    compressed = []
    count = 1
    char = data[0]

    for i in range(1, len(data)):
        if data[i] == char:
            count += 1
        else:
            compressed.append(f"{count}{char}")
            char = data[i]
            count = 1
    
    compressed.append(f"{count}{char}")
    return "".join(compressed)

def decompress(data):
    # This reverses the process (e.g., 5A -> AAAAA)
    result = ""
    i = 0
    while i < len(data):
        count = ""
        while data[i].isdigit():
            count += data[i]
            i += 1
        char = data[i]
        result += char * int(count)
        i += 1
    return result

# --- Simple Test ---
text = "AAAAABBBCCDAA"
compressed_text = compress(text)
print(f"Original: {text}")
print(f"Compressed: {compressed_text}")
print(f"Space Saved: {len(text) - len(compressed_text)} characters")


def compress_file(input_file, output_file):
    with open(input_file, 'r') as f:
        content = f.read()
    
    compressed = compress(content)
    
    with open(output_file, 'w') as f:
        f.write(compressed)
    print(f"Successfully compressed {input_file} into {output_file}")