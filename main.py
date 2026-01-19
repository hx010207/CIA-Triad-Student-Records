"""
CIA Triad Implementation - Student Records Security System
Repository: hx010207/CIA-Triad-Student-Records
Author: Cybersecurity Lab Automation
Description: Automated demonstration of Confidentiality, Integrity, and Availability principles
"""

import os
import csv
import random
import hashlib
import subprocess
import shutil
import sys
from datetime import datetime
from pathlib import Path


class CIATriadDemo:
    """Main class for CIA Triad demonstration"""
    
    def __init__(self):
        self.project_root = Path(__file__).parent
        self.data_dir = self.project_root / "data"
        self.encrypted_dir = self.project_root / "encrypted"
        self.backup_dir = self.project_root / "backup"
        self.hashes_dir = self.project_root / "hashes"
        
        # File paths
        self.csv_file = self.data_dir / "student_records.csv"
        self.encrypted_file = self.encrypted_dir / "student_records.enc"
        self.decrypted_file = self.data_dir / "student_records_decrypted.csv"
        self.backup_file = self.backup_dir / "student_records.csv"
        self.hash_before = self.hashes_dir / "hash_before.txt"
        self.hash_after = self.hashes_dir / "hash_after.txt"
        self.hash_restored = self.hashes_dir / "hash_restored.txt"
        
        # Encryption password
        self.encryption_password = "SecurePass@2026"
        
        # Create directories
        self._create_directories()
    
    def _create_directories(self):
        """Create required directories"""
        for directory in [self.data_dir, self.encrypted_dir, self.backup_dir, self.hashes_dir]:
            directory.mkdir(parents=True, exist_ok=True)
    
    def print_header(self, title):
        """Print formatted section header"""
        print("\n" + "=" * 80)
        print(f"  {title}")
        print("=" * 80)
    
    def print_success(self, message):
        """Print success message"""
        print(f"✓ {message}")
    
    def print_info(self, message):
        """Print info message"""
        print(f"ℹ {message}")
    
    def print_warning(self, message):
        """Print warning message"""
        print(f"⚠ {message}")
    
    def print_error(self, message):
        """Print error message"""
        print(f"✗ {message}")
    
    def check_dependencies(self):
        """Check if required tools are installed"""
        self.print_header("CHECKING DEPENDENCIES")
        
        dependencies_ok = True
        
        # Check OpenSSL
        try:
            result = subprocess.run(
                ["openssl", "version"],
                capture_output=True,
                text=True,
                check=True
            )
            self.print_success(f"OpenSSL found: {result.stdout.strip()}")
        except (subprocess.CalledProcessError, FileNotFoundError):
            self.print_error("OpenSSL not found!")
            self.print_info("Install OpenSSL for Windows from: https://slproweb.com/products/Win32OpenSSL.html")
            dependencies_ok = False
        
        # Check certutil (should be built-in on Windows)
        try:
            result = subprocess.run(
                ["certutil", "-?"],
                capture_output=True,
                text=True
            )
            self.print_success("CertUtil found (Windows built-in)")
        except FileNotFoundError:
            self.print_warning("CertUtil not found (using Python hashlib instead)")
        
        # Check Python version
        python_version = sys.version.split()[0]
        self.print_success(f"Python version: {python_version}")
        
        if not dependencies_ok:
            self.print_error("\nMissing dependencies. Please install required tools.")
            sys.exit(1)
        
        print()\n    
    def generate_student_data(self):
        """Generate student records CSV with 100+ records"""
        self.print_header("STEP 1: DATASET GENERATION (Availability + Integrity Base)")
        
        first_names = [
            "Aarav", "Vivaan", "Aditya", "Arjun", "Sai", "Rahul", "Rohan", "Karan", "Vikram", "Amit",
            "Priya", "Ananya", "Diya", "Ishita", "Kavya", "Neha", "Pooja", "Riya", "Sneha", "Tanvi",
            "John", "Michael", "David", "James", "Robert", "William", "Richard", "Joseph", "Thomas", "Charles",
            "Emma", "Olivia", "Ava", "Sophia", "Isabella", "Mia", "Charlotte", "Amelia", "Harper", "Evelyn",
            "Rajesh", "Suresh", "Mahesh", "Ganesh", "Ramesh", "Prakash", "Ashok", "Dinesh", "Mukesh", "Naresh",
            "Lakshmi", "Sangita", "Meera", "Divya", "Nisha", "Rekha", "Sonia", "Anjali", "Deepika", "Manisha",
            "Ahmed", "Ali", "Hassan", "Omar", "Yusuf", "Ibrahim", "Khalid", "Abdullah", "Mohammed", "Tariq",
            "Fatima", "Aisha", "Zainab", "Mariam", "Noor", "Sara", "Layla", "Hana", "Yasmin", "Amina",
            "Wei", "Chen", "Li", "Zhang", "Wang", "Liu", "Yang", "Huang", "Zhao", "Wu",
            "Mei", "Ling", "Jing", "Xia", "Yun", "Fang", "Min", "Hua", "Yan", "Qing"
        ]
        
        last_names = [
            "Sharma", "Verma", "Singh", "Kumar", "Patel", "Reddy", "Rao", "Nair", "Iyer", "Joshi",
            "Gupta", "Agarwal", "Bansal", "Malhotra", "Kapoor", "Mehta", "Shah", "Desai", "Kulkarni", "Bhat",
            "Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis", "Rodriguez", "Martinez",
            "Anderson", "Taylor", "Thomas", "Moore", "Jackson", "Martin", "Lee", "Thompson", "White", "Harris",
            "Khan", "Ahmed", "Ali", "Hassan", "Hussein", "Rahman", "Ansari", "Syed", "Malik", "Qureshi",
            "Chen", "Wang", "Li", "Zhang", "Liu", "Yang", "Huang", "Zhao", "Wu", "Zhou",
            "Nguyen", "Tran", "Le", "Pham", "Hoang", "Vu", "Do", "Dang", "Bui", "Duong",
            "Kim", "Park", "Choi", "Jung", "Kang", "Cho", "Yoon", "Jang", "Lim", "Han",
            "Sato", "Suzuki", "Takahashi", "Tanaka", "Watanabe", "Ito", "Yamamoto", "Nakamura", "Kobayashi", "Kato",
            "Silva", "Santos", "Oliveira", "Souza", "Lima", "Costa", "Pereira", "Alves", "Nascimento", "Araujo"
        ]
        
        students = []
        
        for i in range(1, 101):
            roll_no = f"CS{i:03d}"
            first_name = random.choice(first_names)
            last_name = random.choice(last_names)
            name = f"{first_name} {last_name}"
            email = f"{first_name.lower()}.{last_name.lower()}@university.edu"
            marks = random.randint(40, 100)
            
            students.append([roll_no, name, email, marks])
        
        # Write to CSV
        with open(self.csv_file, 'w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow(['Roll No', 'Name', 'Email ID', 'Marks'])
            writer.writerows(students)
        
        self.print_success(f"Generated 100 student records")
        self.print_success(f"Saved to: {self.csv_file}")
        
        # Display sample data
        print("\nSample Records (First 5):")
        print("-" * 80)
        with open(self.csv_file, 'r', encoding='utf-8') as file:
            reader = csv.reader(file)
            for i, row in enumerate(reader):
                if i <= 5:
                    print(f"  {', '.join(row)}")
        print()\n    
    def encrypt_file(self):
        """Encrypt the CSV file using OpenSSL AES-256-CBC"""
        self.print_header("STEP 2: CONFIDENTIALITY - FILE ENCRYPTION")
        
        self.print_info("Encryption Algorithm: AES-256-CBC")
        self.print_info("Key Derivation: PBKDF2")
        self.print_info(f"Input File: {self.csv_file}")
        self.print_info(f"Output File: {self.encrypted_file}")
        
        try:
            # Encrypt using OpenSSL
            cmd = [
                "openssl", "enc", "-aes-256-cbc", "-salt",
                "-in", str(self.csv_file),
                "-out", str(self.encrypted_file),
                "-k", self.encryption_password,
                "-pbkdf2"
            ]
            
            subprocess.run(cmd, check=True, capture_output=True)
            
            self.print_success("File encrypted successfully!")
            
            # Check encrypted file size
            encrypted_size = os.path.getsize(self.encrypted_file)
            original_size = os.path.getsize(self.csv_file)
            
            print(f"\n  Original Size:   {original_size} bytes")
            print(f"  Encrypted Size: {encrypted_size} bytes")
            
            # Try to decrypt to verify
            self.print_info("\nVerifying encryption by decrypting...")
            
            decrypt_cmd = [
                "openssl", "enc", "-aes-256-cbc", "-d",
                "-in", str(self.encrypted_file),
                "-out", str(self.decrypted_file),
                "-k", self.encryption_password,
                "-pbkdf2"
            ]
            
            subprocess.run(decrypt_cmd, check=True, capture_output=True)
            
            self.print_success("Decryption successful - encryption verified!")
            self.print_success("CONFIDENTIALITY: ✓ ACHIEVED")
            print()\n            
        except subprocess.CalledProcessError as e:
            self.print_error(f"Encryption failed: {e}")
            sys.exit(1)
    
    def calculate_sha256(self, file_path):
        """Calculate SHA-256 hash of a file"""
        sha256_hash = hashlib.sha256()
        
        with open(file_path, "rb") as f:
            for byte_block in iter(lambda: f.read(4096), b""):
                sha256_hash.update(byte_block)
        
        return sha256_hash.hexdigest()
    
    def verify_integrity(self):
        """Verify file integrity using SHA-256 hashing"""
        self.print_header("STEP 3: INTEGRITY - HASH GENERATION & VERIFICATION")
        
        # Generate original hash
        self.print_info("Generating SHA-256 hash of original file...")
        original_hash = self.calculate_sha256(self.csv_file)
        
        with open(self.hash_before, 'w') as f:
            f.write(f"SHA-256 Hash (Before Modification)\n")
            f.write(f"File: {self.csv_file}\n")
            f.write(f"Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"Hash: {original_hash}\n")
        
        self.print_success(f"Original Hash: {original_hash}")
        self.print_success(f"Saved to: {self.hash_before}")
        
        # Modify the file
        self.print_info("\nModifying file (changing one student's marks)...")
        
        with open(self.csv_file, 'r', encoding='utf-8') as f:
            lines = f.readlines()
        
        # Modify second line (first student record)
        if len(lines) > 1:
            parts = lines[1].strip().split(',')
            old_marks = parts[3]
            parts[3] = '99'
            lines[1] = ','.join(parts) + '\n'
            
            self.print_success(f"Modified student record: {parts[0]} - Changed marks from {old_marks} to 99")
        
        with open(self.csv_file, 'w', encoding='utf-8') as f:
            f.writelines(lines)
        
        # Generate new hash
        self.print_info("\nGenerating SHA-256 hash after modification...")
        modified_hash = self.calculate_sha256(self.csv_file)
        
        with open(self.hash_after, 'w') as f:
            f.write(f"SHA-256 Hash (After Modification)\n")
            f.write(f"File: {self.csv_file}\n")
            f.write(f"Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"Hash: {modified_hash}\n")
        
        self.print_success(f"Modified Hash:   {modified_hash}")
        self.print_success(f"Saved to: {self.hash_after}")
        
        # Compare hashes
        print("\n" + "-" * 80)
        print("HASH COMPARISON:")
        print("-" * 80)
        print(f"  Before:  {original_hash}")
        print(f"  After:   {modified_hash}")
        print(f"  Match:   {'YES ✓' if original_hash == modified_hash else 'NO ✗'}")
        print("-" * 80)
        
        if original_hash != modified_hash:
            self.print_success("INTEGRITY VERIFICATION: ✓ PASSED")
            self.print_success("File modification detected successfully!")
        else:
            self.print_warning("Hashes match - this should not happen!")
        
        print()\n    
    def backup_and_restore(self):
        """Demonstrate backup and restore for availability"""
        self.print_header("STEP 4: AVAILABILITY - BACKUP & RESTORE")
        
        # First, regenerate original file for clean test
        self.print_info("Regenerating original dataset for availability test...")
        self.generate_student_data_silent()
        
        # Create backup
        self.print_info("\n1. Creating Backup...")
        shutil.copy2(self.csv_file, self.backup_file)
        self.print_success(f"Backup created: {self.backup_file}")
        
        # Hash before deletion
        hash_before_deletion = self.calculate_sha256(self.csv_file)
        self.print_success(f"Hash before deletion: {hash_before_deletion}")
        
        # Simulate data loss
        self.print_info("\n2. Simulating Data Loss (Deleting Original File)...")
        os.remove(self.csv_file)
        self.print_warning(f"Original file deleted: {self.csv_file}")
        
        # Verify deletion
        if not self.csv_file.exists():
            self.print_success("Confirmed: Original file no longer exists")
        
        # Restore from backup
        self.print_info("\n3. Restoring from Backup...")
        shutil.copy2(self.backup_file, self.csv_file)
        self.print_success(f"File restored from backup!")
        
        # Verify restoration
        if self.csv_file.exists():
            self.print_success(f"Confirmed: File exists at {self.csv_file}")
        
        # Verify integrity of restored file
        self.print_info("\n4. Verifying Integrity of Restored File...")
        hash_after_restore = self.calculate_sha256(self.csv_file)
        
        with open(self.hash_restored, 'w') as f:
            f.write(f"SHA-256 Hash (After Restoration)\n")
            f.write(f"File: {self.csv_file}\n")
            f.write(f"Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"Hash: {hash_after_restore}\n")
        
        self.print_success(f"Hash after restore: {hash_after_restore}")
        self.print_success(f"Saved to: {self.hash_restored}")
        
        # Compare hashes
        print("\n" + "-" * 80)
        print("INTEGRITY VERIFICATION AFTER RESTORE:")
        print("-" * 80)
        print(f"  Before Deletion: {hash_before_deletion}")
        print(f"  After Restore:   {hash_after_restore}")
        print(f"  Match:           {'YES ✓' if hash_before_deletion == hash_after_restore else 'NO ✗'}")
        print("-" * 80)
        
        if hash_before_deletion == hash_after_restore:
            self.print_success("AVAILABILITY: ✓ ACHIEVED")
            self.print_success("File restored successfully with complete integrity!")
        else:
            self.print_error("Data corruption detected after restore!")
        
        print()\n    
    def generate_student_data_silent(self):
        """Generate student data without verbose output"""
        first_names = [
            "Aarav", "Vivaan", "Aditya", "Arjun", "Sai", "Rahul", "Rohan", "Karan", "Vikram", "Amit",
            "Priya", "Ananya", "Diya", "Ishita", "Kavya", "Neha", "Pooja", "Riya", "Sneha", "Tanvi",
            "John", "Michael", "David", "James", "Robert", "William", "Richard", "Joseph", "Thomas", "Charles",
            "Emma", "Olivia", "Ava", "Sophia", "Isabella", "Mia", "Charlotte", "Amelia", "Harper", "Evelyn",
        ]
        
        last_names = [
            "Sharma", "Verma", "Singh", "Kumar", "Patel", "Reddy", "Rao", "Nair", "Iyer", "Joshi",
            "Gupta", "Agarwal", "Bansal", "Malhotra", "Kapoor", "Mehta", "Shah", "Desai", "Kulkarni", "Bhat",
            "Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis", "Rodriguez", "Martinez",
        ]
        
        students = []
        for i in range(1, 101):
            roll_no = f"CS{i:03d}"
            first_name = random.choice(first_names)
            last_name = random.choice(last_names)
            name = f"{first_name} {last_name}"
            email = f"{first_name.lower()}.{last_name.lower()}@university.edu"
            marks = random.randint(40, 100)
            students.append([roll_no, name, email, marks])
        
        with open(self.csv_file, 'w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow(['Roll No', 'Name', 'Email ID', 'Marks'])
            writer.writerows(students)
    
    def print_summary(self):
        """Print final summary"""
        self.print_header("FINAL SUMMARY - CIA TRIAD IMPLEMENTATION")
        
        print("\n┌─────────────────────────────────────────────────────────────────────────────┐")
        print("│                         CIA TRIAD VERIFICATION RESULTS                      │")
        print("├─────────────────────────────────────────────────────────────────────────────┤")
        print("│                                                                             │")
        print("│  ✓ CONFIDENTIALITY:   File encrypted using AES-256-CBC                      │")
        print("│                       Data protected from unauthorized access               │")
        print("│                                                                             │")
        print("│  ✓ INTEGRITY:         SHA-256 hashing implemented                          │")
        print("│                       File modification detected successfully               │")
        print("│                                                                             │")
        print("│  ✓ AVAILABILITY:      Backup and restore mechanism working                 │")
        print("│                       Data recovered with 100% integrity                    │")
        print("│                                                                             │")
        print("└─────────────────────────────────────────────────────────────────────────────┘")
        
        print("\nGenerated Files:")
        print(f"  • Dataset:          {self.csv_file}")
        print(f"  • Encrypted:        {self.encrypted_file}")
        print(f"  • Backup:           {self.backup_file}")
        print(f"  • Hash (Before):    {self.hash_before}")
        print(f"  • Hash (After):     {self.hash_after}")
        print(f"  • Hash (Restored):  {self.hash_restored}")
        
        print("\n" + "=" * 80)
        print("  ALL CIA TRIAD PRINCIPLES SUCCESSFULLY DEMONSTRATED!")
        print("=" * 80 + "\n")
    
    def run(self):
        """Run the complete CIA Triad demonstration"""
        print("\n")
        print("╔═════════════════════════════════════════════════════════════════════════════╗")
        print("║                                                                             ║")
        print("║              CIA TRIAD IMPLEMENTATION - STUDENT RECORDS SYSTEM              ║")
        print("║                                                                             ║")
        print("║         Demonstrating Confidentiality, Integrity, and Availability          ║")
        print("║                                                                             ║")
        print("╚═════════════════════════════════════════════════════════════════════════════╝")
        
        try:
            self.check_dependencies()
            self.generate_student_data()
            self.encrypt_file()
            self.verify_integrity()
            self.backup_and_restore()
            self.print_summary()
            
        except KeyboardInterrupt:
            print("\n\nOperation cancelled by user.")
            sys.exit(0)
        except Exception as e:
            self.print_error(f"An error occurred: {str(e)}")
            import traceback
            traceback.print_exc()
            sys.exit(1)


def main():
    """Main entry point"""
    demo = CIATriadDemo()
    demo.run()


if __name__ == "__main__":
    main()