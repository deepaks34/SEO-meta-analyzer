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
        
        # Create mobile-optimized Google-style preview
        st.markdown(
            f"""
            <div style="
                border: 1px solid #dadce0; 
                border-radius: 12px; 
                padding: clamp(12px, 4vw, 20px); 
                margin: clamp(8px, 3vw, 16px) 0; 
                background: white;
                box-shadow: 0 2px 8px rgba(0,0,0,0.1);
                transition: box-shadow 0.3s ease;
                max-width: 100%;
                overflow: hidden;
                width: 100%;
                box-sizing: border-box;
            ">
                <div style="
                    color: #1a0dab; 
                    font-size: clamp(14px, 4vw, 20px); 
                    font-weight: 400; 
                    margin-bottom: clamp(4px, 2vw, 8px); 
                    text-decoration: none;
                    line-height: 1.3;
                    cursor: pointer;
                    word-wrap: break-word;
                    hyphens: auto;
                ">
                    {display_title}
                </div>
                <div style="
                    color: #006621; 
                    font-size: clamp(11px, 3vw, 14px); 
                    margin-bottom: clamp(4px, 2vw, 8px);
                    word-break: break-all;
                    font-family: arial, sans-serif;
                    line-height: 1.2;
                ">
                    {self.url}
                </div>
                <div style="
                    color: #4d5156; 
                    font-size: clamp(12px, 3.5vw, 14px); 
                    line-height: 1.4;
                    font-family: arial, sans-serif;
                    word-wrap: break-word;
                    hyphens: auto;
                ">
                    {display_description}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )
        
        # Show analysis with responsive layout
        col1, col2 = st.columns(2, gap="medium")
        with col1:
            title_len = len(title)
            if title_len > 60:
                st.warning(f"📏 Title will be truncated ({title_len} chars)")
            elif title_len < 30:
                st.info(f"📏 Title could be longer ({title_len} chars)")
            else:
                st.success(f"✅ Title length optimal ({title_len} chars)")
        
        with col2:
            desc_len = len(description)
            if desc_len > 160:
                st.warning(f"📏 Description will be truncated ({desc_len} chars)")
            elif desc_len < 120:
                st.info(f"📏 Description could be longer ({desc_len} chars)")
            else:
                st.success(f"✅ Description length optimal ({desc_len} chars)")
        
        # Additional insights
        st.markdown("---")
        st.markdown("**💡 Preview Insights:**")
        
        insights = []
        if len(title) > 60:
            insights.append("• Consider shortening your title to avoid truncation in search results")
        if len(description) > 160:
            insights.append("• Shorten your meta description to ensure full visibility")
        if not title:
            insights.append("• Add a compelling title tag to improve click-through rates")
        if not description:
            insights.append("• Add a meta description to control how your page appears in search results")
        
        if insights:
            for insight in insights:
                st.markdown(insight)
        else:
            st.success("🎉 Your Google preview looks great!")
    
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
        
        # Create mobile-optimized Facebook-style preview
        st.markdown(
            f"""
            <div style="
                border: 1px solid #dadde1; 
                border-radius: 12px; 
                margin: clamp(8px, 3vw, 16px) 0; 
                background: white; 
                overflow: hidden;
                box-shadow: 0 2px 8px rgba(0,0,0,0.1);
                transition: box-shadow 0.3s ease;
                max-width: 100%;
                width: 100%;
                box-sizing: border-box;
            ">
                {f'''<div style="
                    height: clamp(150px, 30vw, 200px); 
                    background: linear-gradient(135deg, #f0f2f5 0%, #e4e6ea 100%); 
                    display: flex; 
                    align-items: center; 
                    justify-content: center; 
                    color: #65676b;
                    font-size: clamp(12px, 3vw, 14px);
                    text-align: center;
                    padding: 20px;
                    word-break: break-all;
                ">📷 {image_url[:40]}{'...' if len(image_url) > 40 else ''}</div>''' if image_url else '''<div style="
                    height: clamp(150px, 30vw, 200px); 
                    background: linear-gradient(135deg, #f0f2f5 0%, #e4e6ea 100%); 
                    display: flex; 
                    flex-direction: column;
                    align-items: center; 
                    justify-content: center; 
                    color: #65676b;
                    font-size: clamp(12px, 3vw, 14px);
                    text-align: center;
                    padding: 20px;
                ">
                    <div style="font-size: clamp(20px, 5vw, 30px); margin-bottom: 8px;">📷</div>
                    <div>No image specified</div>
                </div>'''}
                <div style="padding: clamp(12px, 4vw, 16px);">
                    <div style="
                        color: #606770; 
                        font-size: clamp(9px, 2.5vw, 12px); 
                        text-transform: uppercase; 
                        margin-bottom: clamp(4px, 1.5vw, 6px);
                        font-weight: 600;
                        letter-spacing: 0.5px;
                        word-wrap: break-word;
                    ">
                        {site_name}
                    </div>
                    <div style="
                        color: #1d2129; 
                        font-size: clamp(13px, 3.5vw, 16px); 
                        font-weight: 600; 
                        margin-bottom: clamp(4px, 1.5vw, 6px);
                        line-height: 1.3;
                        word-wrap: break-word;
                        hyphens: auto;
                    ">
                        {display_title}
                    </div>
                    <div style="
                        color: #606770; 
                        font-size: clamp(11px, 3vw, 14px); 
                        line-height: 1.4;
                        word-wrap: break-word;
                        hyphens: auto;
                    ">
                        {display_description}
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )
        
        # Show Open Graph analysis with better formatting
        st.markdown("**📊 Facebook Optimization:**")
        
        missing_tags = []
        present_tags = []
        
        if not self.open_graph.get('og:image'):
            missing_tags.append("og:image - Visual content is crucial for engagement")
        else:
            present_tags.append("og:image")
            
        if not self.open_graph.get('og:title'):
            missing_tags.append("og:title - Using page title as fallback")
        else:
            present_tags.append("og:title")
            
        if not self.open_graph.get('og:description'):
            missing_tags.append("og:description - Using meta description as fallback")
        else:
            present_tags.append("og:description")
        
        if present_tags:
            st.success(f"✅ Present: {', '.join(present_tags)}")
            
        if missing_tags:
            for tag in missing_tags:
                st.warning(f"⚠️ Missing: {tag}")
        else:
            st.success("🎉 All essential Open Graph tags are optimized!")
    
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
        
        # Determine image height based on card type
        image_height = "250px" if card_type == "summary_large_image" else "180px"
        
        # Create mobile-optimized Twitter-style preview
        st.markdown(
            f"""
            <div style="
                border: 1px solid #cfd9de; 
                border-radius: 16px; 
                margin: clamp(8px, 3vw, 16px) 0; 
                background: white; 
                overflow: hidden;
                box-shadow: 0 2px 8px rgba(0,0,0,0.1);
                transition: box-shadow 0.3s ease;
                max-width: 100%;
                width: 100%;
                box-sizing: border-box;
            ">
                {f'''<div style="
                    height: clamp(150px, 25vw, {image_height}); 
                    background: linear-gradient(135deg, #f7f9fa 0%, #e1e8ed 100%); 
                    display: flex; 
                    flex-direction: column;
                    align-items: center; 
                    justify-content: center; 
                    color: #536471;
                    font-size: clamp(12px, 3vw, 14px);
                    text-align: center;
                    padding: 20px;
                    word-break: break-all;
                ">
                    <div style="font-size: clamp(16px, 4vw, 20px); margin-bottom: 8px;">📷</div>
                    <div>Image: {image_url[:35]}{'...' if len(image_url) > 35 else ''}</div>
                </div>''' if image_url else f'''<div style="
                    height: clamp(150px, 25vw, {image_height}); 
                    background: linear-gradient(135deg, #f7f9fa 0%, #e1e8ed 100%); 
                    display: flex; 
                    flex-direction: column;
                    align-items: center; 
                    justify-content: center; 
                    color: #536471;
                    font-size: clamp(12px, 3vw, 14px);
                    text-align: center;
                    padding: 20px;
                ">
                    <div style="font-size: clamp(20px, 5vw, 30px); margin-bottom: 8px;">📷</div>
                    <div>No image specified</div>
                </div>'''}
                <div style="padding: clamp(12px, 4vw, 16px);">
                    <div style="
                        color: #0f1419; 
                        font-size: clamp(13px, 3.5vw, 15px); 
                        font-weight: 700; 
                        margin-bottom: clamp(3px, 1vw, 4px);
                        line-height: 1.3;
                        word-wrap: break-word;
                        hyphens: auto;
                    ">
                        {display_title}
                    </div>
                    <div style="
                        color: #536471; 
                        font-size: clamp(12px, 3vw, 15px); 
                        line-height: 1.4; 
                        margin-bottom: clamp(6px, 2vw, 8px);
                        word-wrap: break-word;
                        hyphens: auto;
                    ">
                        {display_description}
                    </div>
                    <div style="
                        color: #536471; 
                        font-size: clamp(11px, 3vw, 14px);
                        display: flex;
                        align-items: center;
                        gap: 4px;
                        word-break: break-all;
                    ">
                        🔗 {self.domain}
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )
        
        # Show Twitter Card analysis with better formatting
        st.markdown("**📊 Twitter Optimization:**")
        
        # Card type info
        if not self.twitter_card.get('twitter:card'):
            st.info(f"📱 Using default card type: {card_type}")
        else:
            st.success(f"📱 Card type: {card_type}")
        
        # Specific guidance based on card type
        if card_type == 'summary_large_image':
            st.info("💡 Large image format - optimal for visual content (2:1 ratio)")
            if image_url:
                st.success("✅ Image present - ensure it's at least 300x157px")
            else:
                st.warning("⚠️ No image specified - large image cards need visuals for impact")
        elif card_type == 'summary':
            st.info("💡 Summary format - good for text content (1:1 ratio preferred)")
            if image_url:
                st.success("✅ Image present - square images work best")
            else:
                st.warning("⚠️ No image specified - even summary cards benefit from visuals")
        
        # Tag analysis
        twitter_specific = bool(self.twitter_card.get('twitter:title') and self.twitter_card.get('twitter:description'))
        fallback_used = bool(title and description and not twitter_specific)
        
        if twitter_specific:
            st.success("✅ Twitter-specific meta tags optimized")
        elif fallback_used:
            st.info("ℹ️ Using fallback values from Open Graph/meta tags")
        else:
            st.warning("⚠️ Missing title or description for Twitter")
        
        # Character count feedback
        if len(title) > 70:
            st.warning(f"📏 Title will be truncated ({len(title)} chars)")
        if len(description) > 200:
            st.warning(f"📏 Description will be truncated ({len(description)} chars)")
