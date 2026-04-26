import hashlib

def calculate_hash(file_path):
    sha256 = hashlib.sha256()
    
    try:
        with open(file_path, "rb") as f:
            while chunk := f.read(4096):
                sha256.update(chunk)
        return sha256.hexdigest()
    except FileNotFoundError:
        return "File not found!"

def check_integrity(file_path, original_hash):
    new_hash = calculate_hash(file_path)
    
    if new_hash == original_hash:
        print("✅ File is unchanged (Integrity OK)")
    else:
        print("❌ File has been modified!")

# Example usage
file = "sample.txt"

original_hash = calculate_hash(file)
print("Original Hash:", original_hash)

# Change file manually and run again to test
check_integrity(file, original_hash)