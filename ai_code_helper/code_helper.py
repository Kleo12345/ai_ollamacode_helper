import ollama
import sys
from fabric import Prompt  # Import Fabric for better prompt structuring

def read_code_file(file_path):
    with open(file_path, 'r') as file:
        return file.read()

def generate_code_suggestion(file_path, instruction="Improve the code and fix any bugs"):
    code = read_code_file(file_path)

    # Get the file extension to improve AI context
    file_extension = file_path.split('.')[-1]

    # Use Fabric to build a well-structured prompt
    prompt = Prompt()
    prompt.add_section("Context", "You are an AI coding assistant specialized in improving code quality.")
    prompt.add_section("File Information", f"This is a `{file_extension}` file. Make sure to follow best practices for this language.")
    prompt.add_section("User Code", f"```{file_extension}\n{code}\n```")
    prompt.add_section("Task", instruction)
    prompt.add_section("Output Format", "Provide only the modified code without extra explanations.")

    response = ollama.chat(model='codellama', messages=[{'role': 'user', 'content': prompt.build()}])
    
    return response['message']['content']

def update_code_file(file_path, new_code):
    with open(file_path, 'w') as file:
        file.write(new_code)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python ai_code_helper.py <file_path>")
        sys.exit(1)

    file_path = sys.argv[1]

    print("\n Enhancing the prompt with Fabric and sending to CodeLlama...")
    improved_code = generate_code_suggestion(file_path)

    print("\n AI-generated code received! Updating the file...")
    update_code_file(file_path, improved_code)
    print(f"\n Done! {file_path} has been updated with AI-enhanced improvements.")
