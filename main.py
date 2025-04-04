import argparse
import logging
import os
import urllib.parse

from typing import List

from malpedia_rss_scraper import malpedia_rss_scraper
from malware_scraper import json_utils, latest_urls_processor


def setup_logging(debug: bool) -> None:
    file_level = logging.DEBUG if debug else logging.INFO
    console_level = logging.INFO

    logger = logging.getLogger()
    logger.setLevel(logging.DEBUG)

    formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s', datefmt='%Y-%m-%d %H:%M:%S')

    console_handler = logging.StreamHandler()
    console_handler.setLevel(console_level)
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    file_handler = logging.FileHandler(os.path.join('.', 'app.log'), encoding='utf-8')
    file_handler.setLevel(file_level)
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)


def get_main_domain(url: str) -> str:
    url = url.replace("http://", "https://")
    if not url.startswith("https://"):
        url = "https://" + url
    parsed_url = urllib.parse.urlparse(url)
    domain_parts = parsed_url.netloc.split('.')
    if len(domain_parts) > 2:
        main_domain = '.'.join(domain_parts[-2:])
    else:
        main_domain = parsed_url.netloc
    if main_domain.startswith('www.'):
        main_domain = main_domain[4:]
    return main_domain


def filter_urls(urls: List[str], allowed_sources: List[str]) -> List[str]:
    filtered_urls = []
    
    for url in urls:
        main_domain = get_main_domain(url)
        for source in allowed_sources:
            if main_domain == source:
                filtered_urls.append(url)
                break

    return filtered_urls


def main(output_file: str, info_prompt_file: str, mitre_prompt_file: str, merge_prompt_file: str, debug: bool = False) -> None:
    setup_logging(debug)
    urls = malpedia_rss_scraper.get_latest_articles()
    #allowed_sources = json_utils.read_json("config.json")["allowed_sources"]
    #filtered_urls = filter_urls(urls, allowed_sources)
    #urls = [ "https://www.lookout.com/threat-intelligence/article/lookout-discovers-new-spyware-by-north-korean-apt37", "https://gootloader.wordpress.com/2025/03/31/gootloader-returns-malware-hidden-in-google-ads-for-legal-documents/"]
    if urls:
        latest_urls_processor.process_latest_urls(urls, output_file, info_prompt_file, mitre_prompt_file, merge_prompt_file)
    else:
        logging.info("No new blogs found.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Process URLs from Malpedia latest RSS feed.")
    parser.add_argument('--output-file', type=str, default='processed_blogs', help='Path to the output file.')
    parser.add_argument('--info-prompt-file', type=str, default='./malware_scraper/prompts/info_prompt.txt', help='Path to the prompt to extract information.')
    parser.add_argument('--mitre-prompt-file', type=str, default='./malware_scraper/prompts/mitre_prompt.txt', help='Path to the prompt to map to MITRE ATT&CK.')
    parser.add_argument('--merge-prompt-file', type=str, default='./malware_scraper/prompts/merge_prompt.txt', help='Path to the prompt to merge the reports.')
    parser.add_argument('--debug', action='store_true', help='Enable debug logging.')

    args = parser.parse_args()

    main(args.output_file, args.info_prompt_file, args.mitre_prompt_file, args.merge_prompt_file, args.debug)
