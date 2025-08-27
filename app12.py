import streamlit as st

class TeluguStoriesApp:
    def __init__(self):
        if "stories" not in st.session_state:
            st.session_state.stories = []
        if "show_form" not in st.session_state:
            st.session_state.show_form = True

    def _validate_story_data(self, title, author, content, category):
        """Validate required fields"""
        if not title:
            return False, "దయచేసి కథ శీర్షికను ఇవ్వండి!"
        if not author:
            return False, "దయచేసి రచయిత పేరు ఇవ్వండి!"
        if not content:
            return False, "దయచేసి కథ వివరాలు ఇవ్వండి!"
        if not category:
            return False, "దయచేసి ఒక వర్గాన్ని ఎంచుకోండి!"
        return True, None

    def add_new_story(self, title, author, category, content, tags):
        """Add story to session_state"""
        st.session_state.stories.append({
            "title": title,
            "author": author,
            "category": category,
            "content": content,
            "tags": tags
        })

    def render_story_form(self) -> None:
        """Render story submission form"""
        with st.form("story_form", clear_on_submit=True):
            title = st.text_input("కథ శీర్షిక")
            author = st.text_input("రచయిత పేరు")
            category = st.selectbox("వర్గం ఎంచుకోండి", ["కల్పితం", "వాస్తవం", "పిల్లల కథలు", "ఇతర"])
            content = st.text_area("కథ వివరాలు")
            tags_input = st.text_input("ట్యాగ్స్ (కామాతో విడగొట్టండి, గరిష్టంగా 5)")
            submit_button = st.form_submit_button("కథను జోడించండి")

            if submit_button:
                tags = []
                if tags_input:
                    tags = [tag.strip() for tag in tags_input.split(",") if tag.strip()]
                    tags = tags[:5]  # limit to 5

                # validate
                is_valid, error_message = self._validate_story_data(title, author, content, category)
                if is_valid:
                    try:
                        self.add_new_story(title, author, category, content, tags)
                        st.success("✅ మీ కథను విజయవంతంగా జోడించబడింది!")
                        st.session_state.show_form = False
                        st.experimental_rerun()
                    except Exception as e:
                        st.error(f"❌ కథను జోడించడం లో లోపం: {str(e)}")
                else:
                    st.error(f"⚠️ {error_message}")

    def render_statistics(self) -> None:
        """Render platform statistics"""
        st.subheader("📊 వేదిక గణాంకాలు")
        total_stories = len(st.session_state.stories)
        total_authors = len(set(story["author"] for story in st.session_state.stories))
        total_categories = len(set(story["category"] for story in st.session_state.stories))

        st.metric("మొత్తం కథలు", total_stories)
        st.metric("మొత్తం రచయితలు", total_authors)
        st.metric("విభాగాలు", total_categories)

    def render_stories(self) -> None:
        """Show submitted stories"""
        st.subheader("📚 కథల జాబితా")
        if not st.session_state.stories:
            st.info("ఇప్పటివరకు కథలు లేవు. దయచేసి కొత్త కథను జోడించండి.")
        else:
            for story in st.session_state.stories:
                with st.expander(f"{story['title']} - {story['author']}"):
                    st.write(f"**వర్గం**: {story['category']}")
                    st.write(story["content"])
                    if story["tags"]:
                        st.caption("ట్యాగ్స్: " + ", ".join(story["tags"]))


# -------------------- RUN APP --------------------
def main():
    st.set_page_config(page_title="Telugu Stories", page_icon="📖", layout="centered")
    st.title("📖 తెలుగు కథలు #TeluguStories")

    app = TeluguStoriesApp()

    if st.session_state.show_form:
        app.render_story_form()

    app.render_statistics()
    app.render_stories()


if __name__ == "__main__":
    main()
