# xdev.blog-scraper
Blog scraper scrape periodically security blogs and export it into JSON format

This script loads the blog URLs from the Malpedia's latest RSS feed, filter the ones approved by the Legal department, process them using OpenAI and saves the information about malware into a json file.

## Deployment
1. Clone this repository
2. Install the requirements from the 'xdev.blog-scraper' directory: 'pip install -r requirements.txt'
3. In the file '.env' fill in your OpenAI API key and endpoint URL (however, the default URL is set)
4. Optional: you may add more blog sources approved by legal in the 'config.json' file. Open the file and add the new sources to the 'allowed_sources' list

## Usage
This script needs Python 3.12 to run
The default directory where the information is stored is 'processed_blogs'
The default path to the prompt is 'malware_scraper/prompts/extract_info_prompt.txt'

The script generates 'processed_urls.json' where are already processed URLs stored
The script records logs in the 'app.log'

### Command line arguments

| Argument                      | Description                                                   |
| ----------------------------- | ------------------------------------------------------------- |
| -h, --help                    | show help message and exit                                    |
| --output-file OUTPUT          | location for the output files                                 |
| --prompt-file PROMPT          | location for the prompt for the AI                            |    


### Examples

'python3 main.py --output-file out --prompt-file malware_scraper/prompts/extract_info_prompt.txt'