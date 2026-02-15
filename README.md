# Anthropic Skills Project

This project demonstrates how to use Anthropic's beta features for Code Execution and Skills.

## Prerequisites

- Python 3.7 or higher
- An active Anthropic account

## Setup Instructions

### 1. Obtain Anthropic API Key

1. Log in to the [Anthropic Console](https://console.anthropic.com/).
2. Navigate to **Settings** > **API Keys**.
3. Click **Create Key** to generate a new API key.
4. Copy the key (it will start with `sk-ant-...`).

### 2. Set Up Virtual Environment

It is best practice to use a virtual environment for Python projects to manage dependencies in isolation.

Open your terminal and run the following commands:

```bash
# Navigate to the project directory
cd /Users/awaiskamran/Documents/anthropic-skills

# Create a virtual environment named 'venv'
python3 -m venv venv

# Activate the virtual environment
source venv/bin/activate
```

### 3. Install Dependencies

Install the required Python packages:

```bash
pip install anthropic python-dotenv
```

### 4. Configure Environment Variables

Create a `.env` file in the root of your project to store your API key securely:

1. Create the file:
   ```bash
   touch .env
   ```
2. Open `.env` in a text editor and add your key:
   ```text
   ANTHROPIC_API_KEY=sk-ant-api03-...
   ```
   *(Replace the value with your actual API key)*

## Running the Snippets

Once the setup is complete, you can run the Python script:

```bash
python 03-anthropic-pdf-skill.py
```