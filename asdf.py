# First, install the library if you haven't: pip install python-pptx
from pptx import Presentation
from pptx.util import Inches, Pt

def create_slack_ppt():
    prs = Presentation()

    # Data for the slides
    slides_data = [
        {"title": "Slack – Team Communication Tool", "content": "Connect • Collaborate • Communicate\n\n👨‍💻 Your Essential Workplace Messaging Platform", "layout": 0},
        {"title": "📌 What is Slack?", "content": "• A team communication and collaboration tool.\n• Used to send messages, share files, and work together in real-time.\n• 👉 Replaces bulky emails with faster, instant communication.", "layout": 1},
        {"title": "📌 Why Slack?", "content": "• Fast communication\n• Organized conversations\n• Reduce email usage\n• Easy team collaboration\n• Instant updates", "layout": 1},
        {"title": "📌 Key Features", "content": "• 💬 Channels (team/group chat)\n• 📩 Direct Messaging (DM)\n• 📎 File Sharing\n• 🔔 Notifications\n• 🔗 Integrations (ClickUp, Google Drive, etc.)\n• 📞 Voice & Video Calls", "layout": 1},
        {"title": "📌 What are Channels?", "content": "• Organized chat rooms for teams\n• Examples: #general, #development, #design\n• 👉 Keeps communication structured and searchable.", "layout": 1},
        {"title": "📌 Direct Messaging (DM)", "content": "• One-to-one communication\n• Private and secure conversations\n• Perfect for quick sync-ups", "layout": 1},
        {"title": "📌 Example: Project Work", "content": "• #frontend → UI/UX discussions\n• #backend → API development\n• #testing → Bug tracking and QA\n• 👉 Helps teams stay focused on their specific niche.", "layout": 1},
        {"title": "📌 Benefits of Slack", "content": "• Real-time communication\n• User-friendly interface\n• Improves team productivity\n• Centralized communication\n• Essential for remote work", "layout": 1},
        {"title": "📌 Slack vs Email", "content": "• Slack: Instant messaging | Email: Slow communication\n• Slack: Organized channels | Email: Scattered threads\n• Slack: Real-time updates | Email: Delayed responses", "layout": 1},
        {"title": "📌 Conclusion", "content": "• Slack is a powerful communication hub.\n• Improves teamwork and transparency.\n• Faster than traditional email.\n• Essential for modern teams 🚀", "layout": 1}
    ]

    for item in slides_data:
        slide_layout = prs.slide_layouts[item["layout"]]
        slide = prs.slides.add_slide(slide_layout)
        
        # Set Title
        title = slide.shapes.title
        title.text = item["title"]
        
        # Set Content
        if item["layout"] == 0: # Title Slide
            subtitle = slide.placeholders[1]
            subtitle.text = item["content"]
        else: # Content Slide
            content = slide.placeholders[1]
            content.text = item["content"]

    # Save presentation
    file_name = "Slack_Presentation.pptx"
    prs.save(file_name)
    print(f"Success! '{file_name}' has been created.")

create_slack_ppt()