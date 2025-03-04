# Automated Analysis of Security Blogs with Language Models

This project scrapes security blogs periodically, processes them using Language Models, and exports the analysis results into JSON format. It is designed to extract key information about malware and cyber threats from security blog posts and map them to the MITRE ATT&CK framework.

## Features

*   **Scrapes Latest Security Blog Articles:** Fetches the latest articles from Malpedia's RSS feed.
*   **Processes Blogs with Language Models:** Uses OpenAI's models to extract threat information and map techniques to MITRE ATT&CK.
*   **Saves Output to JSON:** Exports extracted information and MITRE ATT&CK mappings into JSON files, organized by blog post.
*   **Dockerized Deployment:**  Easily deployable and runnable using Docker.
*   **Centralized Configuration:**  Configuration parameters are managed through `config.json` file.
*   **Logging:**  Logs application activity to `app.log` with configurable log level.
*   **Processed URL Tracking:**  Keeps track of processed URLs in `processed_urls.json` to avoid reprocessing.

## Configuration

The application is configured via the `config.json` file located in the project root. This file allows you to customize various settings such as API keys, file paths, and logging level.

**`config.json` Structure:**
```json
{
  "openai_api_key": "YOUR_API_KEY",
  "openai_api_endpoint": "https://api.openai.com/v1/chat/completions",
  "output_file_path": "processed_blogs",
  "info_prompt_file_path": "malware_scraper/prompts/info_prompt.txt",
  "mitre_prompt_file_path": "malware_scraper/prompts/mitre_prompt.txt",
  "log_level": "INFO",
  "allowed_sources_file_path": "allowed_sources.json" 
}
```

-   **`openai_api_key`**:  Your OpenAI API key. **Required**.
-   `openai_api_endpoint`:  OpenAI API endpoint URL. Default: `https://api.openai.com/v1/chat/completions`.
-   `output_file_path`:  Directory where processed blog output files will be saved. Default: `processed_blogs`.
-   `info_prompt_file_path`:  Path to the prompt file used for extracting general threat information. Default: `malware_scraper/prompts/info_prompt.txt`.
-   `mitre_prompt_file_path`: Path to the prompt file used for MITRE ATT&CK mapping. Default: `malware_scraper/prompts/mitre_prompt.txt`.
-   `log_level`:  Default logging level for the application (`DEBUG`, `INFO`, `WARNING`, `ERROR`, `CRITICAL`). Default: `INFO`.
-   `allowed_sources_file_path`: Path to the allowed sources JSON file (currently not used). Default: `allowed_sources.json`.


## Deployment

There are two main ways to deploy and run this application: directly using Python, or using Docker.

### 1. Python Deployment (Directly on your System)

1.  **Clone this repository:**
    ```bash
    git clone <repository_url>
    cd bachelor-thesis
    ```
2.  **Install Python Requirements:**
    ```bash
    pip install -r requirements.txt
    ```
3.  **Configure via `config.json`:**
    *   Modify the `config.json` file in the `bachelor-thesis` directory to set your OpenAI API key and other configurations.

### 2. Docker Deployment

1.  **Clone this repository:**
    ```bash
    git clone <repository_url>
    cd bachelor-thesis
    ```
2.  **Build and Run with Docker Compose:**
    ```bash
    docker-compose up --build -d
    ```
    This command builds the Docker image and starts the container in detached mode. Ensure you have Docker Desktop running.
    *   **Configuration**:  For Docker deployment, you should configure the application by modifying the `config.json` file in your local repository. The Docker container will use this configuration. For sensitive information like API keys, consider using Docker secrets or environment variables (not yet implemented in this README).

## Usage

### Running with Python (Directly on your System)

*   **Prerequisites:** Python 3.9 or higher is required. Ensure you have installed the requirements and configured `config.json` as described in the Deployment section.
*   **Command:**
    ```bash
    python main.py [options]
    ```
*   **Default Execution:**
    ```bash
    python main.py
    ```
    This will run the script with configurations from `config.json`, processing new blog posts from the Malpedia RSS feed and saving the output to the directory specified in `config.json` (`processed_blogs` by default).

### Running with Docker

The Docker container runs the application automatically using the configuration from `config.json`. To interact with the running application:

*   **View Logs:**
    ```bash
    docker-compose logs app
    ```
    This command shows the logs of the `app` service.

*   **Restart the Application:**
    ```bash
    docker-compose restart app
    ```
    Restarts the Docker container.

*   **Run with Specific Parameters (using command-line overrides):**
    You can override configurations from `config.json` by using command-line arguments with `docker-compose run app`:
    ```bash
    docker-compose run app python main.py --output-file different_output --log-level DEBUG
    ```
    This will run a new container, overriding the `output_file_path` and `log_level` settings from `config.json` with the provided command-line values.

### Command Line Arguments

The `main.py` script accepts the following command-line arguments to override configurations from `config.json`:

| Argument                      | Description                                                   | Default Value (from `config.json`)                                                    |
| ----------------------------- | ------------------------------------------------------------- | --------------------------------------------------------------------------------------- |
| `-h, --help`                  | Show help message and exit                                    | N/A                                                                                     |
| `--output-file OUTPUT`        | Location for the output files                                 | Value of `output_file_path` in `config.json` (`processed_blogs` default)                 |
| `--info-prompt-file INFO`     | Location for the prompt for the AI to extract info            | Value of `info_prompt_file_path` in `config.json` (`malware_scraper/prompts/info_prompt.txt` default) |
| `--mitre-prompt-file MITRE`   | Location for the prompt for the AI to map to MITRE ATT&CK     | Value of `mitre_prompt_file_path` in `config.json` (`malware_scraper/prompts/mitre_prompt.txt` default) |
| `--debug`                     | Enable debug logging                                          | `True` if `log_level` in `config.json` is set to `DEBUG`, `False` otherwise (`INFO` default)         |

### Output Files

*   `processed_urls.json`:  Keeps track of processed URLs.
*   `app.log`:  Log file for application events.
*   `processed_blogs/`:  Default output directory (configurable in `config.json`).
    *   `processed_blogs/[blog_name]/info_[blog_name].json`: Info JSON file.
    *   `processed_blogs/[blog_name]/mitre_[blog_name].json`: MITRE JSON file.
    *   `processed_blogs/[blog_name]/image_[blog_name].png`: Threat image (if generated).

---
