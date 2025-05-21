# Automated Analysis of Security Blogs with Language Models

This project scrapes security blogs periodically, processes them using Language Models, and exports the analysis results into JSON format. It is designed to extract key information about malware and cyber threats from security blog posts and map them to the MITRE ATT&CK framework.

## Features

*   **Scrapes Latest Security Blog Articles:** Fetches the latest articles from Malpedia's RSS feed.
*   **Processes Blogs with Language Models:** Uses OpenAI's models to extract threat information and map techniques to MITRE ATT&CK.
*   **Saves Output to JSON:** Exports extracted information and MITRE ATT&CK mappings into JSON files, organized by blog post.
*   **Dockerized Deployment:**  Easily deployable and runnable using Docker.
*   **Logging:**  Logs application activity to `app.log` for monitoring and debugging.
*   **Processed URL Tracking:**  Keeps track of processed URLs in `processed_urls.json` to avoid reprocessing.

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
3.  **Configure OpenAI API Key:**
    *   Create a `.env` file in the `bachelor-thesis/malware_scraper` directory.
    *   Add your OpenAI API key and endpoint URL to the `.env` file. For example:
        ```
        OPENAI_API_KEY=your_openai_api_key_here
        OPENAI_API_ENDPOINT=https://api.openai.com/v1/chat/completions # (Default URL, optional to set)
        ```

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

## Usage

### Running with Python (Directly on your System)

*   **Prerequisites:** Python 3.9 or higher is required. Ensure you have installed the requirements as described in the Deployment section.
*   **Command:**
    ```bash
    python main.py [options]
    ```
*   **Default Execution:**
    ```bash
    python main.py
    ```
    This will run the script with default settings, processing new blog posts from the Malpedia RSS feed and saving the output to the `processed_blogs` directory.

### Running with Docker

The Docker container runs the application automatically. To interact with the running application:

*   **View Logs:**
    ```bash
    docker-compose logs app
    ```
    This command shows the logs of the `app` service, allowing you to monitor the application's progress.

*   **Restart the Application:**
    ```bash
    docker-compose restart app
    ```
    Restarts the Docker container, effectively restarting the application.

*   **Run with Specific Parameters (using `docker-compose run`):**
    To run the application with specific command-line arguments using Docker, use the `docker-compose run` command to override the default command:
    ```bash
    docker-compose run app python main.py --output-file different_output --info-prompt-file malware_scraper/prompts/info_prompt.txt --mitre-prompt-file malware_scraper/prompts/mitre_prompt.txt
    ```
    Replace the parameters with your desired values. This command will run a new container with the specified parameters without changing the default configuration in `docker-compose.yml`.

### Command Line Arguments

The `main.py` script accepts the following command-line arguments:

| Argument                      | Description                                                   | Default Value                                                    |
| ----------------------------- | ------------------------------------------------------------- | ---------------------------------------------------------------- |
| `-h, --help`                  | Show help message and exit                                    | N/A                                                              |
| `--output-file OUTPUT`        | Location for the output files                                 | `processed_blogs`                                                |
| `--info-prompt-file INFO`     | Location for the prompt for the AI to extract info            | `malware_scraper/prompts/info_prompt.txt`                       |
| `--mitre-prompt-file MITRE`   | Location for the prompt for the AI to map to MITRE ATT&CK     | `malware_scraper/prompts/mitre_prompt.txt`                      |
| `--debug`                     | Enable debug logging                                          | `False`                                                          |

### Allowed Sources Configuration

The script uses the `allowed_sources.json` file to filter the RSS feed entries. Only URLs from sources listed in this JSON file will be processed. This allows you to control which blogs the scraper fetches articles from.

To process all URLs from the RSS feed without filtering, you can modify the `main.py` file. Comment out lines 63 and 64 (loading and applying the filter) and change line 65 from `if filtered_urls:` to `if urls:`.

### Output Files

*   `processed_urls.json`:  Keeps track of URLs that have already been processed to prevent reprocessing.
*   `app.log`:  Log file for application events, including errors and informational messages.
*   `processed_blogs/`:  Default directory for output JSON files, organized into subdirectories by blog post title.
    *   `processed_blogs/[blog_name]/info_[blog_name].json`: JSON file containing extracted information about the threat.
    *   `processed_blogs/[blog_name]/mitre_[blog_name].json`: JSON file containing MITRE ATT&CK mappings.
    *   `processed_blogs/[blog_name]/image_[blog_name].png`:  Generated image representing the threat (if image generation is enabled and successful).

---
