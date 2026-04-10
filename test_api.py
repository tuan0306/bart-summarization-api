import requests

def main():
    print("API Text Summary Testing Tool")    
        
    link_pinggy = input("Please paste your Pinggy link here. (example: https://xxx.pinggy.link): ").strip()
    link_pinggy = link_pinggy.rstrip('/') 
    API_URL_GENERATE=f"{link_pinggy}/generate"
    API_URL_HEALTH=f"{link_pinggy}/health"
    API_URL= f"{link_pinggy}/"

    payload = {
        "text": input("\nPlease enter the text you wish to summarize here:\n")
    }

    try:
        response_generate = requests.post(API_URL_GENERATE, json=payload)
        response_health = requests.get(API_URL_HEALTH)
        response = requests.get(API_URL)
        response_generate.raise_for_status()
        response_health.raise_for_status()
        response.raise_for_status()
        
        result_generate = response_generate.json()
        result_health=response_health.json()
        result=response.json()
        
        print("\nSUMMARY OF SUCCESSFUL RESULTS\n")
        
        print('Result of GET /')
        print(f"System Name: {result['system_name']}")
        print(f"Desciption: {result['description']}")
        print(f"Author: {result['author']}")
        
        print('\nResult of GET /health')
        print(f"Status: {result_health['status']}")
        print(f"Model Loaded: {result_health['model_load']}")
        print(f"Message: {result_health['message']}")
        
        print('\nResult of POST /generate')
        print(f"Status: {result_generate['status']}")
        print(f"Summarized Document\n: {result_generate['summarized document']}")
        
    except requests.exceptions.ConnectionError:
        print('Connection Error: The server appears to be turned off')
        print("Make sure Colab is still running and the Pinggy link is not down")
    except requests.exceptions.HTTPError as e:
        print(f"HTTP Error: {e.response.json().get('detail')}")
    except Exception as e:
        print(f"Undertermined Error: {e}")

if __name__ == "__main__":
    main()
