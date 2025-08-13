# Overview

This is an SEO Meta Tag Analyzer web application built with Streamlit that helps users analyze their website's SEO performance. The tool extracts and evaluates meta tags, Open Graph data, and Twitter Card information from any given URL, providing actionable recommendations and live previews of how the content would appear in Google search results and social media platforms.

# User Preferences

Preferred communication style: Simple, everyday language.

# System Architecture

## Frontend Architecture
- **Framework**: Streamlit-based single-page application with a clean, intuitive interface
- **Layout**: Fully responsive wide layout with adaptive sidebar navigation and educational content
- **State Management**: Uses Streamlit's session state to persist analysis results and analyzed URLs across interactions
- **User Interface**: Mobile-first responsive design with:
  - CSS custom styling for enhanced visual appeal
  - Responsive typography using clamp() for scalable text
  - Adaptive layouts that adjust to screen size
  - Gradient backgrounds and modern card designs
  - Interactive hover effects and smooth transitions
  - Form-based input handling for better UX
  - Progress indicators for analysis feedback

## Backend Architecture
- **Modular Design**: Three main components separated into distinct modules:
  - `app.py`: Main application controller and UI logic
  - `seo_analyzer.py`: Core analysis engine for extracting and processing SEO data
  - `preview_generator.py`: Specialized component for generating visual previews
- **Web Scraping**: Uses requests library with custom user agent headers to fetch webpage content
- **HTML Parsing**: BeautifulSoup for robust HTML parsing and meta tag extraction
- **Analysis Engine**: Custom logic to evaluate SEO best practices and generate recommendations

## Data Processing
- **Meta Tag Extraction**: Comprehensive extraction of standard meta tags (title, description, keywords)
- **Social Media Tags**: Dedicated extraction for Open Graph and Twitter Card metadata
- **Content Analysis**: Length validation, keyword presence checking, and best practice compliance
- **Recommendation System**: Rule-based system that generates actionable SEO improvement suggestions

## Preview Generation
- **Google Search Preview**: Responsive simulation of Google search results with proper truncation, styling, and character count analysis
- **Social Media Previews**: Enhanced responsive previews for Facebook/LinkedIn (Open Graph) and Twitter platforms with:
  - Adaptive image placeholders and responsive sizing
  - Card-specific optimizations (summary vs large image for Twitter)
  - Detailed optimization feedback and missing tag analysis
  - Platform-specific character limits and recommendations
- **Real-time Feedback**: Comprehensive visual feedback with actionable insights and optimization suggestions

# External Dependencies

## Core Libraries
- **Streamlit**: Web application framework for the user interface
- **Requests**: HTTP library for fetching webpage content with session management
- **BeautifulSoup**: HTML parsing library for extracting meta tags and content
- **Pandas**: Data manipulation library for structured data handling
- **urllib.parse**: URL parsing utilities for handling and validating URLs

## Web Technologies
- **HTML/CSS**: Custom styling for preview components using unsafe HTML rendering
- **HTTP Protocol**: Standard web requests with proper headers and error handling
- **User-Agent Spoofing**: Mimics browser requests to avoid blocking by target websites

## Analysis Dependencies
- **Regular Expressions**: Pattern matching for content validation and extraction
- **URL Validation**: Built-in URL parsing and validation mechanisms
- **Content Length Analysis**: Character count validation against SEO best practices