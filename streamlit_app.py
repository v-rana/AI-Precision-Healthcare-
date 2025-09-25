

import streamlit as st
from pdf_related.pdf_service import save_pdf_file
import io
import uuid


from gene_context_service import store_gene_context
from user_info_service import get_user_info, save_user_info
from medication_service import get_user_medications, save_user_medications
from user_profile_service import get_user_profile
from gene_context_service import get_gene_context
import os
import dspy
import sys

project_root = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, project_root)
key = os.getenv("OPENAI_API_KEY")

# Only configure dspy once per session to avoid thread errors
if "dspy_configured" not in st.session_state:
    lm = dspy.LM("openai/gpt-4o-mini", api_key=key)
    dspy.configure(lm=lm)
    st.session_state["dspy_configured"] = True


"""
Health Profile Application
A modular, aesthetic application for managing user health profiles and genetic data.
"""

# Import simple chatbot
try:
    from langchain.chat_models import ChatOpenAI
    from langchain.schema import HumanMessage, SystemMessage
    CHATBOT_AVAILABLE = True
except ImportError:
    CHATBOT_AVAILABLE = False

project_root = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, project_root)

key = os.getenv("OPENAI_API_KEY")

# Only configure dspy once per session to avoid thread errors
if "dspy_configured" not in st.session_state:
    lm = dspy.LM("openai/gpt-4o-mini", api_key=key)
    dspy.configure(lm=lm)
    st.session_state["dspy_configured"] = True

# Simple Chatbot Class (Integrated)
class SimplePharmaBot:
    """Simple chatbot for pharmacogenomics assistance"""

    def __init__(self):
        self.api_key = self._get_api_key()

        if self.api_key:
            self.llm = ChatOpenAI(
                model="gpt-3.5-turbo",
                temperature=0.3,
                openai_api_key=self.api_key
            )

            self.system_prompt = """You are a helpful pharmacogenomics assistant. 
            Help patients understand:
            - How genetics affect medications
            - Drug interactions and side effects
            - When to consider genetic testing
            - Basic pharmacogenomics concepts

            Always recommend consulting healthcare providers for medical decisions.
            Keep responses simple and patient-friendly."""

    def _get_api_key(self):
        """Get OpenAI API key from environment or Streamlit secrets"""
        try:
            return st.secrets.get("OPENAI_API_KEY") or os.getenv("OPENAI_API_KEY")
        except:
            return os.getenv("OPENAI_API_KEY")

    def is_available(self):
        """Check if chatbot is available"""
        return bool(self.api_key) and CHATBOT_AVAILABLE

    def get_response(self, user_message, user_context=""):
        """Get response from the chatbot"""
        if not self.is_available():
            return "❌ Chatbot is not available. Please configure your OpenAI API key."

        try:
            context_info = ""
            if user_context:
                context_info = f"\nPatient context: {user_context}"

            messages = [
                SystemMessage(content=self.system_prompt + context_info),
                HumanMessage(content=user_message)
            ]

            response = self.llm(messages)
            return response.content

        except Exception as e:
            return f"❌ Sorry, I encountered an error: {str(e)}"

# Main Application
def main():
    """Main application entry point"""
    # Initialize session state and configuration
    init_session_state()
    configure_page()

    # Get user ID
    user_id = get_or_create_user_id()

    # Create main layout
    create_layout(user_id)

def init_session_state():
    """Initialize session state variables"""
    defaults = {
        'show_profile': False,
        'user_id': get_or_create_user_id(),
        'active_section': 'upload',
        'show_chatbot': False,
        'chat_messages': []
    }

    for key, default_value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = default_value

def configure_page():
    """Configure page settings and global styles"""
    st.set_page_config(
        page_title="Health Profile Manager",
        page_icon="🧬",
        layout="wide",
        initial_sidebar_state="expanded"
    )

    # Apply global styles
    apply_global_styles()

