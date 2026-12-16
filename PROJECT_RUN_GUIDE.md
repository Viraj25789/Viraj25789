# Run my featured projects on a Windows computer

This guide helps you choose the correct setup for each project. These repositories are separate applications, so each Python project should use its own virtual environment and requirements file.

## Before you start

Install the tools needed by the project:

- Python 3.10 or newer for the Python projects (check each project's README for exact requirements).
- Git, or download the repository ZIP from GitHub.
- XAMPP for the PHP + MySQL projects.
- VS Code is optional but useful for editing files.

Open PowerShell in the folder where you want to keep your projects.

## Python projects

### 1. RetailIQ — recommended starting point

Repository: [Ai-Ml](https://github.com/Viraj25789/Ai-Ml)

```powershell
git clone https://github.com/Viraj25789/Ai-Ml.git
cd Ai-Ml
cd Data-Analytics/RetailIQ/retailiq_4
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python seed_data.py
streamlit run app.py
```

Open the local URL shown by Streamlit, normally http://localhost:8501.

Optional AI-generated SQL requires a Groq API key. The saved-query dashboard works without it. Read the [RetailIQ README](https://github.com/Viraj25789/Ai-Ml/blob/main/Data-Analytics/RetailIQ/retailiq_4/README.md).

### 2. VidBrain — YouTube transcript assistant

From the folder where you keep your repositories:

```powershell
cd Ai-Ml/AI-Projects/VidBrain
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
$env:GROQ_API_KEY = "paste-your-own-key-here"
streamlit run app.py
```

Open the Streamlit local URL. The key is optional for local installation but required to generate answers through Groq. Never commit the key. Read the [VidBrain README](https://github.com/Viraj25789/Ai-Ml/blob/main/AI-Projects/VidBrain/README.md).

### 3. Heart Disease Prediction — educational ML demo

```powershell
cd Ai-Ml/Machine-Learning/"Heart Disease Prediction"
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

The model is trained from the included dataset if the saved model is missing. This is an educational machine-learning demonstration, not a medical tool. Read the [project README](https://github.com/Viraj25789/Ai-Ml/blob/main/Machine-Learning/Heart%20Disease%20Prediction/README.md).

### 4. Store Analytics — Flask dashboard

```powershell
git clone https://github.com/Viraj25789/Store-Analytics.git
cd Store-Analytics
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000. The dashboard reads the included CSV file. See the [README](https://github.com/Viraj25789/Store-Analytics).

### 5. FinFlow — personal finance tracker

```powershell
git clone https://github.com/Viraj25789/FinFlow.git
cd FinFlow
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
$env:SECRET_KEY = "replace-with-a-long-random-secret"
python app.py
```

Open http://127.0.0.1:5000. The local database is created in the instance folder. Use sample data only. Read the [FinFlow README](https://github.com/Viraj25789/FinFlow).

### 6. Bookstall World — bookstore application

```powershell
git clone https://github.com/Viraj25789/Bookstall-World.git
cd Bookstall-World
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
$env:SECRET_KEY = "replace-with-a-long-random-secret"
$env:INITIAL_ADMIN_PASSWORD = "choose-a-strong-password-at-least-12-characters"
python app.py
```

Open http://127.0.0.1:5000. In a fresh local database, the application creates the initial admin account using the configured password. Read the [Bookstall World README](https://github.com/Viraj25789/Bookstall-World).

## PHP + MySQL projects

For [CineMagic](https://github.com/Viraj25789/CineMagic) and [BMI Calculator](https://github.com/Viraj25789/BMI-Calculator):

1. Install XAMPP and start Apache and MySQL.
2. Copy the extracted project folder into `C:\\xampp\\htdocs\\`.
3. Open http://localhost/phpmyadmin/.
4. Import the project's SQL file (`db.sql` for CineMagic or `schema.sql` for BMI Calculator).
5. Open the project URL:
   - CineMagic: http://localhost/CineMagic/
   - BMI Calculator: http://localhost/BMI-Calculator/one.html
6. Follow the project's README for any extra setup, including creating a CineMagic administrator account.

Detailed Windows instructions:
- [CineMagic XAMPP setup](https://github.com/Viraj25789/CineMagic/blob/main/LOCAL_SETUP_WINDOWS.md)
- [BMI Calculator XAMPP setup](https://github.com/Viraj25789/BMI-Calculator/blob/main/LOCAL_SETUP_WINDOWS.md)

## Common problems

- **Python command not found:** reinstall Python and select the option to add Python to PATH, then reopen PowerShell.
- **PowerShell blocks virtual-environment activation:** run `.\.venv\Scripts\Activate.ps1` from PowerShell. If your system policy blocks it, use Command Prompt and run `.venv\Scripts\activate.bat`.
- **Module not found:** activate the correct project's virtual environment and install that project's own `requirements.txt`.
- **Port already in use:** close the other app using that port or configure a different port if the project supports it.
- **Database connection error:** make sure MySQL is running and the database name and credentials match the project's setup guide.
- **API key error:** set the key in the same terminal before starting the application. Never paste secrets into source code or GitHub.

## Run the automated tests

Each project README includes its test command. For Python projects that use unittest, the common command is:

```powershell
python -m unittest discover -s tests -v
```

Run it from the project directory that contains the `tests` folder. Some projects use pytest instead; follow their README.

## Public deployment

See each project's README and the [Ai-Ml deployment guide](https://github.com/Viraj25789/Ai-Ml/blob/main/DEPLOYMENT_GUIDE.md). A local app is not automatically public. Never publish an application URL until the deployment has been tested in a browser.
