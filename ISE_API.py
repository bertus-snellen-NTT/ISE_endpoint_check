

def EPbyMac(mac):
  url = f"https://{ise}/api/v1/endpoint/{mac}"
  data_headers = {'content-type': 'application/json', 'Accept': 'application/json'}
  d = requests.get(url, headers=data_headers ,auth=(apiuser, passw) ,verify=False)
  if (d.status_code > 199 and d.status_code < 300):
    data = json.loads(d.content)
  else:
    data = {'error': d.status_code}
  return (data)


def GetGroups():
  url = f"https://{ise}/ers/config/endpointgroup?size=100"
  data_headers = {'content-type': 'application/json', 'Accept': 'application/json'}
  d = requests.get(url, headers=data_headers , auth=(apiuser, passw) ,verify=False)
  if (d.status_code > 199 and d.status_code < 300):
    data = json.loads(d.content)
  else:
    data = {'error': d.content, 'status': d.status_code }
  return (data)


def main():
  readmac()

if __name__ == "__main__":
  main()
