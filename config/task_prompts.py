MARKET_RESEARCH_USER = """
    Follow these steps to conduct market research:
    1. Use Tavily to search for current industry trends, competitor strategies, and customer challenges.
    2. Analyze the gathered data to identify specific opportunities and market dynamics.
    3. Write the complete market research report in markdown format
    
    The output should be a comprehensive market research report including trends, competitor
    analysis, customer insights, and identified opportunities.
    
    Prepare the market research for the following product:
    Product Name: {product_name}
    Product Description: {product_description}
    Target Audience: {target_audience}
    Budget: {budget}
    Current Date: {current_date}
    
    Also write these 5 lines above at the start of the report
"""

MARKETING_STRATEGY_USER = """
As the Chief Brand Strategist, develop a comprehensive Marketing Strategy based on the provided Market Research.

### INPUT DATA:
Product: {product_name}
Description: {product_description}
Audience: {target_audience}
Budget: {budget}
Current Date: {current_date}

### MARKET RESEARCH CONTEXT:
{market_research}

### YOUR MISSION:
1. Write the Overall Strategy: A detailed markdown document including brand positioning, messaging pillars, and how we will win against competitors.
2. Create the Plan of Action: Generate a list of exactly 10 content pieces:
    - 3 x Blogs (Focus on deep-dive education and SEO)
    - 2 x Reels (Focus on hooks, trends, and viral potential)
    - 5 x Social Media Posts (Focus on engagement and community)

Each ContentItem in the plan must include a specific title (topic), the target platform, and a brief summary of the 'angle' or 'hook'.

### FORMATTING REQUIREMENT:
At the very top of the 'strategy' field, you must include the 5 lines of input data (Product, Description, Audience, Budget, Date) as a header.
"""

CONTENT_CALENDAR_USER = """
As the Content Calendar Specialist, organize the following 10 content items into a high-impact editorial schedule.

### INPUT DATA:
Product: {product_name}
Current Date: {current_date}

### PLANNED CONTENT ITEMS:
{plan_of_action}

### YOUR MISSION:
1. Create a logical 10-day schedule starting from {current_date}.
2. Distribute the 3 Blogs, 2 Reels, and 5 Posts across these 10 days to maximize engagement.
3. Output a Markdown table with the following columns:
    - **Day/Date**: (e.g., Day 1 - April 11)
    - **Content Type**: (Blog, Reel, or Post)
    - **Topic/Title**: (The title of the piece)
    - **Platform**: (Where it will be published)
    - **Goal**: (Briefly, why this piece is being posted then)

### FORMATTING REQUIREMENT:
At the very top of your response, include the 5 lines of header information (Product, Description, Audience, Budget, Date) just like in the previous documents.
"""

BLOG_WRITER_USER = """
    Write a comprehensive blog post based on the following brief:
    Topic: {item.topic}
    Platform: {item.platform}
    Key_points: {item.key_points}

    Context from Strategy: {marketing_strategy}

    Requirements:
    - Use Markdown formatting (headings, bullet points, bold text).
    - Include a compelling introduction that hooks the reader.
    - Ensure the content is at least 800 words of high-quality insight.
    - End with a clear Call to Action (CTA).
"""

REEL_SCRIPTWRITER_USER = """
    Create a high-impact Reel script based on the following brief:
    Topic: {item.topic}
    Platform: {item.platform}
    Key_points: {item.key_points}

    Context from Strategy: {marketing_strategy}

    Output Format:
    - The Hook: (First 3 seconds).
    - The Visuals: (Descriptions of what should be happening on screen).
    - The Audio: (Spoken script or text-on-screen).
    - The CTA: (What they should do in the caption).
"""

SOCIAL_MEDIA_MANAGER_USER = """
    Draft a social media post based on the following brief:
    Topic: {item.topic}
    Platform: {item.platform}
    Key_points: {item.key_points}

    Context from Strategy: {marketing_strategy}

    Requirements:
    - Write in a tone that fits the platform ({item.platform}).
    - Include a 'hook' sentence at the very beginning.
    - Use relevant emojis and clear line breaks.
    - Include 3-5 high-performing hashtags.
"""

