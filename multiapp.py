import streamlit as st

class MultiApp:
    """Framework for combining multiple streamlit applications."""

    def __init__(self):
        self.apps = []

    def add_app(self, title, func):
        """Adds an application to the list of apps.
        Args:
            title (str): The title to display in the sidebar menu.
            func (function): The Python function that executes the app code.
        """
        self.apps.append({
            "title": title,
            "function": func
        })

    def run(self):
        # Create a list of titles for the selectbox menu
        app_titles = [app["title"] for app in self.apps]
        
        # Define a placeholder for the main content area (CRITICAL FOR CLEARING)
        self.main_container = st.container()

        # Add a custom title to the sidebar for clarity (optional, but helpful)
        st.sidebar.title("Calculators Menu") 
        
        # Selectbox creates the navigation menu in the sidebar
        title = st.sidebar.selectbox(
            'Select your choice from drop down list',
            app_titles # Uses the list of titles for the menu
        )

        # Find the dictionary corresponding to the selected title
        selected_app = next((app for app in self.apps if app["title"] == title), None)
        
        if selected_app:
            # --- THE FIX: Clear the container before drawing the new page ---
            self.main_container.empty()
            with self.main_container:
                # Execute the function associated with the selected title
                selected_app['function']()