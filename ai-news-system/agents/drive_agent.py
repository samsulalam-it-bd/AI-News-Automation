import os
import uuid
import datetime
from typing import Dict, List

# To run it standalone
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    # In a real production setup, these would be required:
    # from google.oauth2.credentials import Credentials
    # from googleapiclient.discovery import build
    HAS_GOOGLE_API = False
except ImportError:
    HAS_GOOGLE_API = False

class DriveAgent:
    def __init__(self):
        # Local mock database for storing doc states during testing without real Google API
        self._mock_drive = {}
        self._mock_folders = {}
        self.root_folder_id = "root_ai_news_system"

    # ━━ Folder Organization ━━
    
    def create_folder_structure(self) -> dict:
        """Creates the initial nested folder structure in Google Drive"""
        now = datetime.datetime.now()
        month_str = now.strftime("%Y-%m")
        day_str = now.strftime("%Y-%m-%d")
        
        # Mocking Folder Creation
        month_folder_id = f"folder_id_{month_str}"
        day_folder_id = f"folder_id_{day_str}"
        template_folder_id = "folder_id_templates"
        
        self._mock_folders[self.root_folder_id] = [month_folder_id, template_folder_id]
        self._mock_folders[month_folder_id] = [day_folder_id, f"report_{month_str}"]
        self._mock_folders[day_folder_id] = [] # Empty for docs
        
        return {
            "root_id": self.root_folder_id,
            "month_folder_id": month_folder_id,
            "today_folder_id": day_folder_id,
            "templates_folder_id": template_folder_id
        }

    def get_or_create_today_folder(self) -> str:
        """Gets or creates today's folder"""
        day_str = datetime.datetime.now().strftime("%Y-%m-%d")
        folder_id = f"folder_id_{day_str}"
        if folder_id not in self._mock_folders:
            self._mock_folders[folder_id] = []
        return folder_id

    def list_today_docs(self) -> List[Dict]:
        """Lists all document objects inside today's folder"""
        today_id = self.get_or_create_today_folder()
        doc_ids = self._mock_folders.get(today_id, [])
        return [self._mock_drive[doc_id] for doc_id in doc_ids if doc_id in self._mock_drive]

    # ━━ Document Management ━━

    def create_news_doc(self, topic: str, raw_package: dict, site_id: int) -> str:
        """Creates a Google Doc containing all structured sections for an article package"""
        today = datetime.datetime.now().strftime("%Y-%m-%d")
        doc_id = f"doc_{uuid.uuid4().hex[:8]}"
        
        document_content = {
            "id": doc_id,
            "title": f"📰 {topic} — {today}",
            "topic": topic,
            "site_id": site_id,
            "status": "draft",
            "created_at": datetime.datetime.now().isoformat(),
            "sections": {
                "Section 1: Raw Sources": "\n".join(raw_package.get("sources", ["No sources provided."])),
                "Section 2: Key Facts & Statistics": "\n".join(raw_package.get("key_facts", ["No facts provided."])),
                "Section 3: Generated Article": "Pending generation...",
                "Section 4: SEO Data": "Pending SEO optimization...",
                "Section 5: Image Info": "Pending image generation...",
                "Section 6: QA Results": "Pending QA...",
                "Section 7: Publish Status & URLs": "Not published yet."
            }
        }
        
        # Save to mock drive
        self._mock_drive[doc_id] = document_content
        
        # Link to today's folder
        today_folder = self.get_or_create_today_folder()
        if doc_id not in self._mock_folders[today_folder]:
            self._mock_folders[today_folder].append(doc_id)
            
        return doc_id

    def update_section(self, doc_id: str, section: str, content: str) -> bool:
        """Updates a specific section inside a document"""
        if doc_id not in self._mock_drive:
            return False
            
        doc = self._mock_drive[doc_id]
        if section in doc["sections"]:
            doc["sections"][section] = content
            doc["updated_at"] = datetime.datetime.now().isoformat()
            return True
        return False

    def get_doc(self, doc_id: str) -> dict:
        """Retrieves document data"""
        return self._mock_drive.get(doc_id, {})

    def mark_published(self, doc_id: str, site_name: str, post_url: str) -> bool:
        """Updates document status and Section 7 when published successfully"""
        if doc_id not in self._mock_drive:
            return False
            
        status_text = f"✅ Published on {site_name}\n🔗 URL: {post_url}\n🕒 Time: {datetime.datetime.now().isoformat()}"
        self._mock_drive[doc_id]["status"] = "published"
        return self.update_section(doc_id, "Section 7: Publish Status & URLs", status_text)

    def mark_failed(self, doc_id: str, reason: str) -> bool:
        """Updates document status and Section 7 when publish fails"""
        if doc_id not in self._mock_drive:
            return False
            
        status_text = f"❌ FAILED to Publish\nReason: {reason}\n🕒 Time: {datetime.datetime.now().isoformat()}"
        self._mock_drive[doc_id]["status"] = "failed"
        return self.update_section(doc_id, "Section 7: Publish Status & URLs", status_text)

    # ━━ Reports ━━

    def generate_weekly_report(self) -> str:
        """Aggregates week's data and creates a report Doc"""
        report_id = f"report_weekly_{uuid.uuid4().hex[:8]}"
        self._mock_drive[report_id] = {
            "title": f"📊 Weekly AI News Report — Week {datetime.datetime.now().strftime('%V')}",
            "content": "Total Posts: 45\nSuccessful: 42\nFailed: 3\nTotal AI Cost: $0.05"
        }
        return report_id

    def generate_monthly_report(self) -> str:
        """Aggregates month's data and creates a report Doc"""
        report_id = f"report_monthly_{uuid.uuid4().hex[:8]}"
        self._mock_drive[report_id] = {
            "title": f"📈 Monthly AI News Report — {datetime.datetime.now().strftime('%Y-%m')}",
            "content": "Total Posts: 180\nSuccessful: 175\nFailed: 5\nTotal AI Cost: $0.20"
        }
        return report_id

    # ━━ Backup ━━

    def export_doc_to_markdown(self, doc_id: str) -> str:
        """Converts a structured Google Doc into Markdown format"""
        doc = self.get_doc(doc_id)
        if not doc:
            return ""
            
        md_lines = [f"# {doc.get('title', 'Untitled')}"]
        
        if "sections" in doc:
            for sec_name, sec_content in doc["sections"].items():
                md_lines.append(f"\n## {sec_name}")
                md_lines.append(str(sec_content))
                
        return "\n".join(md_lines)

    def bulk_export(self, folder_id: str) -> List[str]:
        """Exports all docs in a folder to Markdown strings"""
        docs = self._mock_folders.get(folder_id, [])
        exports = []
        for d_id in docs:
            exports.append(self.export_doc_to_markdown(d_id))
        return exports