def apply_global_styles():
    """Apply global CSS styles for modern appearance"""
    st.markdown("""
    <style>
        /* Global Styles */
        .main > div {
            padding-top: 2rem;
        }

        /* Custom Cards */
        .health-card {
            background: linear-gradient(145deg, #ffffff, #f8f9fa);
            border: 1px solid #e9ecef;
            border-radius: 12px;
            padding: 1.5rem;
            margin: 1rem 0;
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.05);
            transition: all 0.3s ease;
        }

        .health-card:hover {
            box-shadow: 0 8px 25px rgba(0, 0, 0, 0.1);
            transform: translateY(-2px);
        }

        .card-header {
            font-size: 1.25rem;
            font-weight: 600;
            color: #2c3e50;
            margin-bottom: 1rem;
            border-bottom: 2px solid #3498db;
            padding-bottom: 0.5rem;
        }

        .card-content {
            font-size: 0.95rem;
            line-height: 1.6;
            color: #5a6c7d;
        }

        /* Gene Variant Tags */
        .gene-tag {
            display: inline-block;
            background: linear-gradient(45deg, #667eea, #764ba2);
            color: white;
            border-radius: 20px;
            padding: 0.5rem 1rem;
            margin: 0.25rem;
            font-size: 0.85rem;
            font-weight: 500;
            box-shadow: 0 2px 8px rgba(102, 126, 234, 0.3);
        }

        /* Profile Icon */
        .profile-section {
            text-align: center;
            padding: 1rem;
            background: linear-gradient(135deg, #667eea, #764ba2);
            border-radius: 12px;
            margin-bottom: 1rem;
        }

        .profile-icon {
            font-size: 3rem;
            margin-bottom: 0.5rem;
        }

        /* Chatbot Styles */
        .chat-section {
            background: linear-gradient(135deg, #667eea, #764ba2);
            border-radius: 12px;
            padding: 1rem;
            margin: 1rem 0;
            color: white;
        }

        /* Success Messages */
        .success-message {
            background: linear-gradient(45deg, #56ab2f, #a8e6cf);
            color: white;
            padding: 0.75rem 1rem;
            border-radius: 8px;
            margin: 0.5rem 0;
        }

        /* Sidebar Enhancements */
        .sidebar-section {
            background: #f8f9fa;
            border-radius: 8px;
            padding: 1rem;
            margin-bottom: 1rem;
        }

        /* Responsive Design */
        @media (max-width: 768px) {
            .health-card {
                padding: 1rem;
            }
        }
    </style>
    """, unsafe_allow_html=True)

# Session Management
class SessionManager:
    """Manages user session and state"""

    @staticmethod
    def get_or_create_user_id():
        """Generate and persist user ID"""
        if "user_id" not in st.session_state:
            st.session_state["user_id"] = str(uuid.uuid4())
        return st.session_state["user_id"]

    @staticmethod
    def set_active_view(view_name):
        """Set the active view in session state"""
        st.session_state["active_view"] = view_name

    @staticmethod
    def get_active_view():
        """Get the current active view"""
        return st.session_state.get("active_view", "dashboard")

