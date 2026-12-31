import requests

url = "https://dswprod.pyramidanalytics.com/API3/ML/predict"

payload = {
    "modelItemId": "9660922b-4a78-4ec7-86fc-073785f6d7a5",
    "format": "CSV",
    "input": "id,[measures].[customerProfile Age],[measures].[customerProfile Cars],[measures].[customerProfile Children],[measures].[customerProfile Income],[customerProfile].[Commute Distance],[customerProfile].[Education],[customerProfile].[Gender],[customerProfile].[Home Owner],[customerProfile].[Marital Status],[customerProfile].[Occupation],[customerProfile].[Purchased Bike],[measures].[transactions Cost],[measures].[transactions Price],[measures].[transactions Sales],1,36.0,0.0,0.0,30000.0,0-1 Miles,Bachelors,Female,No,Married,Clerical,Yes,1461.8627724000003,2318.8288000000002,2387.8288000000002"
}
headers = {
    "paToken": "4242b63b-e9ba-4d0f-9da1-3d53c13ef2dd_encG_1_kk22/iTVMMS7/EZ/pEfJmlBoUhl5YC1HW+cRq2cTYH30R/JRgf7pe11s7lvGgMl5Ve3Ph0UiNXefHxopzjpJt8ti7LmUajXpJzjpse93vW8P1StwEoNVeiobDtVQ1K4k0Mg+puWEURGNRVQ5FW5Xsrgro8XHtqAsWF/aKEauRh4NJ10uEhXCQr3QJwxtcLsb6zyfkNNRoEMxF/akMmJKVQYxwKV7QuSVfXwAFjrq1CTX+WgWM1+0lH/6p3nli8EYnvISFMPVVV1YkhwFZnfXnEKNLoeWQ0mZhO6+nTKDlJBHukqq17M/ZBe10ofT8mjZdRVlSqXh0wz0bl4elkrdSE2/jzNrIbfAXmOMvh5nUKIOz7/0/Y7xlT/ErFUdSnWV7mVFkvireHt0OmkbOjbJhsADqbFqFrrFGHYGSTb5abB71GDISoVmP7IIardnycOCObUyaPxsis7tBtcfv7c+CeSvw+ugFRXHS04BBQXJqx8yDA4cP+dwmbfvLoSi2IpW7pUGGBDbSg65P3M+PUhO0xIZ7RubS3lr37SOt5obRhEgp3c/INKy2QlIndXNjBhjmsjrWvjUd310VB3pS2R/1YTfyRKso7XM4JDQdpNqd0GofArud80GySMP24g/+oQYbGrnJq1hNGA/J5gmrjdjkIpN8nnmty0uSSP/GZrYhwe3yYS98oUeIlsar5V5F/JztPMoGdP7efsEkZM3/9Zmn2F59hI=",
    "Content-Type": "application/json"
}

response = requests.post(url, json=payload, headers=headers)

print(response.json())
