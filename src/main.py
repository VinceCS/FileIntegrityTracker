import os
from hasher import hash_file
from scanner import scan_directory
from database import initialize_database, save_file_hash, get_file_hash, get_all_file_paths

def main():
    initialize_database()
    print("Welcome to File Integrity Tracker!")
    try:
        user_dir = input("Enter a directory path: ")
        if not os.path.isdir(user_dir):
            print("Invalid directory path.")
            return
        file_paths = scan_directory(user_dir)
        for file in file_paths:
            user_hash = hash_file(file)
            stored_hash = get_file_hash(file)
            if stored_hash == None:
                print(f"Added {file}")
                save_file_hash(file, user_hash)
            elif user_hash ==  stored_hash:
                print(f"Unchanged {file}")
            else:
                print(f"Modified {file}")
        stored_paths = get_all_file_paths()
        absolute_directory = os.path.abspath(user_dir)
        for store in stored_paths:
             absolute_path = os.path.abspath(store)
             if os.path.commonpath([absolute_directory, absolute_path]) == absolute_directory:
                if not os.path.exists(absolute_path):
                    print(f"Deleted {store}")    
    except Exception as e:
        print(f"An error has occured: {e}")

if __name__ == "__main__":
    main()