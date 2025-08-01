# get-papers-list
A command-line tool that queries PubMed for scientific papers based on a user-provided query, filters for papers with non-academic authors affiliated with pharmaceutical/biotech companies, and exports the results to a CSV file.

## 📁 Project Structure

get-papers-list/

├──src
   
    ├──get_papers_list

       |-exportCsv.py
       |-main.py
       |-utils.py

├──poetry.lock

├──pyproject.toml

├──Readme.md

## 🚀 How to Install and Run

### 1. Clone the Repository
git clone https://github.com/your-username/get-papers-list.git

cd get-papers-list

### 2. Instal Dependecies
Poetry install

### 3. Run the program
poetry run get-papers-list "your-search-query" 
#### Optional
--file: Output CSV filename (default: results.csv)

--debug: Print detailed debugging info

#### Example
poetry run get-papers-list "covid vaccine" --file covid.csv --debug

## 🧰 Tools & Library used

Typer — For building the command-line interface

Requests — For HTTP requests to PubMed API

Poetry — Dependency management and packaging

LLM Model - Chatgpt

