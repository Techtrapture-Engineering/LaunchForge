# Copyright 2026 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Test suite for verifying the LaunchForge coordinator and sub-agents."""

import pytest
from google.adk.agents import LlmAgent
from google.adk import Agent
from google.adk.tools.agent_tool import AgentTool

from marketing_agency.agent import root_agent
from marketing_agency.sub_agents.launch_wizard import launch_wizard_agent
from marketing_agency.sub_agents.branding_studio import branding_studio_agent
from marketing_agency.sub_agents.website_generator import website_generator_agent
from marketing_agency.sub_agents.linkedin_generator import linkedin_generator_agent
from marketing_agency.sub_agents.marketing_image import marketing_image_agent
from marketing_agency.sub_agents.asset_manager import asset_manager_agent
from marketing_agency.models.project_brief import ProjectBrief
from marketing_agency.models.brand_identity import BrandIdentityPackage
from marketing_agency.models.website_blueprint import WebsiteBlueprint
from marketing_agency.models.linkedin_package import LinkedInLaunchPackage
from marketing_agency.models.marketing_image_package import MarketingCreativePackage
from marketing_agency.models.asset_manager_package import AssetManagerPackage


def test_coordinator_agent_configuration():
    """Verify the coordinator agent has all sub-agents tools registered."""
    assert root_agent is not None
    assert isinstance(root_agent, LlmAgent)
    assert root_agent.name == "marketing_coordinator"
    
    # Check launch_wizard
    wizard_tool = None
    for tool in root_agent.tools:
        if isinstance(tool, AgentTool) and tool.agent.name == "launch_wizard_agent":
            wizard_tool = tool
            break
    assert wizard_tool is not None, "Launch Wizard agent must be registered"
    assert wizard_tool.agent.model == "gemini-2.5-pro"

    # Check branding_studio
    branding_tool = None
    for tool in root_agent.tools:
        if isinstance(tool, AgentTool) and tool.agent.name == "branding_studio_agent":
            branding_tool = tool
            break
    assert branding_tool is not None, "Branding Studio agent must be registered"
    assert branding_tool.agent.model == "gemini-2.5-pro"

    # Check website_generator
    website_tool = None
    for tool in root_agent.tools:
        if isinstance(tool, AgentTool) and tool.agent.name == "website_generator_agent":
            website_tool = tool
            break
    assert website_tool is not None, "Website Generator agent must be registered"
    assert website_tool.agent.model == "gemini-2.5-pro"

    # Check linkedin_generator
    linkedin_tool = None
    for tool in root_agent.tools:
        if isinstance(tool, AgentTool) and tool.agent.name == "linkedin_generator_agent":
            linkedin_tool = tool
            break
    assert linkedin_tool is not None, "LinkedIn Generator agent must be registered"
    assert linkedin_tool.agent.model == "gemini-2.5-pro"

    # Check marketing_image
    image_tool = None
    for tool in root_agent.tools:
        if isinstance(tool, AgentTool) and tool.agent.name == "marketing_image_agent":
            image_tool = tool
            break
    assert image_tool is not None, "Marketing Image Generator agent must be registered"
    assert image_tool.agent.model == "gemini-2.5-pro"

    # Check asset_manager
    manager_tool = None
    for tool in root_agent.tools:
        if isinstance(tool, AgentTool) and tool.agent.name == "asset_manager_agent":
            manager_tool = tool
            break
    assert manager_tool is not None, "Asset Manager agent must be registered"
    assert manager_tool.agent.model == "gemini-2.5-pro"


def test_launch_wizard_agent_configuration():
    """Verify the launch wizard agent has the correct properties."""
    assert launch_wizard_agent is not None
    assert isinstance(launch_wizard_agent, Agent)
    assert launch_wizard_agent.name == "launch_wizard_agent"
    assert launch_wizard_agent.model == "gemini-2.5-pro"
    assert launch_wizard_agent.output_key == "launch_wizard_output"


