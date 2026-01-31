import logging
import azure.functions as func
import requests
import re

# Define the Azure Function App
app = func.FunctionApp(http_auth_level=func.AuthLevel.ANONYMOUS)

@app.route(route="http_trigger")
def http_trigger(req: func.HttpRequest) -> func.HttpResponse:
    logging.info("Python HTTP trigger function processed a request.")

    # URL of the data catalog page
    url = "https://catalog.data.gov/dataset?q=&sort=metadata_created+desc"

    try:
        # Fetch the page content
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        
        # Update regex pattern to correctly extract dataset links
        match = re.search(r'<h3[^>]*class="dataset-heading"[^>]*>\s*<a\s+href="([^"]+)"', response.text, re.IGNORECASE)

        if match:
            full_link = "https://catalog.data.gov" + match.group(1)
            return func.HttpResponse(f"First dataset link: {full_link}", status_code=200)
        else:
            return func.HttpResponse("No dataset links found on the page.", status_code=404)
    except requests.exceptions.RequestException as e:
        logging.error(f"Error fetching URL: {e}")
        return func.HttpResponse(f"Failed to fetch the URL: {str(e)}", status_code=500)