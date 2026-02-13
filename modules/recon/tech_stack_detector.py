import requests
from bs4 import BeautifulSoup
from utils.logger import log_info, log_error

class TechStackDetector:
    def __init__(self, target):
        self.target = target

    def detect(self):
        """
        Detects technology stack using basic fingerprinting.
        """
        log_info(f"Detecting tech stack for {self.target}...")
        findings = {
            "cms": [],
            "javascript_libraries": [],
            "web_server": "Unknown", # Can be redundant but good to double check
            "robots_txt": False,
            "sitemap_xml": False
        }
        
        try:
             # Ensure target has protocol
            if not self.target.startswith("http"):
                 url = "http://" + self.target
            else:
                url = self.target
            
            response = requests.get(url, timeout=10)
            soup = BeautifulSoup(response.text, 'html.parser')

            # Basic CMS Detection
            meta_generator = soup.find("meta", attrs={"name": "generator"})
            if meta_generator:
                content = meta_generator.get("content", "")
                if "WordPress" in content:
                    findings["cms"].append("WordPress")
                elif "Joomla" in content:
                    findings["cms"].append("Joomla")
                elif "Drupal" in content:
                    findings["cms"].append("Drupal")

            # Check for common CMS paths/files if meta tag missing (simplified)
            if "wp-content" in response.text:
                 if "WordPress" not in findings["cms"]:
                     findings["cms"].append("WordPress (inferred)")

            # Javascript Libraries (very basic check)
            scripts = soup.find_all("script", src=True)
            for script in scripts:
                src = script['src']
                if "jquery" in src:
                    findings["javascript_libraries"].append("jQuery")
                elif "react" in src:
                     findings["javascript_libraries"].append("React")
                elif "vue" in src:
                     findings["javascript_libraries"].append("Vue.js")
                elif "bootstrap" in src:
                     findings["javascript_libraries"].append("Bootstrap")

            findings["javascript_libraries"] = list(set(findings["javascript_libraries"]))

            # Robots.txt
            try:
                robots_response = requests.get(url + "/robots.txt", timeout=5)
                if robots_response.status_code == 200:
                    findings["robots_txt"] = True
            except:
                pass

             # Sitemap.xml
            try:
                sitemap_response = requests.get(url + "/sitemap.xml", timeout=5)
                if sitemap_response.status_code == 200:
                    findings["sitemap_xml"] = True
            except:
                pass
            
            log_info(f"Detected CMS: {findings['cms']}")
            return findings

        except Exception as e:
            log_error(f"Tech stack detection failed: {e}")
            return {"error": str(e)}
