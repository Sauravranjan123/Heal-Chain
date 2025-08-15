import os
import subprocess

# Configurations
project_path = r"C:\Users\KIIT\Desktop\HealChain"
repo_url = "https://github.com/Sauravranjan123/Heal-Chain.git"
git_username = "Sauravranjan123"
git_email = "sauravkatyayan@gmail.com"
commit_message = "Automated commit from script"

# Change directory to the project folder
os.chdir(project_path)

# Initialize git repo if not already
if not os.path.exists(os.path.join(project_path, ".git")):
    subprocess.run(["git", "init"], check=True)

# Set Git user details
subprocess.run(["git", "config", "user.name", git_username], check=True)
subprocess.run(["git", "config", "user.email", git_email], check=True)

# Add remote if not already
remotes = subprocess.run(["git", "remote"], capture_output=True, text=True).stdout.strip()
if "origin" not in remotes:
    subprocess.run(["git", "remote", "add", "origin", repo_url], check=True)

# Stage all files
subprocess.run(["git", "add", "."], check=True)

# Commit changes
subprocess.run(["git", "commit", "-m", commit_message], check=True)

# Push to main branch
subprocess.run(["git", "branch", "-M", "main"], check=True)
subprocess.run(["git", "push", "-u", "origin", "main"], check=True)

print("✅ Project pushed to GitHub successfully!")