def test_branding_studio_agent_configuration():
    """Verify the branding studio agent has the correct properties."""
    assert branding_studio_agent is not None
    assert isinstance(branding_studio_agent, Agent)
    assert branding_studio_agent.name == "branding_studio_agent"
    assert branding_studio_agent.model == "gemini-2.5-pro"
    assert branding_studio_agent.output_key == "branding_studio_output"


def test_website_generator_agent_configuration():
    """Verify the website generator agent has the correct properties."""
    assert website_generator_agent is not None
    assert isinstance(website_generator_agent, Agent)
    assert website_generator_agent.name == "website_generator_agent"
    assert website_generator_agent.model == "gemini-2.5-pro"
    assert website_generator_agent.output_key == "website_generator_output"


def test_linkedin_generator_agent_configuration():
    """Verify the linkedin generator agent has the correct properties."""
    assert linkedin_generator_agent is not None
    assert isinstance(linkedin_generator_agent, Agent)
    assert linkedin_generator_agent.name == "linkedin_generator_agent"
    assert linkedin_generator_agent.model == "gemini-2.5-pro"
    assert linkedin_generator_agent.output_key == "linkedin_generator_output"


def test_marketing_image_agent_configuration():
    """Verify the marketing image generator agent has the correct properties."""
    assert marketing_image_agent is not None
    assert isinstance(marketing_image_agent, Agent)
    assert marketing_image_agent.name == "marketing_image_agent"
    assert marketing_image_agent.model == "gemini-2.5-pro"
    assert marketing_image_agent.output_key == "marketing_image_output"


def test_asset_manager_agent_configuration():
    """Verify the asset manager agent has the correct properties."""
    assert asset_manager_agent is not None
    assert isinstance(asset_manager_agent, Agent)
    assert asset_manager_agent.name == "asset_manager_agent"
    assert asset_manager_agent.model == "gemini-2.5-pro"
    assert asset_manager_agent.output_key == "asset_manager_output"


def test_pydantic_project_brief_schema():
    """Verify the ProjectBrief Pydantic schema can be constructed and validated."""
    mock_brief_data = {
        "business_info": {
            "company_name": "LaunchForge Inc",
            "industry": "Marketing SaaS",
            "description": "An AI-powered Marketing Launch Platform",
            "usp": "Multi-agent launch orchestration",
            "key_features": ["Wizard Intake", "Asset Generation"]
        },
        "target_audience": {
            "demographics": "Founders and CMOs",
            "pain_points": ["Slow launch times", "High agency costs"],
            "interests": ["Automation", "Growth Hacking"]
        },
        "brand_identity": {
            "tone_of_voice": "Professional yet innovative",
            "aesthetic": "Modern dark mode, glassmorphism",
            "color_palette": ["#1A1A1A", "#6366F1"],
            "visual_notes": "Sleek tech logos"
        },
        "website_requirements": {
            "purpose": "Generate sign-ups",
            "pages": ["Home", "Pricing", "Features"],
            "features": ["Newsletter Signup", "Contact Form"]
        },
        "marketing_requirements": {
            "channels": ["LinkedIn", "Product Hunt", "Email"],
            "timeline": "Q3 2026",
            "budget_scale": "Scale-up"
        }
    }
    
    brief = ProjectBrief(**mock_brief_data)
    assert brief.business_info.company_name == "LaunchForge Inc"


def test_pydantic_brand_identity_schema():
    """Verify the BrandIdentityPackage Pydantic schema can be constructed and validated."""
    mock_package_data = {
        "brand_name_refinement": "LaunchForge",
        "tagline": "Forge your marketing in minutes",
        "brand_positioning_statement": "For startups...",
        "brand_mission": "Democratize marketing...",
        "brand_vision": "Global standard...",
        "color_palette": ["Deep Obsidian (#0F172A)"],
        "typography_recommendations": ["Inter (Body)"],
        "brand_voice_guidelines": ["Empowering"],
        "logo_generation_prompt": "Minimalist anvil logo...",
        "marketing_image_prompt": "Modern premium office...",
        "social_media_creative_prompt": "Banner layout..."
    }

    package = BrandIdentityPackage(**mock_package_data)
    assert package.brand_name_refinement == "LaunchForge"


