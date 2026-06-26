# 🚀 CI/CD Pipeline Fundamentals with GitHub Actions

Welcome! This repository is a beginner-friendly project designed to teach you the fundamentals of **Continuous Integration (CI)** and **Continuous Deployment (CD)** using a simple Python project and **GitHub Actions**.

If you are new to software engineering or DevOps, this project is the perfect starting point to understand how modern software development pipelines work.

---

## 📖 Introduction to CI/CD

In modern software development, teams want to build, test, and release software as quickly and safely as possible. In the past, this was a manual process: developers would write code, manually run tests, and manually upload files to a server. This manual process was slow, prone to human error, and hard to scale.

**CI/CD** solves these problems by automating these steps using software pipelines.

```
                  ┌─────────────────────────────────────────┐
                  │          THE CI/CD PIPELINE             │
                  └─────────────────────────────────────────┘
   [Code] ──► [Lint] ──► [Test (CI)] ──► [Build] ──► [Deploy (CD)]
     ▲                                                    │
     └───────────────── Feedback Loop ────────────────────┘
```

### 1. What is Continuous Integration (CI)?
**Continuous Integration (CI)** is the practice of automatically building and testing your code *every single time* a developer makes a change (known as a "push" or a "pull request") to the main code repository.

*   **How it works:** Whenever you push code to GitHub, a remote cloud server automatically boots up, downloads your code, installs your project dependencies, checks your code format, and runs all your tests.
*   **The Goal:** To catch bugs and errors as early as possible. If a change breaks the application, the CI pipeline fails, and the developer receives an immediate notification to fix it *before* the broken code gets merged into production.

### 2. What is Continuous Deployment (CD)?
**Continuous Deployment (CD)** goes one step further than CI. Once the CI pipeline successfully builds and tests the code, the CD pipeline automatically packages the code and deploys (releases) it directly to the live server (production) or app store without any manual intervention.

*   **Continuous Deployment vs. Continuous Delivery:** 
    *   *Continuous Delivery:* The code is tested and ready to deploy, but a human must click a button to authorize the final release.
    *   *Continuous Deployment:* The entire process is automated. If all tests pass, the code is deployed immediately.

### 3. Benefits of CI/CD
*   **Automated Testing:** You don't have to remember to run tests manually. The system does it for you.
*   **Catch Bugs Early:** Find errors minutes after writing them, rather than weeks later.
*   **Consistent Quality:** Tooling like style-checkers (linters) enforces standard guidelines, making sure everyone's code looks clean and uniform.
*   **Faster Release Cycles:** New features and bug fixes reach your users within minutes of approval.
*   **Higher Confidence:** Knowing that code has passed hundreds of tests gives developers the confidence to deploy frequently without fear of breaking the site.

### 4. Why is CI/CD Important in Modern Software Development?
As software applications grow larger and teams expand, manual management becomes impossible.
Imagine a company like Netflix or Spotify. They have hundreds of developers writing code every day. If they had to manually test and upload files, it would cause massive delays, bugs, and server outages. CI/CD allows these companies to release code hundreds of times a day safely, reliably, and quietly.

### 5. Real-World Examples of CI/CD
*   **Web Applications:** You push a change to a website's frontend. The pipeline runs, and within 3 minutes, the new version of your site is updated on Vercel, Netlify, or AWS.
*   **Mobile Apps:** You commit a bug fix. The pipeline builds the Android `.apk` and iOS `.ipa` files, runs automated device tests, and uploads the new version directly to Google Play Beta or Apple TestFlight.
*   **Python Packages (PyPI):** A developer updates a library, increments the version, and pushes a release tag. The pipeline automatically packages the library and publishes it to PyPI (`pip install library_name`).

---

## 🛠️ Project Structure

This project uses a clean and modular Python structure:

```text
cicd_fundamentals/
├── .github/
│   └── workflows/
│       └── pipeline.yml        # GitHub Actions configuration (The Pipeline)
├── src/
│   ├── __init__.py             # Makes 'src' folder a Python package
│   └── calculator.py           # Our main application code (simple calculator)
├── tests/
│   ├── __init__.py             # Makes 'tests' folder a Python package
│   └── test_calculator.py      # Automated tests for our calculator
├── requirements.txt            # Project dependencies (pytest, flake8)
└── README.md                   # This documentation
```

---

## 💻 Local Setup & Execution

Before committing code to a CI pipeline, developers should always test their code locally. Here is how you can set up and run this project on your machine:

