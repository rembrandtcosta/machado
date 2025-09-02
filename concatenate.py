import os

def concatenate_files(root_dir, output_file):
    with open(output_file, 'w', encoding='utf-8') as outfile:
        for foldername, subfolders, filenames in os.walk(root_dir):
            for filename in filenames:
                file_path = os.path.join(foldername, filename)
                try:
                    with open(file_path, 'r', encoding='utf-8') as infile:
                        outfile.write(infile.read())
                except Exception as e:
                    print(f"Could not read {file_path}: {e}")

if __name__ == "__main__":
    root_directory = r"C:\Users\rembrandt\Downloads\archive\raw\txt"   # change this to your main folder
    output_txt = "all_texts_concatenated.txt"
    concatenate_files(root_directory, output_txt)
    print(f"All files concatenated into {output_txt}")