def test_pydantic_website_blueprint_schema():
    """Verify the WebsiteBlueprint Pydantic schema can be constructed and validated."""
    mock_blueprint_data = {
        "website_strategy": {
            "website_goal": "Convert visitors to sign-ups",
            "target_audience": "Startup founders",
            "primary_cta": "Start Free Trial",
            "secondary_cta": "Book Demo",
            "key_user_journey": "Landing page -> Features -> Pricing -> Sign Up"
        },
        "sitemap": ["Home", "Features", "Pricing", "Contact"],
        "homepage_structure": {
            "hero": {"purpose": "Hook visitors", "headline": "Marketing forged in minutes", "supporting_copy": "Launch faster with AI agents", "cta_suggestions": "Get Started"},
            "problem": {"purpose": "Define friction", "headline": "Launching is hard", "supporting_copy": "Agencies are expensive and slow", "cta_suggestions": "Learn More"},
            "solution": {"purpose": "Introduce solution", "headline": "LaunchForge AI", "supporting_copy": "Autopilot your launch campaigns", "cta_suggestions": "Try Free"},
            "features": {"purpose": "Detail tools", "headline": "Fully automated pipelines", "supporting_copy": "Generators for brief, brand, and web", "cta_suggestions": "See Features"},
            "benefits": {"purpose": "Quantify outcomes", "headline": "10x speed, 0.1x cost", "supporting_copy": "No more waiting on designers", "cta_suggestions": "Calculate Savings"},
            "testimonials": {"purpose": "Social proof", "headline": "Loved by founders", "supporting_copy": "Real quotes from early stage leaders", "cta_suggestions": "Read Stories"},
            "faq": {"purpose": "Address objections", "headline": "Frequently Asked", "supporting_copy": "Common questions about ADK security", "cta_suggestions": "Help Center"},
            "cta": {"purpose": "Final pitch", "headline": "Launch your dream product today", "supporting_copy": "Start now with no credit card required", "cta_suggestions": "Launch Now"},
            "footer": {"purpose": "Nav and copyright", "headline": "LaunchForge Inc", "supporting_copy": "All rights reserved 2026", "cta_suggestions": "Legal info"}
        },
        "website_copy": {
            "hero_headline": "Marketing forged in minutes",
            "hero_subheadline": "Launch faster with AI agents",
            "primary_cta_text": "Get Started",
            "secondary_cta_text": "Book Demo",
            "about_section_copy": "We are building the future of automated campaigns",
            "services_copy": "Intake, branding, web blueprinting, and copy writing",
            "cta_copy": "Launch your dream product today"
        },
        "seo_package": {
            "meta_title": "LaunchForge AI - Marketing Launch Platform",
            "meta_description": "Auto-generate brand guides, web copy, ads, and visual assets",
            "seo_keywords": ["AI marketing platform", "SaaS launch builder"],
            "search_intent": "Transactional and informational",
            "content_recommendations": ["Create blog posts about ADK orchestration"]
        },
        "ui_ux_direction": {
            "design_style": "Dark mode glassmorphism",
            "layout_direction": "Grid layout, vertical scrolling",
            "visual_hierarchy": "Large bold heading, contrasting buttons",
            "color_usage": ["Deep Obsidian for background", "Electric Indigo for CTA"],
            "typography": ["Outfit for headings, Inter for body"],
            "animations": ["Fade-in on scroll", "Interactive hover on CTA"],
            "mobile_guidelines": ["Stack sections vertically", "Expandable menu button"]
        },
        "antigravity_prompt": "Antigravity prompt contents here..."
    }

    blueprint = WebsiteBlueprint(**mock_blueprint_data)
    assert blueprint.website_strategy.primary_cta == "Start Free Trial"