### Step 1: Create a Virtual Environment
A virtual environment keeps your project's dependencies isolated from the rest of your computer.

```bash
# 1. Navigate to the project directory
cd cicd_fundamentals

# 2. Create the virtual environment (named 'venv')
python -m venv venv

# 3. Activate the virtual environment
# On Windows (Command Prompt):
venv\Scripts\activate
# On Windows (PowerShell):
.\venv\Scripts\Activate.ps1
# On macOS/Linux:
source venv/bin/activate
```

> [!TIP]
> **PowerShell Execution Policy Error (Windows Only):**
> If you run `.\venv\Scripts\Activate.ps1` and get an error saying *“running scripts is disabled on this system”*, run the following command in PowerShell first:
> ```powershell
> Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process
> ```
> Alternatively, you can use Command Prompt and run `venv\Scripts\activate`, or run commands directly using the environment's python runner: `.\venv\Scripts\python -m pytest tests/`.


### Step 2: Install Dependencies
Install the required testing (`pytest`) and linting (`flake8`) tools:

```bash
pip install -r requirements.txt
```

### Step 3: Run the Linter (Style Checks)
Linting checks if your code adheres to standard code styling guidelines (PEP 8). Run the following command to check the `src` and `tests` folders:

```bash
flake8 src/ tests/
```
*(If no output is printed, it means your code passes all lint checks perfectly!)*

### Step 4: Run the Unit Tests
Use `pytest` to run the test suite and verify that all math functions behave as expected:

```bash
pytest tests/
```

You should see output indicating that all tests have passed:
```text
============================= test session starts =============================
collected 5 items

tests/test_calculator.py .....                                           [100%]

============================== 5 passed in 0.05s ==============================
```

### Step 5: Run the Interactive Application
You can run the calculator interactively on your local command line:

```bash
python src/main.py
```

This launches a simple menu where you can input numbers and perform math operations:
```text
========================================
      CI/CD FUNDAMENTALS CALCULATOR
========================================
1. Add (+)
2. Subtract (-)
3. Multiply (*)
4. Divide (/)
5. Exit
========================================
Enter choice (1-5): 
```

### Step 6: Run the Programmatic Demo (Non-Interactive)
If you want to run a quick test that prints out all arithmetic calculations and error handling automatically without manual inputs, run:

```bash
python src/demo.py
```

---

## ⚙️ How the GitHub Actions Pipeline Works

Inside [.github/workflows/pipeline.yml](file:///.github/workflows/pipeline.yml), you'll find the configuration for our pipeline. It works by setting up a virtual server in GitHub's cloud and running the following steps whenever code is pushed:

1.  **Trigger:** A push or pull request to the `main` branch.
2.  **Environment Setup:** Starts a clean Ubuntu Linux runner and installs Python 3.10.
3.  **Install Dependencies:** Installs the packages listed in `requirements.txt`.
4.  **Lint Check:** Runs `flake8` to block any code that is poorly styled or has syntax errors.
5.  **Test Run:** Runs `pytest` to ensure all functionality works and no math errors exist.
6.  **Simulation of CD (Continuous Deployment):** If the steps above pass AND we are on the `main` branch, it runs the deploy job, which prints out a deployment message.

---

## 🚀 How to Run this Pipeline on GitHub (Your Internship Task!)

To see the CI/CD pipeline in action on GitHub, follow these steps:

1.  **Create a New GitHub Repository:** Go to [GitHub](https://github.com) and create a new repository (do not initialize it with a README or `.gitignore` since you already have them).
2.  **Initialize Git Locally:** Open your terminal in this `cicd_fundamentals` folder and run:
    ```bash
    git init
    git add .
    git commit -m "feat: initial commit with calculator code and CI/CD workflow"
    ```
3.  **Link and Push:** Link it to your GitHub repository and push:
    ```bash
    git branch -M main
    git remote add origin <your-github-repo-url>
    git push -u origin main
    ```
4.  **Watch the Pipeline Run:**
    *   Go to your repository on GitHub.com.
    *   Click on the **Actions** tab at the top.
    *   You will see a workflow running named **CI/CD Pipeline Fundamentals**.
    *   Click on it to see the step-by-step logs for both **Build, Lint, and Test** and **Continuous Deployment**!

### Try breaking a test!
To see what happens when code is broken:
1.  Open `src/calculator.py`.
2.  Change `return a + b` to `return a - b` (creating a bug).
3.  Commit and push this change to GitHub.
4.  Check the **Actions** tab. The pipeline will fail, and you'll see a red cross indicating that the tests failed, preventing deployment!
