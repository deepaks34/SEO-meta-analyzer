import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
import re

class SEOAnalyzer:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        })
    
    def analyze_website(self, url):
        """
        Analyze a website's SEO meta tags and return comprehensive results
        """
        try:
            # Fetch the webpage
            response = self.session.get(url, timeout=10)
            response.raise_for_status()
            
            # Parse HTML
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Extract meta tags
            meta_tags = self.extract_meta_tags(soup)
            open_graph = self.extract_open_graph(soup)
            twitter_card = self.extract_twitter_card(soup)
            
            # Generate recommendations
            recommendations = self.generate_recommendations(meta_tags, open_graph, twitter_card)
            
            return {
                'meta_tags': meta_tags,
                'open_graph': open_graph,
                'twitter_card': twitter_card,
                'recommendations': recommendations,
                'url': url
            }
            
        except requests.exceptions.RequestException as e:
            raise Exception(f"Failed to fetch website: {str(e)}")
        except Exception as e:
            raise Exception(f"Analysis failed: {str(e)}")
    
    def extract_meta_tags(self, soup):
        """Extract basic meta tags from the webpage"""
        meta_tags = {}
        
        # Title tag
        title_tag = soup.find('title')
        if title_tag:
            meta_tags['title'] = title_tag.get_text().strip()
        
        # Meta description
        desc_tag = soup.find('meta', attrs={'name': 'description'})
        if desc_tag:
            meta_tags['description'] = desc_tag.get('content', '').strip()
        
        # Meta keywords
        keywords_tag = soup.find('meta', attrs={'name': 'keywords'})
        if keywords_tag:
            meta_tags['keywords'] = keywords_tag.get('content', '').strip()
        
        # Robots meta tag
        robots_tag = soup.find('meta', attrs={'name': 'robots'})
        if robots_tag:
            meta_tags['robots'] = robots_tag.get('content', '').strip()
        
        # Viewport
        viewport_tag = soup.find('meta', attrs={'name': 'viewport'})
        if viewport_tag:
            meta_tags['viewport'] = viewport_tag.get('content', '').strip()
        
        # Canonical URL
        canonical_tag = soup.find('link', attrs={'rel': 'canonical'})
        if canonical_tag:
            meta_tags['canonical'] = canonical_tag.get('href', '').strip()
        
        # Author
        author_tag = soup.find('meta', attrs={'name': 'author'})
        if author_tag:
            meta_tags['author'] = author_tag.get('content', '').strip()
        
        return meta_tags
    
    def extract_open_graph(self, soup):
        """Extract Open Graph meta tags"""
        og_tags = {}
        
        og_properties = [
            'og:title', 'og:description', 'og:image', 'og:url', 'og:type',
            'og:site_name', 'og:locale', 'og:image:width', 'og:image:height'
        ]
        
        for prop in og_properties:
            tag = soup.find('meta', attrs={'property': prop})
            if tag:
                og_tags[prop] = tag.get('content', '').strip()
        
        return og_tags
    
    def extract_twitter_card(self, soup):
        """Extract Twitter Card meta tags"""
        twitter_tags = {}
        
        twitter_properties = [
            'twitter:card', 'twitter:site', 'twitter:creator', 'twitter:title',
            'twitter:description', 'twitter:image', 'twitter:image:alt'
        ]
        
        for prop in twitter_properties:
            tag = soup.find('meta', attrs={'name': prop})
            if tag:
                twitter_tags[prop] = tag.get('content', '').strip()
        
        return twitter_tags
    
    def generate_recommendations(self, meta_tags, open_graph, twitter_card):
        """Generate SEO recommendations based on best practices"""
        recommendations = []
        
        # Title tag analysis
        if 'title' in meta_tags:
            title = meta_tags['title']
            title_len = len(title)
            
            if title_len == 0:
                recommendations.append({
                    'tag': 'Title',
                    'status': 'error',
                    'message': 'Title tag is empty',
                    'recommendation': 'Add a descriptive title with your primary keyword (50-60 characters)'
                })
            elif title_len < 30:
                recommendations.append({
                    'tag': 'Title',
                    'status': 'warning',
                    'message': f'Title is too short ({title_len} characters)',
                    'recommendation': 'Consider expanding your title to 50-60 characters for better SEO'
                })
            elif title_len > 60:
                recommendations.append({
                    'tag': 'Title',
                    'status': 'warning',
                    'message': f'Title might be truncated in search results ({title_len} characters)',
                    'recommendation': 'Keep title under 60 characters to avoid truncation'
                })
            else:
                recommendations.append({
                    'tag': 'Title',
                    'status': 'success',
                    'message': f'Title length is optimal ({title_len} characters)'
                })
        else:
            recommendations.append({
                'tag': 'Title',
                'status': 'error',
                'message': 'Title tag is missing',
                'recommendation': 'Add a title tag with your primary keyword (50-60 characters)'
            })
        
        # Meta description analysis
        if 'description' in meta_tags:
            desc = meta_tags['description']
            desc_len = len(desc)
            
            if desc_len == 0:
                recommendations.append({
                    'tag': 'Meta Description',
                    'status': 'error',
                    'message': 'Meta description is empty',
                    'recommendation': 'Add a compelling description with call-to-action (150-160 characters)'
                })
            elif desc_len < 120:
                recommendations.append({
                    'tag': 'Meta Description',
                    'status': 'warning',
                    'message': f'Meta description is too short ({desc_len} characters)',
                    'recommendation': 'Expand to 150-160 characters for better click-through rates'
                })
            elif desc_len > 160:
                recommendations.append({
                    'tag': 'Meta Description',
                    'status': 'warning',
                    'message': f'Meta description might be truncated ({desc_len} characters)',
                    'recommendation': 'Keep under 160 characters to avoid truncation in search results'
                })
            else:
                recommendations.append({
                    'tag': 'Meta Description',
                    'status': 'success',
                    'message': f'Meta description length is optimal ({desc_len} characters)'
                })
        else:
            recommendations.append({
                'tag': 'Meta Description',
                'status': 'error',
                'message': 'Meta description is missing',
                'recommendation': 'Add a meta description with compelling copy and call-to-action'
            })
        
        # Viewport analysis
        if 'viewport' not in meta_tags:
            recommendations.append({
                'tag': 'Viewport',
                'status': 'warning',
                'message': 'Viewport meta tag is missing',
                'recommendation': 'Add viewport meta tag for mobile responsiveness'
            })
        else:
            recommendations.append({
                'tag': 'Viewport',
                'status': 'success',
                'message': 'Viewport meta tag is present'
            })
        
        # Open Graph analysis
        required_og = ['og:title', 'og:description', 'og:image', 'og:url']
        missing_og = [tag for tag in required_og if tag not in open_graph]
        
        if missing_og:
            recommendations.append({
                'tag': 'Open Graph',
                'status': 'warning',
                'message': f'Missing Open Graph tags: {", ".join(missing_og)}',
                'recommendation': 'Add missing Open Graph tags for better social media sharing'
            })
        else:
            recommendations.append({
                'tag': 'Open Graph',
                'status': 'success',
                'message': 'All essential Open Graph tags are present'
            })
        
        # Twitter Card analysis
        if 'twitter:card' not in twitter_card:
            recommendations.append({
                'tag': 'Twitter Card',
                'status': 'warning',
                'message': 'Twitter Card meta tag is missing',
                'recommendation': 'Add Twitter Card tags for better Twitter sharing experience'
            })
        else:
            recommendations.append({
                'tag': 'Twitter Card',
                'status': 'success',
                'message': 'Twitter Card is configured'
            })
        
        # Canonical URL analysis
        if 'canonical' not in meta_tags:
            recommendations.append({
                'tag': 'Canonical URL',
                'status': 'warning',
                'message': 'Canonical URL is missing',
                'recommendation': 'Add canonical URL to prevent duplicate content issues'
            })
        else:
            recommendations.append({
                'tag': 'Canonical URL',
                'status': 'success',
                'message': 'Canonical URL is set'
            })
        
        return recommendations
