
### 1 - Prerequisites
1.1 - You have a Windows system

1.2 - Python is installed

1.3 - uv Python package manager is installed

1.4 - VSCode is installed

1.5 - You have a GitHub account

### 2 - Set up repository

2.1 - go to windows search bar and run `cmd`
 
2.2 - run `md repos` to create a folder named `repos`

2.3 - run `cd repos` to navigate to that folder 

2.4 - clone repo using `git clone https://github.com/apdcode/PlotlyDash_basics.git`


### 3 - set up a Python virtual environment
While in c:\repos\plotlydash_basics

3.1 - run `uv init --bare .` (adding the dot at the end creates a virtual environment using the folder name)

3.2 - run `uv cache clean` (a good habit if you should have other uv stuff going on)

3.3 - run `uv sync` that set up the repo

3.4 type `vactivate` and hit enter (a batch file that activates the virtual environment)

3.5 - `uv add -r requirements.txt` to install dependencies


# 4 - Start the code in vscode
While in c:\repos\plotlydash_basics

4.1  - run `code .`

# 5 Test the plotly_stocks.py file

# 6 Test the dash app app.py