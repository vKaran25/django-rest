import requests
 
# endpoint = "https://httpbin.org/status/200"
# endpoint = "https://httpbin.org/anything"
endpoint = "http://127.0.0.1:8000/api/"  #endpoint from my django project     api is the view created in django and now we have django api endpoint
            
#request is a API and get method is built into it (library API)
get_response = requests.get(endpoint,params={"abc":123}, json={"query":"helloworld"})  #emulate HTTP request and sending own data which it will echo back
# print(get_response.text)               # print raw text from response(HTML)
print(get_response.json())             #prints as a pyton dict
# print(get_response.status_code)
# normal HTTP request - (returns) HTML
# REST API HTTP request - (returns) JSON

