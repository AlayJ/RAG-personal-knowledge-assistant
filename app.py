from core.rag import PersonalKnowledgeBase
from core.assistant import PersonalAssistant
from ui.chat_ui import launch_chat

def main():
    kb = PersonalKnowledgeBase(pdf_path="me/linkedin.pdf", summary_path="me/summary.txt")
    assistant = PersonalAssistant(name="Ed Donner", knowledge_base=kb)
    launch_chat(assistant)

if __name__ == "__main__":
    main()
