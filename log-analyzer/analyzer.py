import os

def analyze_log(file_path):
    errors, warnings = 0, 0
    if not os.path.exists(file_path):
        print(f"❌ File not found: {file_path}")
        return errors, warnings

    with open(file_path, "r") as f:
        for line in f:
            if "ERROR" in line:
                errors += 1
            elif "WARNING" in line:
                warnings += 1
    return errors, warnings

if __name__ == "__main__":
    log_file = input("Enter log file path: ")
    errors, warnings = analyze_log(log_file)
    print(f"Errors: {errors}, Warnings: {warnings}")
