_AI Generated, **Verified**_

Integrating Django with React can create a powerful web application combining the backend strengths of Django with the frontend capabilities of React. This guide will walk you through setting up a Django project with a React frontend.

### Prerequisites

Before you begin, ensure you have the following installed on your system:

*   Python 3.x
*   Node.js and npm (Node Package Manager)
*   pip (Python Package Installer)
*   Django
*   Create React App

### Step 1: Set Up Django Project

1.  **Create a Virtual Environment:**
    
        python -m venv env
        source env/bin/activate  # On Windows use env\Scripts\activate
        
        
    
2.  **Install Django:**
    
    `pip install django`
    
3.  **Start a new Django project:**
    
    `django-admin startproject myproject cd myproject`
    
4.  **Create a Django app:**
    
    `python manage.py startapp myapp`
    
5.  **Configure Django Settings:**
    
    In `myproject/settings.py`, add your new app to the `INSTALLED_APPS` list:
    
    `INSTALLED_APPS = [ ... 'myapp', ]`
    
6.  **Run Migrations:**
    
    `python manage.py migrate`
    
7.  **Start the Development Server:**
    
    `python manage.py runserver`
    

### Step 2: Set Up React Project

1.  **Create a New React Application:**
    
    `npx create-react-app frontend`
    
2.  **Change into the React App Directory:**
    
    `cd frontend`
    
3.  **Start the React Development Server:**
    
    `npm start`
    

### Step 3: Integrate React with Django

1.  **Build React for Production:**
    
    In the `frontend` directory, build the React app:
    
    `npm run build`
    
    This will create a `build` directory with the production build of your app.
    
2.  **Configure Django to serve React build:**
    
    Update the `DIRS` in `settings.py` to point to `frontend/build`
    
    `‘DIRS’: [os.path.join(BASE_DIR, ‘frontend/build’)]`
3.  **Create a View for Serving React:**
    
    In `myapp/views.py`, create a view to serve the React app:
    
    `from django.shortcuts import render`
    
        def index(request):
            return render(request, 'index.html')
        
    
4.  **Create a URL Pattern:**
    
    In `myapp/urls.py`, add a URL pattern for the React app:
    
    `from django.urls import path   from .views import index  `
    
    `urlpatterns = [   path(’’, index, name=‘index’),   ]`
    
5.  **Configure Django to Serve Static Files:**
    
    In `myproject/settings.py`, add the following configuration:
    
        STATIC_URL = '/static/'
        STATICFILES_DIRS = [
            os.path.join(BASE_DIR, 'myapp/static'),
        ]
        
    
6.  **Run Django Development Server:**
    
    Start the Django development server:
    
    `python manage.py runserver`
    
    Visit `http://localhost:8000` to see your React app served by Django.
    

Conclusion
----------

You’ve now set up a Django project with a React frontend. This setup allows you to build a robust backend with Django while leveraging the dynamic, responsive capabilities of React for your frontend. Happy coding!

`Feel free to adjust the content based on your specific requirements or preferences.`