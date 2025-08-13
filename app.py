import streamlit as st
import requests
from bs4 import BeautifulSoup
import pandas as pd
from urllib.parse import urljoin, urlparse
import re
from seo_analyzer import SEOAnalyzer
from preview_generator import PreviewGenerator

# Configure page
st.set_page_config(
    page_title="SEO Meta Tag Analyzer",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize session state
if 'analysis_results' not in st.session_state:
    st.session_state.analysis_results = None
if 'url_analyzed' not in st.session_state:
    st.session_state.url_analyzed = None

def main():
    st.title("🔍 SEO Meta Tag Analyzer")
    st.markdown("Analyze your website's SEO meta tags and get actionable recommendations with live previews.")
    
    # Sidebar with information
    with st.sidebar:
        st.header("📖 About")
        st.markdown("""
        This tool analyzes your website's SEO meta tags and provides:
        - ✅ Tag presence validation
        - 📏 Length optimization checks
        - 🎯 Best practice recommendations
        - 👀 Google search preview
        - 📱 Social media previews
        """)
        
        st.header("🎯 SEO Best Practices")
        with st.expander("Title Tag"):
            st.markdown("""
            - Length: 50-60 characters
            - Include primary keyword
            - Be descriptive and compelling
            """)
        
        with st.expander("Meta Description"):
            st.markdown("""
            - Length: 150-160 characters
            - Include call-to-action
            - Summarize page content
            """)
        
        with st.expander("Open Graph"):
            st.markdown("""
            - og:title, og:description, og:image
            - og:type, og:url
            - Image: 1200x630px recommended
            """)
    
    # Main content area
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # URL input section
        st.header("🌐 Website Analysis")
        url_input = st.text_input(
            "Enter website URL to analyze:",
            placeholder="https://example.com",
            help="Enter the full URL including https://"
        )
        
        analyze_button = st.button("🔍 Analyze SEO Tags", type="primary")
        
        if analyze_button and url_input:
            with st.spinner("Fetching and analyzing website..."):
                try:
                    # Validate URL format
                    if not url_input.startswith(('http://', 'https://')):
                        url_input = 'https://' + url_input
                    
                    # Fetch website content
                    analyzer = SEOAnalyzer()
                    results = analyzer.analyze_website(url_input)
                    
                    st.session_state.analysis_results = results
                    st.session_state.url_analyzed = url_input
                    
                except Exception as e:
                    st.error(f"❌ Error analyzing website: {str(e)}")
                    st.info("Please check the URL and try again. Make sure the website is accessible.")
    
    with col2:
        if st.session_state.analysis_results:
            # Quick stats
            st.header("📊 Quick Stats")
            results = st.session_state.analysis_results
            
            total_tags = len(results['meta_tags'])
            critical_issues = sum(1 for tag in results['recommendations'] if tag['status'] == 'error')
            warnings = sum(1 for tag in results['recommendations'] if tag['status'] == 'warning')
            
            col_stat1, col_stat2 = st.columns(2)
            with col_stat1:
                st.metric("Total Tags", total_tags)
                st.metric("Critical Issues", critical_issues)
            with col_stat2:
                st.metric("Warnings", warnings)
                if total_tags > 0:
                    score = max(0, 100 - (critical_issues * 20) - (warnings * 10))
                    st.metric("SEO Score", f"{score}%")
    
    # Display analysis results
    if st.session_state.analysis_results:
        display_analysis_results(st.session_state.analysis_results, st.session_state.url_analyzed)

def display_analysis_results(results, url):
    st.header("📋 Analysis Results")
    
    # Create tabs for different sections
    tab1, tab2, tab3, tab4 = st.tabs(["🏷️ Meta Tags", "💡 Recommendations", "🔍 Google Preview", "📱 Social Previews"])
    
    with tab1:
        st.subheader("Detected Meta Tags")
        
        if results['meta_tags']:
            # Basic meta tags
            st.write("**Basic Meta Tags:**")
            basic_df = pd.DataFrame([
                {"Tag": "Title", "Content": results['meta_tags'].get('title', 'Not found'), "Length": len(results['meta_tags'].get('title', ''))},
                {"Tag": "Description", "Content": results['meta_tags'].get('description', 'Not found'), "Length": len(results['meta_tags'].get('description', ''))},
                {"Tag": "Keywords", "Content": results['meta_tags'].get('keywords', 'Not found'), "Length": len(results['meta_tags'].get('keywords', ''))},
                {"Tag": "Robots", "Content": results['meta_tags'].get('robots', 'Not found'), "Length": len(results['meta_tags'].get('robots', ''))},
            ])
            st.dataframe(basic_df, use_container_width=True)
            
            # Open Graph tags
            if results['open_graph']:
                st.write("**Open Graph Tags:**")
                og_data = []
                for key, value in results['open_graph'].items():
                    og_data.append({"Property": key, "Content": value, "Length": len(value)})
                og_df = pd.DataFrame(og_data)
                st.dataframe(og_df, use_container_width=True)
            
            # Twitter Card tags
            if results['twitter_card']:
                st.write("**Twitter Card Tags:**")
                twitter_data = []
                for key, value in results['twitter_card'].items():
                    twitter_data.append({"Property": key, "Content": value, "Length": len(value)})
                twitter_df = pd.DataFrame(twitter_data)
                st.dataframe(twitter_df, use_container_width=True)
        else:
            st.warning("No meta tags found on this website.")
    
    with tab2:
        st.subheader("SEO Recommendations")
        
        if results['recommendations']:
            for rec in results['recommendations']:
                if rec['status'] == 'success':
                    st.success(f"✅ **{rec['tag']}**: {rec['message']}")
                elif rec['status'] == 'warning':
                    st.warning(f"⚠️ **{rec['tag']}**: {rec['message']}")
                elif rec['status'] == 'error':
                    st.error(f"❌ **{rec['tag']}**: {rec['message']}")
                
                if 'recommendation' in rec:
                    st.info(f"💡 Recommendation: {rec['recommendation']}")
                st.divider()
        else:
            st.info("No specific recommendations available.")
    
    with tab3:
        st.subheader("Google Search Preview")
        preview_gen = PreviewGenerator(results['meta_tags'], url)
        preview_gen.generate_google_preview()
    
    with tab4:
        st.subheader("Social Media Previews")
        preview_gen = PreviewGenerator(results['meta_tags'], url, results['open_graph'], results['twitter_card'])
        
        col1, col2 = st.columns(2)
        with col1:
            st.write("**Facebook Preview:**")
            preview_gen.generate_facebook_preview()
        
        with col2:
            st.write("**Twitter Preview:**")
            preview_gen.generate_twitter_preview()

if __name__ == "__main__":
    main()
