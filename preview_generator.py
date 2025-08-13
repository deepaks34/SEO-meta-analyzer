import streamlit as st
from urllib.parse import urlparse
import re

class PreviewGenerator:
    def __init__(self, meta_tags, url, open_graph=None, twitter_card=None):
        self.meta_tags = meta_tags
        self.url = url
        self.open_graph = open_graph or {}
        self.twitter_card = twitter_card or {}
        self.domain = urlparse(url).netloc
    
    def generate_google_preview(self):
        """Generate Google search result preview"""
        
        # Get title (prefer meta title, fallback to og:title)
        title = self.meta_tags.get('title', self.open_graph.get('og:title', 'Untitled Page'))
        
        # Get description (prefer meta description, fallback to og:description)
        description = self.meta_tags.get('description', self.open_graph.get('og:description', 'No description available'))
        
        # Truncate title and description for Google display
        display_title = title[:60] + '...' if len(title) > 60 else title
        display_description = description[:160] + '...' if len(description) > 160 else description
        
        # Create Google-style preview
        st.markdown(
            f"""
            <div style="border: 1px solid #dadce0; border-radius: 8px; padding: 16px; margin: 10px 0; background: white;">
                <div style="color: #1a0dab; font-size: 18px; font-weight: normal; margin-bottom: 4px; text-decoration: none;">
                    {display_title}
                </div>
                <div style="color: #006621; font-size: 14px; margin-bottom: 4px;">
                    {self.url}
                </div>
                <div style="color: #4d5156; font-size: 14px; line-height: 1.4;">
                    {display_description}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )
        
        # Show analysis
        col1, col2 = st.columns(2)
        with col1:
            title_len = len(title)
            if title_len > 60:
                st.warning(f"Title will be truncated (currently {title_len} chars)")
            else:
                st.success(f"Title length OK ({title_len} chars)")
        
        with col2:
            desc_len = len(description)
            if desc_len > 160:
                st.warning(f"Description will be truncated (currently {desc_len} chars)")
            else:
                st.success(f"Description length OK ({desc_len} chars)")
    
    def generate_facebook_preview(self):
        """Generate Facebook share preview"""
        
        # Get Open Graph data with fallbacks
        title = self.open_graph.get('og:title', self.meta_tags.get('title', 'Untitled Page'))
        description = self.open_graph.get('og:description', self.meta_tags.get('description', 'No description available'))
        image_url = self.open_graph.get('og:image', '')
        site_name = self.open_graph.get('og:site_name', self.domain)
        
        # Truncate for Facebook display
        display_title = title[:100] + '...' if len(title) > 100 else title
        display_description = description[:300] + '...' if len(description) > 300 else description
        
        # Create Facebook-style preview
        st.markdown(
            f"""
            <div style="border: 1px solid #dadde1; border-radius: 8px; margin: 10px 0; background: white; overflow: hidden;">
                {f'<div style="height: 200px; background: #f0f2f5; display: flex; align-items: center; justify-content: center; color: #65676b;">📷 Image: {image_url[:50]}...</div>' if image_url else '<div style="height: 200px; background: #f0f2f5; display: flex; align-items: center; justify-content: center; color: #65676b;">No image specified</div>'}
                <div style="padding: 12px;">
                    <div style="color: #606770; font-size: 12px; text-transform: uppercase; margin-bottom: 4px;">
                        {site_name}
                    </div>
                    <div style="color: #1d2129; font-size: 16px; font-weight: 600; margin-bottom: 4px;">
                        {display_title}
                    </div>
                    <div style="color: #606770; font-size: 14px; line-height: 1.3;">
                        {display_description}
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )
        
        # Show Open Graph analysis
        if not self.open_graph.get('og:image'):
            st.warning("⚠️ No og:image specified - Facebook posts will have limited visual appeal")
        if not self.open_graph.get('og:title'):
            st.warning("⚠️ No og:title specified - using page title as fallback")
        if not self.open_graph.get('og:description'):
            st.warning("⚠️ No og:description specified - using meta description as fallback")
        
        if self.open_graph.get('og:image') and self.open_graph.get('og:title') and self.open_graph.get('og:description'):
            st.success("✅ All essential Open Graph tags are present")
    
    def generate_twitter_preview(self):
        """Generate Twitter card preview"""
        
        # Get Twitter Card data with fallbacks
        card_type = self.twitter_card.get('twitter:card', 'summary')
        title = self.twitter_card.get('twitter:title', self.open_graph.get('og:title', self.meta_tags.get('title', 'Untitled Page')))
        description = self.twitter_card.get('twitter:description', self.open_graph.get('og:description', self.meta_tags.get('description', 'No description available')))
        image_url = self.twitter_card.get('twitter:image', self.open_graph.get('og:image', ''))
        
        # Truncate for Twitter display
        display_title = title[:70] + '...' if len(title) > 70 else title
        display_description = description[:200] + '...' if len(description) > 200 else description
        
        # Create Twitter-style preview
        st.markdown(
            f"""
            <div style="border: 1px solid #cfd9de; border-radius: 16px; margin: 10px 0; background: white; overflow: hidden;">
                {f'<div style="height: 200px; background: #f7f9fa; display: flex; align-items: center; justify-content: center; color: #536471;">📷 Image: {image_url[:50]}...</div>' if image_url else '<div style="height: 200px; background: #f7f9fa; display: flex; align-items: center; justify-content: center; color: #536471;">No image specified</div>'}
                <div style="padding: 12px;">
                    <div style="color: #0f1419; font-size: 15px; font-weight: 700; margin-bottom: 2px;">
                        {display_title}
                    </div>
                    <div style="color: #536471; font-size: 15px; line-height: 1.3; margin-bottom: 2px;">
                        {display_description}
                    </div>
                    <div style="color: #536471; font-size: 15px;">
                        🔗 {self.domain}
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )
        
        # Show Twitter Card analysis
        if not self.twitter_card.get('twitter:card'):
            st.warning("⚠️ No twitter:card specified - using summary card as default")
        else:
            st.info(f"📱 Card type: {card_type}")
        
        if not self.twitter_card.get('twitter:image') and not self.open_graph.get('og:image'):
            st.warning("⚠️ No image specified for Twitter - tweets will have limited visual appeal")
        
        if card_type == 'summary_large_image' and image_url:
            st.info("💡 Using large image format - ensure image is at least 300x157px")
        elif card_type == 'summary' and image_url:
            st.info("💡 Using summary format - square images work best")
        
        if self.twitter_card.get('twitter:title') and self.twitter_card.get('twitter:description'):
            st.success("✅ Twitter-specific meta tags are present")
        elif title and description:
            st.info("ℹ️ Using fallback values from Open Graph or meta tags")
