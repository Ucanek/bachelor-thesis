import argparse
import json
import logging
import os

config = json_utils.read_json("config.json")

import urllib.parse

from typing import List

from malpedia_rss_scraper import malpedia_rss_scraper
from malware_scraper import json_utils, latest_urls_processor


def setup_logging(debug: bool) -> None:
    log_level_str = config.get("log_level", "INFO").upper()
    file_level = logging.DEBUG if debug else logging.getLevelName(log_level_str)
    console_level = logging.INFO # Keeping console_level as INFO for now, can be configurable later

    logger = logging.getLogger()
    logger.setLevel(logging.DEBUG)

    formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s', datefmt='%Y-%m-%d %H:%M:%S')

    console_handler = logging.StreamHandler()
    console_handler.setLevel(console_level)
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    file_handler = logging.FileHandler(os.path.join('.', 'app.log'))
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


def main(output_file_config: str, info_prompt_file_config: str, mitre_prompt_file_config: str, debug_config: bool = False) -> None:
    setup_logging(debug_config)
    urls = malpedia_rss_scraper.get_latest_articles()
    allowed_sources = json_utils.read_json("allowed_sources.json")["allowed_sources"] # keeping allowed_sources loading for now
    filtered_urls = filter_urls(urls, allowed_sources)
    if filtered_urls:
        latest_urls_processor.process_latest_urls(filtered_urls, output_file_config, info_prompt_file_config, mitre_prompt_file_config)
    else:
        logging.info("No new blogs found after filtering.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Process URLs from Malpedia latest RSS feed.")
    parser.add_argument('--output-file', type=str, default=config.get('output_file_path'), help=f"Path to the output file (default: {config.get('output_file_path')})")
    parser.add_argument('--info-prompt-file', type=str, default=config.get('info_prompt_file_path'), help=f"Path to the prompt for the AI to extract info (default: {config.get('info_prompt_file_path')})")
    parser.add_argument('--mitre-prompt-file', type=str, default=config.get('mitre_prompt_file_path'), help=f"Path to the prompt to map to MITRE ATT&CK (default: {config.get('mitre_prompt_file_path')})")
    parser.add_argument('--debug', action='store_true', default=config.get('log_level') == 'DEBUG', help=f"Enable debug logging (default: {config.get('log_level') == 'DEBUG'})") # default debug from config

    args = parser.parse_args()

    main(
        output_file_config=args.output_file,
        info_prompt_file_config=args.info_prompt_file,
        mitre_prompt_file_config=args.mitre_prompt_file,
        debug_config=args.debug
    )
