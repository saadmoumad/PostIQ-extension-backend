import requests
import json


def test_api(html_file_path='rent.html', api_url='http://localhost:8000/main'):
    """
    Test the API endpoint with HTML content from a file.
    
    Args:
        html_file_path: Path to the HTML file to test with
        api_url: URL of the API endpoint
    """
    # Read HTML content from file
    try:
        with open(html_file_path, 'r', encoding='utf-8') as f:
            html_content = f.read()
    except FileNotFoundError:
        print(f"Error: File '{html_file_path}' not found.")
        return
    
    # Prepare request payload
    payload = {
        "html_content": html_content
    }
    
    # Make POST request to API
    try:
        print(f"Testing API endpoint: {api_url}")
        print(f"Using HTML file: {html_file_path}")
        print("Sending request...\n")
        
        response = requests.post(api_url, json=payload)
        
        # Check response status
        if response.status_code == 200:
            print("✅ Request successful!")
            print("\nResponse data:")
            result = response.json()
            
            # Print key fields
            print(f"\nHome Status: {result.get('homeStatus')}")
            print(f"Home Type: {result.get('homeType')} -> {result.get('homeType_mapped')}")
            print(f"Bedrooms: {result.get('bedrooms')}")
            print(f"Bathrooms: {result.get('bathrooms')}")
            print(f"Price: {result.get('price')} {result.get('currency')}")
            print(f"Address: {result.get('address')}")
            print(f"Living Area: {result.get('livingArea')}")
            print(f"Laundry Features: {result.get('laundryFeatures')} -> {result.get('laundryFeatures_mapped')}")
            print(f"Parking Features: {result.get('parkingFeatures')} -> {result.get('parkingFeatures_mapped')}")
            print(f"Cooling Features: {result.get('coolingFeatures')} -> {result.get('coolingFeatures_mapped')}")
            print(f"Heating Features: {result.get('heatingFeatures')} -> {result.get('heatingFeatures_mapped')}")
            print(f"Cat Friendly: {result.get('is_cat_friendly')}")
            print(f"Dog Friendly: {result.get('is_dog_friendly')}")
            print(f"Availability Date: {result.get('availability_date')}")
            print(f"Number of Images: {len(result.get('images', {}).get('800', []))}")
            
            # Optionally save full response to file
            print("\n✅ Full response saved to 'api_response.json'")
            with open('api_response.json', 'w', encoding='utf-8') as f:
                json.dump(result, f, indent=2, ensure_ascii=False)
                
        else:
            print(f"❌ Request failed with status code: {response.status_code}")
            print(f"Error message: {response.text}")
            
    except requests.exceptions.ConnectionError:
        print("❌ Error: Could not connect to the API.")
        print("Make sure the server is running with: uvicorn main:app --reload")
    except Exception as e:
        print(f"❌ Error: {str(e)}")


def test_api_with_custom_html(html_content, api_url='http://localhost:8000/main'):
    """
    Test the API endpoint with custom HTML content.
    
    Args:
        html_content: HTML content as string
        api_url: URL of the API endpoint
    """
    payload = {
        "html_content": html_content
    }
    
    try:
        response = requests.post(api_url, json=payload)
        
        if response.status_code == 200:
            return response.json()
        else:
            print(f"Error: {response.status_code} - {response.text}")
            return None
    except Exception as e:
        print(f"Error: {str(e)}")
        return None


if __name__ == "__main__":
    # Test with rent.html
    print("=" * 60)
    print("Testing API with rent.html")
    print("=" * 60)
    test_api('rent.html')
    
    # print("\n" + "=" * 60)
    # print("Testing API with sell.html")
    # print("=" * 60)
    # test_api('sell.html')