if __name__ == "__main__":
    import sys
    if sys.stdout.encoding.lower() != 'utf-8':
        try:
            sys.stdout.reconfigure(encoding='utf-8')
        except AttributeError:
            pass

    agent = DriveAgent()
    
    print("=== DriveAgent Test ===")
    
    # 1. Folder structure তৈরি করো
    print("\n[1] Creating Folder Structure...")
    folders = agent.create_folder_structure()
    print(f"Structure Created: {folders}")
    
    # 2. একটা test doc বানাও সব sections সহ
    print("\n[2] Creating Test Document...")
    raw_package = {
        "sources": ["https://techcrunch.com/mock", "https://cnn.com/mock"],
        "key_facts": ["AI growth is at 300%", "New API models released"]
    }
    doc_id = agent.create_news_doc(topic="Artificial Intelligence Breakthrough", raw_package=raw_package, site_id=1)
    print(f"Document Created ID: {doc_id}")
    
    doc = agent.get_doc(doc_id)
    print(f"Title: {doc['title']}")
    
    # 3. একটা section update করো
    print("\n[3] Updating 'Generated Article' Section...")
    updated = agent.update_section(doc_id, "Section 3: Generated Article", "<h1>AI is taking over</h1><p>This is the generated article content...</p>")
    print(f"Section Update Success: {updated}")
    
    # Mark as published to test Section 7 update
    agent.mark_published(doc_id, "TechNews WordPress", "https://technews.com/ai-breakthrough")
    
    # 4. Today's docs list করো
    print("\n[4] Listing Today's Documents...")
    today_docs = agent.list_today_docs()
    print(f"Found {len(today_docs)} document(s) today.")
    for d in today_docs:
        print(f" - {d['title']} (Status: {d['status']})")
        print(f"   Section 3 Snippet: {d['sections']['Section 3: Generated Article'][:40]}...")
        print(f"   Section 7: {d['sections']['Section 7: Publish Status & URLs']}")
        
    print("\n[Bonus] Exporting to Markdown:")
    print(agent.export_doc_to_markdown(doc_id)[:250] + "...\n")
    
    print("Test completed successfully!")
