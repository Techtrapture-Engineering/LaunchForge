# LaunchForge 🚀

LaunchForge is a multi-agent AI marketing launch platform built using Google ADK. It automates the process of generating a complete, production-ready marketing launch package using a network of specialized AI agents.

## 🏗️ Architecture Overview

LaunchForge is built on a sequential multi-agent architecture where specialized sub-agents handle distinct parts of the marketing launch process. A central state manager orchestrates the flow of information, passing the generated assets from one agent to the next to build a comprehensive final launch package.

### Agent Workflow

```text
[ Launch Wizard ]
       ↓
[ Branding Studio ]
       ↓
[ Website Generator ]
       ↓
[ LinkedIn Generator ]
       ↓
[ Marketing Image Generator ]
       ↓
[ Asset Manager ]
```

## ✨ Features

* **Launch Wizard**: Collects business information and builds a comprehensive `ProjectBrief`.
* **Branding Studio**: Creates a complete brand identity package including tagline, mission, vision, color palette, typography, and logo prompts.
* **Website Generator**: Creates a website blueprint, generates Antigravity website generation prompts, and produces SEO strategy & UX/UI recommendations.
* **LinkedIn Generator**: Creates tailored launch posts, founder posts, product announcements, thought leadership content, a content calendar, CTA packages, and profile optimization tips.
* **Marketing Image Generator**: Generates AI image prompts for hero images, social media creatives, ad creatives, and banners.
* **Asset Manager**: Validates all generated assets, calculates a launch readiness score, and compiles the final comprehensive launch package.

## 📂 Folder Structure

```
marketing_agency/
├── agent.py
├── callbacks.py
├── prompt.py
├── state_manager.py
├── __init__.py
├── models/
│   ├── project_brief.py
│   ├── brand_identity.py
│   ├── website_blueprint.py
│   ├── linkedin_package.py
│   ├── marketing_image_package.py
│   └── asset_manager_package.py
└── sub_agents/
    ├── launch_wizard/
    ├── branding_studio/
    ├── website_generator/
    ├── linkedin_generator/
    ├── marketing_image/
    └── asset_manager/
```

## ⚙️ Installation Instructions

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Techtrapture-Engineering/LaunchForge.git
   cd LaunchForge
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows, use `.venv\Scripts\activate`
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## 🔐 Environment Setup & Google ADK Setup

LaunchForge relies on Google ADK for orchestrating the multi-agent workflows.

1. Create a `.env` file in the root directory.
2. Add your Google ADK API keys and necessary environment variables:

```env
# Google ADK Configuration
GOOGLE_ADK_API_KEY=your_api_key_here
PROJECT_ID=your_google_cloud_project_id

# Other API Keys (e.g., for Image Generation)
IMAGE_GENERATION_API_KEY=your_image_api_key_here
```

## 🚀 How to Run

Run LaunchForge using Google ADK:

```bash
adk run marketing_agency
```

Or launch the ADK web interface:

```bash
adk web
```

Then select:

```text
marketing_agency
```

to start the LaunchForge workflow.


## 💡 Example Usage

When you start the platform, the **Launch Wizard** will prompt you for basic business information:

```
> Enter your Product/Company Name: Antigravity AI
> Enter a brief description: A powerful agentic platform.
> Target Audience: Software engineers and startups.

Processing with Branding Studio...
Processing with Website Generator...
...
[Success] Launch Package generated successfully! Launch Readiness Score: 95/100.
Check the `output/` directory for your complete launch assets.
```

## 🗺️ Future Roadmap

* [ ] Integration with social media APIs for direct posting (LinkedIn, X/Twitter).
* [ ] Automated Webflow/Framer site generation from Website Blueprint.
* [ ] Advanced competitive analysis agent.
* [ ] GUI Dashboard for visualizing the agent workflow in real-time.

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository.
2. Create a feature branch (`git checkout -b feature/AmazingFeature`).
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`).
4. Push to the branch (`git push origin feature/AmazingFeature`).
5. Open a Pull Request.

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.
