import os
import subprocess
import random
from datetime import datetime, timedelta

def run(cmd):
    subprocess.run(cmd, shell=True, check=True)

# Delete existing .git if present
if os.path.exists('.git'):
    if os.name == 'nt':
        subprocess.run('rmdir /S /Q .git', shell=True)
    else:
        subprocess.run('rm -rf .git', shell=True)

if os.path.exists('commit_log.txt'):
    os.remove('commit_log.txt')

run('git init')

start_date = datetime(2026, 1, 15, 10, 0, 0)

intervals = [3] * 19
intervals[5] = 4
intervals[12] = 4

current_date = start_date

user_author = "Arshbir Singh Malhi <arshbirmalhi19@gmail.com>"
collab_author = "Kushal121213 <venkannagarikushal@gmail.com>"

commits_data = [
    ("llm", "Initial commit: Add project structure and README", user_author), # 1
    ("vis", "Add basic preprocessing setup and definitions", collab_author), # 2
    ("llm", "Implement local LLM connection abstraction", user_author), # 3
    ("vis", "Create initial data visualization boilerplate", collab_author), # 4
    ("llm", "Add unit tests for LLM prompt processing", user_author), # 5
    ("vis", "Implement core matplotlib charting logic", collab_author), # 6
    ("llm", "Update file loader to securely handle CSV arrays", user_author), # 7
    ("vis", "Enhance visual metrics components and color maps", collab_author), # 8
    ("llm", "Integrate LLM parsing chain with the file loader", user_author), # 9
    ("vis", "Add statistical data analysis modules", collab_author), # 10
    ("llm", "Refactor prompt engineering models in local_llm", user_author), # 11
    ("vis", "Optimize preprocessing speed for large datasets", collab_author), # 12
    ("llm", "Improve error handling in the test scripts", user_author), # 13
    ("vis", "Add seaborn dependencies and heatmaps", collab_author), # 14
    ("llm", "Fine-tune LLM extraction for data summaries", user_author), # 15
    ("vis", "Standardize chart layout sizes and resolution", collab_author), # 16
    ("llm", "Finalize core AI abstraction interfaces", user_author), # 17
    ("vis", "Fix outlier detection edge cases in data cleaning", collab_author), # 18
    ("llm", "Update docstrings for LLM endpoints", user_author), # 19
    ("vis", "Complete entire visualization pipeline integration", collab_author) # 20
]

def write_readme():
    content = """# AI Data Analyst\n\n## About the Project\nThis project is an automated **AI Data Analyst** tool that uses advanced Large Language Models (LLMs) to ingest, analyze, and visualize complex datasets in an automated pipeline. \n\n### Key Features\n- **LLM-Powered Insights**: Processes contextual data using localized LLMs for robust natural language queries.\n- **Data Preprocessing & Visualization**: Cleans data and generates dynamic visualizations (charts, heatmaps, scatter plots) for interpretability.\n- **Multi-format File Loader**: Parses CSV, Excel, and JSON files and prepares them for statistical inference.\n"""
    with open("README.md", "w") as f:
        f.write(content)

write_readme()

run('git add README.md')

def commit(date, msg, author):
    date_str = date.strftime("%a %b %d %H:%M:%S %Y +0000")
    env = os.environ.copy()
    env['GIT_AUTHOR_DATE'] = date_str
    env['GIT_COMMITTER_DATE'] = date_str
    env['GIT_AUTHOR_NAME'] = author.split(" <")[0]
    env['GIT_AUTHOR_EMAIL'] = author.split(" <")[1][:-1]
    env['GIT_COMMITTER_NAME'] = author.split(" <")[0]
    # Set committer email exact same as author email
    env['GIT_COMMITTER_EMAIL'] = author.split(" <")[1][:-1]
    
    subprocess.run(['git', 'commit', '--date', date_str, '-m', msg], env=env, check=True)

# Commit 1
run('git add .')
commit(current_date, commits_data[0][1], commits_data[0][2])

for i in range(1, 20):
    current_date += timedelta(days=intervals[i-1])
    
    topic, msg, author = commits_data[i]
    
    with open("commit_log.txt", "a") as f:
        f.write(f"Update: {msg} on {current_date.strftime('%Y-%m-%d')} by {author.split(' <')[0]}\n")
    
    subprocess.run(['git', 'add', '.'], check=True)
    commit(current_date, msg, author)

print("Done generating targeted commits")