def test_pydantic_linkedin_package_schema():
    """Verify the LinkedInLaunchPackage Pydantic schema can be constructed and validated."""
    mock_linkedin_data = {
        "founder_introduction_post": "Hello network!",
        "startup_launch_post": "We are officially launching today!",
        "product_announcement_post": "Introducing LaunchForge...",
        "thought_leadership_post": "Future is agentic...",
        "customer_pain_point_post": "Launching is hard...",
        "engagement_post": "Struggles when launching?",
        "hashtags": {"primary": ["#LF"], "secondary": ["#SaaS"], "industry": ["#AI"]},
        "cta_package": {"book_demo": "demo", "visit_website": "web", "join_waitlist": "waitlist", "contact_us": "contact"},
        "linkedin_profile_optimization": {"headline": "Founder", "about_section": "building LF", "featured_section": [], "banner_suggestions": []},
        "content_calendar": [{"day": 1, "topic": "Launch", "objective": "launch"}]
    }

    package = LinkedInLaunchPackage(**mock_linkedin_data)
    assert package.founder_introduction_post.startswith("Hello")


def test_pydantic_marketing_image_creative_schema():
    """Verify the MarketingCreativePackage Pydantic schema can be constructed and validated."""
    mock_image_data = {
        "hero_image_prompt": "Clean rocket...",
        "product_showcase_prompt": "Dashboard...",
        "feature_illustration_prompt": "Agents...",
        "team_image_prompt": "Table...",
        "website_banner_prompt": "Gradient...",
        "linkedin_banner_prompt": "Obsidian...",
        "founder_announcement_prompt": "Silhouette...",
        "product_launch_prompt": "Milestones...",
        "thought_leadership_prompt": "Painting...",
        "customer_pain_point_prompt": "Split screen...",
        "carousel_prompt": "Slides...",
        "instagram_post_prompt": "Tech post...",
        "facebook_ad_prompt": "Facebook banner...",
        "google_display_ad_prompt": "Google skyscraper...",
        "email_campaign_prompt": "Email creative..."
    }

    package = MarketingCreativePackage(**mock_image_data)
    assert "rocket" in package.hero_image_prompt


def test_pydantic_asset_manager_schema():
    """Verify the AssetManagerPackage Pydantic schema can be constructed and validated."""
    mock_manager_data = {
        "launch_readiness_score": 100,
        "missing_assets": [],
        "executive_summary": "LaunchForge platform is fully prepared with all deliverables.",
        "brand_assets_summary": "Name and visual guidelines complete.",
        "website_assets_summary": "Antigravity prompt complete.",
        "linkedin_assets_summary": "Social posts and content calendar verified.",
        "marketing_assets_summary": "Image prompt libraries created.",
        "recommended_next_actions": ["Upload Antigravity prompt", "Publish founder intro"],
        "final_launch_package": {
            "business_overview": "SaaS Platform",
            "brand_strategy": "Obsidian theme guidelines",
            "website_strategy": "Blueprint strategy details",
            "linkedin_launch_strategy": "30 day content mapping",
            "marketing_creative_strategy": "15 image prompts library",
            "prompt_library": {
                "logo_generation_prompt": "Logo creation guide...",
                "marketing_image_prompt": "Hero workspace image...",
                "social_media_creative_prompt": "Banner ad creative..."
            },
            "launch_timeline": "Timeline mapping Q3",
            "final_recommendations": "Launch suggestions details"
        }
    }

    package = AssetManagerPackage(**mock_manager_data)
    assert package.launch_readiness_score == 100
    assert len(package.missing_assets) == 0
    assert package.final_launch_package["business_overview"] == "SaaS Platform"
