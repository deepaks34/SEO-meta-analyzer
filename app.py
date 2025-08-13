import streamlit as st
import requests
from bs4 import BeautifulSoup
import pandas as pd
from urllib.parse import urljoin, urlparse
import re
from seo_analyzer import SEOAnalyzer
from preview_generator import PreviewGenerator

# Configure page with mobile optimization
st.set_page_config(
    page_title="SEO Meta Tag Analyzer",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="collapsed"  # Start with sidebar collapsed on mobile
)

# Custom CSS for responsive design and improved styling
st.markdown("""
<style>
    /* Main container responsive adjustments */
    .main .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        max-width: 100%;
    }
    
    /* Responsive sidebar */
    .css-1d391kg {
        padding-top: 2rem;
    }
    
    /* Improved button styling */
    .stButton > button {
        width: 100%;
        height: 3rem;
        border-radius: 8px;
        border: none;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        font-weight: 600;
        font-size: 16px;
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(0,0,0,0.15);
    }
    
    /* Input field improvements */
    .stTextInput > div > div > input {
        border-radius: 8px;
        border: 2px solid #e1e5e9;
        padding: 12px 16px;
        font-size: 16px;
        transition: border-color 0.3s ease;
    }
    
    .stTextInput > div > div > input:focus {
        border-color: #667eea;
        box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
    }
    
    /* Metric cards styling */
    [data-testid="metric-container"] {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        border: 1px solid #e1e5e9;
        border-radius: 12px;
        padding: 1rem;
        box-shadow: 0 2px 8px rgba(0,0,0,0.05);
        transition: transform 0.2s ease;
    }
    
    [data-testid="metric-container"]:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 16px rgba(0,0,0,0.1);
    }
    
    /* Tab styling improvements */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background: #f8f9fa;
        border-radius: 12px;
        padding: 4px;
    }
    
    .stTabs [data-baseweb="tab"] {
        height: 50px;
        border-radius: 8px;
        background: transparent;
        border: none;
        color: #6c757d;
        font-weight: 500;
        padding: 0 20px;
        transition: all 0.3s ease;
    }
    
    .stTabs [aria-selected="true"] {
        background: white;
        color: #495057;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
    }
    
    /* Dataframe styling */
    .stDataFrame {
        border-radius: 12px;
        overflow: hidden;
        box-shadow: 0 2px 8px rgba(0,0,0,0.05);
    }
    
    /* Alert message improvements */
    .stAlert {
        border-radius: 8px;
        border: none;
        box-shadow: 0 2px 8px rgba(0,0,0,0.08);
        margin: 8px 0;
    }
    
    /* Sidebar content styling */
    .css-1d391kg .stMarkdown {
        font-size: 14px;
        line-height: 1.6;
    }
    
    /* Responsive adjustments for mobile */
    @media (max-width: 768px) {
        .main .block-container {
            padding-left: 0.5rem;
            padding-right: 0.5rem;
            padding-top: 1rem;
        }
        
        .stButton > button {
            height: 2.5rem;
            font-size: 14px;
            margin: 8px 0;
        }
        
        [data-testid="metric-container"] {
            padding: 0.5rem;
            margin: 4px 0;
        }
        
        .stTabs [data-baseweb="tab"] {
            height: 40px;
            padding: 0 8px;
            font-size: 13px;
            min-width: auto;
        }
        
        .stTabs [data-baseweb="tab-list"] {
            flex-wrap: wrap;
            gap: 4px;
        }
        
        .stTextInput > div > div > input {
            font-size: 16px; /* Prevents zoom on iOS */
            padding: 10px 12px;
        }
        
        /* Stack columns on mobile */
        .element-container .row-widget.stColumns {
            flex-direction: column;
        }
        
        .element-container .row-widget.stColumns > div {
            width: 100% !important;
            margin-bottom: 1rem;
        }
        
        /* Sidebar improvements for mobile */
        .css-1d391kg {
            padding: 1rem 0.5rem;
        }
        
        /* Better touch targets */
        .streamlit-expanderHeader {
            padding: 14px 12px;
            font-size: 14px;
        }
        
        /* Improved preview cards for mobile */
        [data-testid="stMarkdownContainer"] > div > div {
            padding: 12px;
        }
    }
    
    /* Extra small screens */
    @media (max-width: 480px) {
        .main .block-container {
            padding-left: 0.25rem;
            padding-right: 0.25rem;
        }
        
        h1 {
            font-size: 1.5rem;
            padding-bottom: 8px;
            margin-bottom: 1rem;
        }
        
        h2 {
            font-size: 1.25rem;
        }
        
        h3 {
            font-size: 1.1rem;
        }
        
        .stTabs [data-baseweb="tab"] {
            font-size: 12px;
            padding: 0 6px;
            height: 36px;
        }
        
        [data-testid="metric-container"] {
            padding: 0.4rem;
            font-size: 14px;
        }
        
        .stButton > button {
            height: 2.25rem;
            font-size: 13px;
            min-height: 44px; /* iOS touch target minimum */
        }
        
        /* Ensure proper touch targets on small screens */
        .streamlit-expanderHeader {
            min-height: 44px;
            display: flex;
            align-items: center;
        }
        
        /* Improve text readability on small screens */
        .stMarkdown p {
            font-size: 14px;
            line-height: 1.5;
        }
    }
    
    /* Expander improvements */
    .streamlit-expanderHeader {
        background: #f8f9fa;
        border-radius: 8px;
        padding: 12px 16px;
        font-weight: 600;
        border: 1px solid #e9ecef;
    }
    
    .streamlit-expanderContent {
        background: white;
        border: 1px solid #e9ecef;
        border-top: none;
        border-radius: 0 0 8px 8px;
        padding: 16px;
    }
    
    /* Header improvements */
    h1, h2, h3 {
        color: #2c3e50;
        font-weight: 700;
    }
    
    h1 {
        border-bottom: 3px solid #667eea;
        padding-bottom: 10px;
        margin-bottom: 2rem;
    }
    
    /* Loading spinner */
    .stSpinner {
        text-align: center;
        padding: 2rem;
    }
    
    /* Divider styling */
    hr {
        margin: 2rem 0;
        border: none;
        height: 2px;
        background: linear-gradient(90deg, transparent, #e9ecef, transparent);
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'analysis_results' not in st.session_state:
    st.session_state.analysis_results = None
if 'url_analyzed' not in st.session_state:
    st.session_state.url_analyzed = None

def main():
    st.title("🔍 SEO Meta Tag Analyzer")
    st.markdown("**Analyze your website's SEO meta tags and get actionable recommendations with live previews**")
    
    # Mobile-friendly notification
    st.markdown("""
    <div style="
        padding: 8px 12px; 
        background: linear-gradient(90deg, #e3f2fd 0%, #f3e5f5 100%); 
        border-radius: 8px; 
        margin: 8px 0;
        font-size: clamp(12px, 3vw, 14px);
        color: #424242;
        border-left: 4px solid #2196f3;
    ">
        📱 Fully optimized for mobile devices • 🔍 Real-time SEO analysis • 📊 Interactive previews
    </div>
    """, unsafe_allow_html=True)
    
    # Add spacing
    st.markdown("<br>", unsafe_allow_html=True)
    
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
        
        st.markdown("---")
        
        st.header("🎯 SEO Best Practices")
        with st.expander("📝 Title Tag"):
            st.markdown("""
            **Optimal length:** 50-60 characters  
            **Tips:**
            - Include primary keyword
            - Be descriptive and compelling
            - Avoid keyword stuffing
            """)
        
        with st.expander("📄 Meta Description"):
            st.markdown("""
            **Optimal length:** 150-160 characters  
            **Tips:**
            - Include call-to-action
            - Summarize page content
            - Make it compelling to click
            """)
        
        with st.expander("🌐 Open Graph"):
            st.markdown("""
            **Essential tags:**
            - og:title, og:description, og:image
            - og:type, og:url
            
            **Image specs:** 1200x630px recommended
            """)
        
        with st.expander("🐦 Twitter Cards"):
            st.markdown("""
            **Card types:**
            - summary: 1:1 aspect ratio
            - summary_large_image: 2:1 aspect ratio
            
            **Image specs:** Minimum 300x157px
            """)
        
        st.markdown("---")
        
        # Developer credit with LinkedIn link
        st.markdown("""
        <div style="
            text-align: center;
            padding: 12px;
            background: linear-gradient(135deg, #f8f9fa 0%, #e9ecef 100%);
            border-radius: 8px;
            margin: 16px 0;
            border: 1px solid #dee2e6;
        ">
            <div style="font-size: 12px; color: #6c757d; margin-bottom: 4px;">
                Developed by
            </div>
            <a href="https://www.linkedin.com/in/deepak-s-2b97671b4/" target="_blank" style="
                color: #0066cc;
                text-decoration: none;
                font-weight: 600;
                font-size: 14px;
                display: inline-flex;
                align-items: center;
                gap: 4px;
                transition: color 0.3s ease;
            " onmouseover="this.style.color='#004499'" onmouseout="this.style.color='#0066cc'">
                💼 Deepak Saxena
            </a>
        </div>
        """, unsafe_allow_html=True)
    
    # Mobile-responsive layout detection and adjustment
    # Check if mobile view should be forced based on screen width
    st.markdown("""
    <script>
    function checkMobile() {
        const isMobile = window.innerWidth <= 768;
        if (isMobile) {
            document.body.classList.add('mobile-view');
        } else {
            document.body.classList.remove('mobile-view');
        }
    }
    window.addEventListener('resize', checkMobile);
    checkMobile();
    </script>
    """, unsafe_allow_html=True)
    
    # Main content area with responsive layout
    # Use different layouts for mobile vs desktop
    if st.session_state.get('analysis_results'):
        # Two column layout for desktop, single column for mobile
        col1, col2 = st.columns([3, 2], gap="large")
    else:
        # Full width when no results - just use a single column
        col1 = st.container()
        col2 = None
    
    with col1:
        # URL input section with improved styling
        st.header("🌐 Website Analysis")
        
        # Create a form for better UX
        with st.form("url_analysis_form", clear_on_submit=False):
            url_input = st.text_input(
                "Enter website URL to analyze:",
                placeholder="https://example.com or example.com",
                help="Enter any valid website URL. The https:// prefix will be added automatically if missing.",
                key="url_input"
            )
            
            # Center the button with columns
            _, button_col, _ = st.columns([1, 2, 1])
            with button_col:
                analyze_button = st.form_submit_button("🔍 Analyze SEO Tags", type="primary")
        
        # Analysis logic
        if analyze_button and url_input:
            with st.spinner("🔄 Fetching and analyzing website..."):
                try:
                    # Validate URL format
                    if not url_input.startswith(('http://', 'https://')):
                        url_input = 'https://' + url_input
                    
                    # Show progress
                    progress_bar = st.progress(0)
                    st.text("Connecting to website...")
                    progress_bar.progress(25)
                    
                    # Fetch website content
                    analyzer = SEOAnalyzer()
                    st.text("Analyzing meta tags...")
                    progress_bar.progress(75)
                    
                    results = analyzer.analyze_website(url_input)
                    progress_bar.progress(100)
                    st.text("Analysis complete!")
                    
                    st.session_state.analysis_results = results
                    st.session_state.url_analyzed = url_input
                    
                    # Clear progress indicators
                    progress_bar.empty()
                    st.success("✅ Analysis completed successfully!")
                    st.rerun()
                    
                except Exception as e:
                    st.error(f"❌ Error analyzing website: {str(e)}")
                    st.info("💡 **Troubleshooting tips:**\n- Check if the URL is correct\n- Ensure the website is accessible\n- Try adding 'www.' or removing it\n- Some websites block automated requests")
    
    # Stats panel (only show when results exist)
    if col2 and st.session_state.get('analysis_results'):
        with col2:
            st.header("📊 Quick Stats")
            results = st.session_state.analysis_results
            
            total_tags = len(results['meta_tags'])
            critical_issues = sum(1 for tag in results['recommendations'] if tag['status'] == 'error')
            warnings = sum(1 for tag in results['recommendations'] if tag['status'] == 'warning')
            success_count = sum(1 for tag in results['recommendations'] if tag['status'] == 'success')
            
            # Calculate SEO score
            if total_tags > 0:
                score = max(0, 100 - (critical_issues * 15) - (warnings * 5))
            else:
                score = 0
            
            # Display metrics with better spacing
            st.metric("📋 Total Tags Found", total_tags)
            st.metric("❌ Critical Issues", critical_issues, delta=f"-{critical_issues}" if critical_issues > 0 else None)
            st.metric("⚠️ Warnings", warnings, delta=f"-{warnings}" if warnings > 0 else None)
            st.metric("✅ Optimized Tags", success_count, delta=f"+{success_count}" if success_count > 0 else None)
            
            # SEO Score with color coding
            if score >= 80:
                st.metric("🎯 SEO Score", f"{score}%", delta="Excellent")
            elif score >= 60:
                st.metric("🎯 SEO Score", f"{score}%", delta="Good")
            else:
                st.metric("🎯 SEO Score", f"{score}%", delta="Needs Work")
    
    # Display analysis results
    if st.session_state.get('analysis_results'):
        st.markdown("---")
        display_analysis_results(st.session_state.analysis_results, st.session_state.url_analyzed)

def display_analysis_results(results, url):
    st.header("📋 Analysis Results")
    
    # Show analyzed URL with copy button
    col1, col2 = st.columns([4, 1])
    with col1:
        st.info(f"**Analyzed URL:** {url}")
    with col2:
        if st.button("🔄 Analyze New URL"):
            st.session_state.analysis_results = None
            st.session_state.url_analyzed = None
            st.rerun()
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Create tabs for different sections with better spacing
    tab1, tab2, tab3, tab4 = st.tabs([
        "🏷️ Meta Tags", 
        "💡 Recommendations", 
        "🔍 Google Preview", 
        "📱 Social Previews"
    ])
    
    with tab1:
        st.subheader("Detected Meta Tags")
        
        if results['meta_tags']:
            # Basic meta tags with improved display
            st.markdown("### 📝 Basic Meta Tags")
            basic_data = []
            
            # Format basic tags data
            tag_info = [
                ("Title", results['meta_tags'].get('title', ''), "The main title of the page"),
                ("Description", results['meta_tags'].get('description', ''), "Summary description for search results"),
                ("Keywords", results['meta_tags'].get('keywords', ''), "Comma-separated keywords (deprecated)"),
                ("Robots", results['meta_tags'].get('robots', ''), "Instructions for search engine crawlers"),
                ("Viewport", results['meta_tags'].get('viewport', ''), "Mobile responsiveness settings"),
                ("Canonical", results['meta_tags'].get('canonical', ''), "Preferred URL version"),
                ("Author", results['meta_tags'].get('author', ''), "Content author information")
            ]
            
            for tag_name, content, description in tag_info:
                if content:
                    basic_data.append({
                        "Tag": tag_name,
                        "Content": content[:100] + "..." if len(content) > 100 else content,
                        "Length": len(content),
                        "Status": "✅ Present"
                    })
                else:
                    basic_data.append({
                        "Tag": tag_name,
                        "Content": "Not found",
                        "Length": 0,
                        "Status": "❌ Missing"
                    })
            
            basic_df = pd.DataFrame(basic_data)
            st.dataframe(basic_df, use_container_width=True, hide_index=True)
            
            # Open Graph tags
            if results['open_graph']:
                st.markdown("### 🌐 Open Graph Tags")
                og_data = []
                for key, value in results['open_graph'].items():
                    og_data.append({
                        "Property": key,
                        "Content": value[:80] + "..." if len(value) > 80 else value,
                        "Length": len(value)
                    })
                og_df = pd.DataFrame(og_data)
                st.dataframe(og_df, use_container_width=True, hide_index=True)
            else:
                st.warning("⚠️ No Open Graph tags found. These are important for social media sharing.")
            
            # Twitter Card tags
            if results['twitter_card']:
                st.markdown("### 🐦 Twitter Card Tags")
                twitter_data = []
                for key, value in results['twitter_card'].items():
                    twitter_data.append({
                        "Property": key,
                        "Content": value[:80] + "..." if len(value) > 80 else value,
                        "Length": len(value)
                    })
                twitter_df = pd.DataFrame(twitter_data)
                st.dataframe(twitter_df, use_container_width=True, hide_index=True)
            else:
                st.warning("⚠️ No Twitter Card tags found. These optimize how your content appears on Twitter.")
        else:
            st.error("❌ No meta tags found on this website.")
            st.info("💡 This could indicate issues with the website structure or our ability to access the content.")
    
    with tab2:
        st.subheader("SEO Recommendations")
        
        if results['recommendations']:
            # Group recommendations by status
            errors = [rec for rec in results['recommendations'] if rec['status'] == 'error']
            warnings = [rec for rec in results['recommendations'] if rec['status'] == 'warning']
            successes = [rec for rec in results['recommendations'] if rec['status'] == 'success']
            
            # Critical Issues
            if errors:
                st.markdown("### 🚨 Critical Issues (Fix Immediately)")
                for rec in errors:
                    with st.container():
                        st.error(f"**{rec['tag']}:** {rec['message']}")
                        if 'recommendation' in rec:
                            st.info(f"💡 **Action:** {rec['recommendation']}")
                        st.markdown("---")
            
            # Warnings
            if warnings:
                st.markdown("### ⚠️ Improvements Needed")
                for rec in warnings:
                    with st.container():
                        st.warning(f"**{rec['tag']}:** {rec['message']}")
                        if 'recommendation' in rec:
                            st.info(f"💡 **Suggestion:** {rec['recommendation']}")
                        st.markdown("---")
            
            # Successes
            if successes:
                st.markdown("### ✅ Well Optimized")
                for rec in successes:
                    st.success(f"**{rec['tag']}:** {rec['message']}")
            
            # Summary
            st.markdown("### 📊 Summary")
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Critical Issues", len(errors))
            with col2:
                st.metric("Improvements", len(warnings))
            with col3:
                st.metric("Optimized", len(successes))
                
        else:
            st.info("No specific recommendations available.")
    
    with tab3:
        st.subheader("Google Search Preview")
        st.markdown("**How your page will appear in Google search results:**")
        st.markdown("<br>", unsafe_allow_html=True)
        
        preview_gen = PreviewGenerator(results['meta_tags'], url)
        preview_gen.generate_google_preview()
    
    with tab4:
        st.subheader("Social Media Previews")
        st.markdown("**How your content will appear when shared on social platforms:**")
        st.markdown("<br>", unsafe_allow_html=True)
        
        preview_gen = PreviewGenerator(results['meta_tags'], url, results['open_graph'], results['twitter_card'])
        
        # Mobile-responsive layout for social previews
        # Use responsive columns that stack on mobile
        col1, col2 = st.columns([1, 1], gap="medium")
        with col1:
            st.markdown("#### 📘 Facebook/LinkedIn Preview")
            preview_gen.generate_facebook_preview()
        
        with col2:
            st.markdown("#### 🐦 Twitter Preview")
            preview_gen.generate_twitter_preview()
        
        # Mobile-specific improvements
        st.markdown("""
        <style>
        /* Ensure social previews stack properly on mobile */
        @media (max-width: 768px) {
            .element-container .row-widget.stColumns {
                flex-direction: column;
            }
            
            .element-container .row-widget.stColumns > div {
                width: 100% !important;
                margin-bottom: 1rem;
            }
        }
        </style>
        """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