# UI Components
class UIComponents:
    """Reusable UI components for consistent design"""

    @staticmethod
    def render_card(title, content, card_type="default"):
        """Render a styled card component"""
        card_class = "health-card"
        if card_type == "highlight":
            card_class += " highlight-card"

        st.markdown(f'<div class="{card_class}">', unsafe_allow_html=True)
        st.markdown(f'<div class="card-header">{title}</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="card-content">{content}</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    @staticmethod
    def render_gene_variants(variants):
        """Render gene variants as styled tags"""
        if not variants:
            return "No gene variants found"

        tags_html = ""
        for variant in variants:
            tags_html += f'<span class="gene-tag">{variant}</span>'

        return f'<div style="margin: 0.5rem 0;">{tags_html}</div>'

    @staticmethod
    def render_success_message(message):
        """Render a success message"""
        st.markdown(
            f'<div class="success-message">✅ {message}</div>',
            unsafe_allow_html=True
        )

    @staticmethod
    def render_info_row(label, value, default_text="Not provided"):
        """Render an information row"""
        display_value = value if value else default_text
        return f'<div style="margin: 0.5rem 0;"><strong>{label}:</strong> {display_value}</div>'

# Profile Management
class ProfileManager:
    """Handles user profile display and management"""

    def __init__(self, user_id):
        self.user_id = user_id
        self.profile_data = None

    def load_profile(self):
        """Load user profile data"""
        try:
            self.profile_data = get_user_profile(self.user_id)
        except Exception as e:
            st.error(f"Error loading profile: {str(e)}")
            self.profile_data = self._get_empty_profile()

    def _get_empty_profile(self):
        """Return empty profile structure"""
        return {
            "info": {},
            "medications": [],
            "gene_context": {},
            "all_data_context": ""
        }

    def render_profile(self):
        """Render the complete user profile"""
        if not self.profile_data:
            self.load_profile()

        st.markdown("# 👤 User Health Profile")

        # Create columns for better layout
        col1, col2 = st.columns([2, 1])

        with col1:
            self._render_basic_info()
            self._render_medications()
            self._render_gene_context()

        with col2:
            self._render_summary_stats()

    def _render_basic_info(self):
        """Render basic user information"""
        info = self.profile_data.get("info", {})
        if isinstance(info, dict) and info:
            content = ""
            for key, value in info.items():
                content += UIComponents.render_info_row(key.capitalize(), str(value) if value is not None else "Not provided")
        else:
            content = "<em>No basic information provided yet.</em>"

        UIComponents.render_card("Basic Information", content)

    def _render_medications(self):
        """Render user medications"""
        medications = self.profile_data.get("medications", [])
        if isinstance(medications, list) and medications:
            content = "<ul>"
            for med in medications:
                content += f"<li>{med if med else 'Not provided'}</li>"
            content += "</ul>"
        else:
            content = "<em>No medications listed.</em>"

        UIComponents.render_card("Current Medications", content)

    def _render_gene_context(self):
        """Render genetic context information"""
        import ast
        gene_context_raw = self.profile_data.get("gene_context", "{}")
        try:
            gene_context = ast.literal_eval(gene_context_raw) if gene_context_raw else {}
        except Exception as e:
            print(f"Error parsing gene context: {e}")
            gene_context = {}
        content = ""
        if isinstance(gene_context, dict) and gene_context:
            variants = gene_context.get("gene_variants", [])
            context = gene_context.get("additional_context", "")
            if isinstance(variants, list) and variants:
                content += "<strong>Gene Variants:</strong><br>"
                content += UIComponents.render_gene_variants([v if v else 'Not provided' for v in variants])
            else:
                content += "<em>No gene variants found.</em>"
            if context:
                content += f"<br><strong>Additional Context:</strong><br>{context}"
            else:
                content += "<br><em>No additional context.</em>"
        else:
            content = "<em>No genetic information available.</em>"

        UIComponents.render_card("Genetic Information", content, "highlight")

    def _render_summary_stats(self):
        """Render profile summary statistics"""
        info = self.profile_data.get("info", {})
        info_count = len(info) if isinstance(info, dict) else 0
        medications = self.profile_data.get("medications", [])
        med_count = len(medications) if isinstance(medications, list) else 0
        gene_context = self.profile_data.get("gene_context", {})
        gene_variants = gene_context.get("gene_variants", []) if isinstance(gene_context, dict) else []
        variant_count = len(gene_variants) if isinstance(gene_variants, list) else 0
        summary_content = f"""
        <div style="text-align: center;">
            <div style="margin: 1rem 0;">
                <div style="font-size: 2rem; color: #3498db;">{info_count}</div>
                <div>Info Fields</div>
            </div>
            <div style="margin: 1rem 0;">
                <div style="font-size: 2rem; color: #e74c3c;">{med_count}</div>
                <div>Medications</div>
            </div>
            <div style="margin: 1rem 0;">
                <div style="font-size: 2rem; color: #f39c12;">{variant_count}</div>
                <div>Gene Variants</div>
            </div>
        </div>
        """

        UIComponents.render_card("Profile Summary", summary_content)

# Sidebar Components
class SidebarManager:
    """Manages sidebar content and navigation"""

    def __init__(self, user_id):
        self.user_id = user_id

    def render_navigation(self):
        """Render navigation menu"""
        st.sidebar.markdown('<div class="profile-section">', unsafe_allow_html=True)
        st.sidebar.markdown('<div class="profile-icon">🧬</div>', unsafe_allow_html=True)
        st.sidebar.markdown('<h3 style="color: white; margin: 0;">Health Manager</h3>', unsafe_allow_html=True)
        st.sidebar.markdown('</div>', unsafe_allow_html=True)

        # Navigation buttons
        if st.sidebar.button("📊 View Profile", use_container_width=True):
            st.session_state["show_profile"] = True

        if st.sidebar.button("📝 Edit Information", use_container_width=True):
            st.session_state["show_profile"] = False

    def render_chatbot_section(self):
        """Render chatbot section in sidebar"""
        if CHATBOT_AVAILABLE:
            st.sidebar.markdown('<div class="chat-section">', unsafe_allow_html=True)
            st.sidebar.markdown('### 🤖 AI Health Assistant')
            st.sidebar.markdown('Get help with your health questions!')

            if st.sidebar.button("💬 Start Chat", key="start_chat"):
                st.session_state["show_chatbot"] = True

            if st.sidebar.button("❓ Quick Help"):
                st.sidebar.info("Ask about:\n• Medications & genetics\n• Drug interactions\n• Health questions")

            st.sidebar.markdown('</div>', unsafe_allow_html=True)
        else:
            st.sidebar.error("🤖 Chatbot not available - install langchain and openai")

    def render_user_info_form(self):
        """Render user information form"""
        st.sidebar.markdown('<div class="sidebar-section">', unsafe_allow_html=True)
        st.sidebar.markdown("### 👤 Personal Information")

        with st.sidebar.expander("Edit Details", expanded=True):
            user_info = get_user_info(self.user_id)

            age = st.number_input(
                "Age", 
                min_value=0, 
                max_value=120, 
                value=user_info.get("age", 30),
                help="Enter your current age"
            )

            gender_options = ["Male", "Female", "Other", "Prefer not to say"]
            gender = st.selectbox(
                "Gender", 
                gender_options,
                index=self._get_index(user_info.get("gender", "Male"), gender_options)
            )

            smoking_options = ["Never", "Occasionally", "Regularly", "Former smoker"]
            smoking = st.selectbox(
                "Smoking Status", 
                smoking_options,
                index=self._get_index(user_info.get("smoking", "Never"), smoking_options)
            )

            alcohol_options = ["Never", "Occasionally", "Regularly", "Social drinker"]
            alcohol = st.selectbox(
                "Alcohol Consumption", 
                alcohol_options,
                index=self._get_index(user_info.get("alcohol", "Never"), alcohol_options)
            )

            exercise_options = ["None", "Light", "Moderate", "Intense"]
            exercise = st.selectbox(
                "Exercise Frequency", 
                exercise_options,
                index=self._get_index(user_info.get("exercise", "Moderate"), exercise_options)
            )

            if st.button("💾 Save Information", use_container_width=True):
                info = {
                    "age": age,
                    "gender": gender,
                    "smoking": smoking,
                    "alcohol": alcohol,
                    "exercise": exercise
                }
                save_user_info(self.user_id, info)
                UIComponents.render_success_message("User information saved successfully!")

        st.sidebar.markdown('</div>', unsafe_allow_html=True)

    def render_medication_form(self):
        """Render medication input form"""
        st.sidebar.markdown('<div class="sidebar-section">', unsafe_allow_html=True)
        st.sidebar.markdown("### 💊 Medications")

        with st.sidebar.expander("Manage Medications", expanded=False):
            medications = get_user_medications(self.user_id)

            meds_input = st.text_area(
                "Current Medications",
                value=", ".join(medications),
                help="Enter medications separated by commas",
                height=80
            )

            if st.button("💾 Save Medications", use_container_width=True):
                meds_list = [m.strip() for m in meds_input.split(",") if m.strip()]
                save_user_medications(self.user_id, meds_list)
                UIComponents.render_success_message("Medications updated successfully!")

        st.sidebar.markdown('</div>', unsafe_allow_html=True)

    def render_file_upload(self):
        """Render PDF file upload section"""
        st.sidebar.markdown('<div class="sidebar-section">', unsafe_allow_html=True)
        st.sidebar.markdown("### 📄 Upload Report")

        # Ensure user_id is initialized and valid
        if not self.user_id or self.user_id == "None":
            self.user_id = get_or_create_user_id()

        uploaded_file = st.sidebar.file_uploader(
            "Choose PDF Report",
            type=["pdf"],
            help="Upload your genetic or health report in PDF format"
        )

        if uploaded_file:
            try:
                # Process the uploaded file
                fake_upload = self._create_upload_wrapper(uploaded_file)
                file_path = save_pdf_file(fake_upload, uploaded_file.name, self.user_id)

                UIComponents.render_success_message(f"File uploaded: {uploaded_file.name}")

                # Extract gene context
                context_path = store_gene_context(file_path, self.user_id)
                UIComponents.render_success_message("Genetic data processed successfully!")

            except Exception as e:
                st.sidebar.error(f"Upload failed: {str(e)}")

        st.sidebar.markdown('</div>', unsafe_allow_html=True)

        # Display user ID for reference
        user_id_str = str(self.user_id) if self.user_id is not None else "N/A"
        if user_id_str != "N/A":
            st.sidebar.markdown(f"**User ID:** `{user_id_str[:8]}...`")
        else:
            st.sidebar.markdown("**User ID:** Not available")

    def _get_index(self, value, options):
        """Get index of value in options list, with fallback"""
        try:
            return options.index(value)
        except ValueError:
            return 0

    def _create_upload_wrapper(self, uploaded_file):
        """Create upload file wrapper for compatibility"""
        class StreamlitUploadFile:
            def __init__(self, file, filename):
                self.file = file
                self.filename = filename
                self.content_type = "application/pdf"

        return StreamlitUploadFile(io.BytesIO(uploaded_file.read()), uploaded_file.name)

# Chatbot Integration Functions
def render_simple_chatbot(user_id):
    """Render simple chatbot interface"""

    # Initialize chatbot
    if "simple_bot" not in st.session_state:
        st.session_state.simple_bot = SimplePharmaBot()

    bot = st.session_state.simple_bot

    if not bot.is_available():
        st.error("🔑 Please configure your OpenAI API key to use the chatbot.")
        return

    st.markdown("### 🤖 AI Health Assistant")
    st.markdown("*Ask me about your medications and genetic testing*")

    # Get user context from profile
    user_context = get_user_context(user_id)
    print(f"User context for chatbot: {user_context}")
    # Display chat messages
    for message in st.session_state.chat_messages:
        with st.chat_message(message["role"]):
            st.write(message["content"])

    # Chat input
    if prompt := st.chat_input("Ask about your health, medications, or genetic testing..."):
        # Add user message
        st.session_state.chat_messages.append({"role": "user", "content": prompt})

        with st.chat_message("user"):
            st.write(prompt)

        # Get bot response
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                response = bot.get_response(prompt, user_context)
                st.write(response)
                st.session_state.chat_messages.append({"role": "assistant", "content": response})

    # Simple controls
    col1, col2 = st.columns(2)
    with col1:
        if st.button("🗑️ Clear Chat"):
            st.session_state.chat_messages = []
            st.rerun()

    with col2:
        if st.button("💡 Example Questions"):
            examples = [
                "What genetic tests might help with my medications?",
                "How do genetics affect drug side effects?", 
                "Should I be concerned about drug interactions?"
            ]
            for example in examples:
                st.write(f"• {example}")

def get_user_context(user_id):
    """Get simple user context for chatbot"""
    try:
        profile = get_user_profile(user_id)

        context_parts = []

        # Add medications
        meds = profile.get("medications", [])
        if meds:
            context_parts.append(f"Medications: {', '.join(meds)}")

        # Add genetic info
        import ast
        gene_context = profile.get("gene_context", {})
        if isinstance(gene_context, str):
            try:
                gene_context = ast.literal_eval(gene_context)
            except Exception:
                gene_context = {}
        if gene_context and isinstance(gene_context, dict):
            variants = gene_context.get("gene_variants", [])
            if variants:
                context_parts.append(f"Genetic variants: {', '.join(variants)}")
            additional_context = gene_context.get("additional_context", "")
            if additional_context:
                context_parts.append(f"Genetic context: {additional_context}")

        # Add all demographics
        info = profile.get("info", {})
        if info and isinstance(info, dict):
            for key, value in info.items():
                if value:
                    context_parts.append(f"{key.capitalize()}: {value}")

        return "; ".join(context_parts)

    except Exception:
        return ""

# Main Layout Manager
def create_layout(user_id):
    """Create the main application layout"""
    sidebar_manager = SidebarManager(user_id)

    # Render sidebar
    sidebar_manager.render_navigation()
    sidebar_manager.render_chatbot_section()  # Add chatbot section

    # Main content area
    if st.session_state.get("show_profile", False):
        # Show profile view
        profile_manager = ProfileManager(user_id)
        profile_manager.render_profile()

        # Add back button
        if st.button("← Back to Dashboard"):
            st.session_state["show_profile"] = False
            st.rerun()
    else:
        # Show dashboard view
        render_dashboard(sidebar_manager)

    # Show chatbot if activated (at the bottom)
    if st.session_state.get("show_chatbot", False):
        st.markdown("---")
        render_simple_chatbot(user_id)

        if st.button("❌ Close Chat"):
            st.session_state["show_chatbot"] = False
            st.rerun()

def render_dashboard(sidebar_manager):
    """Render the main dashboard"""
    st.markdown("# 🏥 Health Profile Dashboard")
    st.markdown("Welcome to your personal health management system with AI assistance.")

    # Render sidebar forms
    sidebar_manager.render_user_info_form()
    sidebar_manager.render_medication_form()
    sidebar_manager.render_file_upload()

    # Main dashboard content
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="health-card">
            <div class="card-header">📊 Profile Status</div>
            <div class="card-content">
                Track your health information completeness and genetic data processing status.
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="health-card">
            <div class="card-header">💊 Medication Tracking</div>
            <div class="card-content">
                Manage your current medications and track potential genetic interactions.
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="health-card">
            <div class="card-header">🧬 Genetic Insights</div>
            <div class="card-content">
                Upload genetic reports to get personalized health recommendations.
            </div>
        </div>
        """, unsafe_allow_html=True)

    # Add AI Assistant card if chatbot is available
    if CHATBOT_AVAILABLE:
        st.markdown("""
        <div class="health-card">
            <div class="card-header">🤖 AI Health Assistant</div>
            <div class="card-content">
                Get personalized answers about your medications and genetic testing.
            </div>
        </div>
        """, unsafe_allow_html=True)

        if st.button("🚀 Start AI Chat", key="dashboard_chat_start"):
            st.session_state["show_chatbot"] = True
            st.rerun()

# Helper functions (keeping compatibility with original)
def get_or_create_user_id():
    """Wrapper for session manager method"""
    return SessionManager.get_or_create_user_id()

if __name__ == "__main__":
    main()
