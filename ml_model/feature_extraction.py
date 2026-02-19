import re
from urllib.parse import urlparse
import ipaddress
import requests
from bs4 import BeautifulSoup
import tldextract
import whois
from datetime import datetime

def get_url_length(url):
    return 1 if len(url) >= 54 else 0

def has_shortening_service(url):
    pattern = r"bit\.ly|goo\.gl|shorte\.st|go2l\.ink|x\.co|ow\.ly|t\.co|tinyurl|tr\.im|is\.gd|cli\.gs|" \
              r"yfrog\.com|migre\.me|ff\.im|tiny\.cc|url4\.eu|twit\.ac|su\.pr|twurl\.nl|snipurl\.com|" \
              r"short\.to|BudURL\.com|ping\.fm|post\.ly|Just\.as|bkite\.com|snipr\.com|fic\.kr|loopt\.us|" \
              r"doiop\.com|short\.ie|kl\.am|wp\.me|rubyurl\.com|om\.ly|to\.ly|bit\.do|t\.co|lnkd\.in|db\.tt|" \
              r"qr\.ae|adf\.ly|goo\.gl|bitly\.com|cur\.lv|tinyurl\.com|ow\.ly|bit\.ly|ity\.im|q\.gs|is\.gd|" \
              r"po\.st|bc\.vc|twitthis\.com|u\.to|j\.mp|buzurl\.com|cutt\.us|u\.bb|yourls\.org|x\.co|" \
              r"prettylinkpro\.com|scrnch\.me|filoops\.info|vzturl\.com|qr\.net|1url\.com|tweez\.me|v\.gd|" \
              r"tr\.im|link\.zip\.net"
    match = re.search(pattern, url)
    return 1 if match else 0

def has_ip_address(url):
    try:
        ipaddress.ip_address(url)
        return 1
    except:
        return 0

def has_at_symbol(url):
    return 1 if "@" in url else 0

def double_slash_redirect(url):
    return 1 if url.rfind('//') > 7 else 0

def prefix_suffix(url):
    domain = urlparse(url).netloc
    return 1 if '-' in domain else 0

def get_sub_domains(url):
    domain = urlparse(url).netloc
    if domain.count('.') > 2:
        return 1
    return 0

def get_ssl_state(url):
    return 0 if url.startswith('https') else 1  # 1 indicates suspicious/phishing for this feature in some datasets, let's stick to 1=bad, 0=good/neutral convention or vice versa. 
    # Usually: 1 = Phishing, 0 = Legitimate, -1 = Suspicious. 
    # Let's standardize: 1 = Phishing Feature Present, 0 = Safe.
    # So if HTTPS is missing, return 1.

def domain_registration_length(domain):
    try:
        w = whois.whois(domain)
        expiration_date = w.expiration_date
        if isinstance(expiration_date, list):
            expiration_date = expiration_date[0]
        creation_date = w.creation_date
        if isinstance(creation_date, list):
            creation_date = creation_date[0]
            
        if expiration_date and creation_date:
            age = (expiration_date - creation_date).days
            return 1 if age / 365 <= 1 else 0 # Warning if domain expires under a year
        return 1
    except:
        return 1 # Treat error as suspicious

def extract_features(url):
    try:
        # Prepend http if missing to parse correctly
        if not url.startswith('http'):
            url = "http://" + url
            
        parsed = urlparse(url)
        features = []

        # 1. URL Length
        features.append(get_url_length(url))
        # 2. Shortening Service
        features.append(has_shortening_service(url))
        # 3. IP Address
        features.append(has_ip_address(parsed.netloc))
        # 4. @ Symbol
        features.append(has_at_symbol(url))
        # 5. Double Slash Redirect
        features.append(double_slash_redirect(url))
        # 6. Prefix/Suffix
        features.append(prefix_suffix(url))
        # 7. Sub Domains
        features.append(get_sub_domains(url))
        # 8. SSL State (HTTPS)
        features.append(1 if parsed.scheme != 'https' else 0)
        
        # Domain based (expensive, maybe skip for real-time demo speed or mock)
        # For this prototype, we will rely on content analysis for the rest
        
        # Fetch Content Features (if reachable)
        try:
            response = requests.get(url, timeout=3)
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # 9. iFrame
            if soup.find('iframe'):
                features.append(1)
            else:
                features.append(0)
                
            # 10. MouseOver status bar
            if response.text and 'onmouseover' in response.text.lower():
                 features.append(1)
            else:
                 features.append(0)
                 
            # 11. Right Click Disable
            if response.text and 'event.button==2' in response.text:
                features.append(1)
            else:
                features.append(0)
                
        except:
             # If unreachable, assume suspicious or just fill 1s
             features.extend([1, 1, 1])

        return features

    except Exception as e:
        print(f"Error extracting features: {e}")
        return [0] * 11 # Return neutral features on error
