import json
import requests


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


def readmac():
  print("Enter MAC addresses (comma or space separated, one per line). Empty line to finish:")
  maclist = []
  while True:
    line = input().strip()
    if not line:
      break
    maclist.extend(m.strip() for m in line.replace(',', ' ').split() if m.strip())
  return maclist


def main():
  maclist = readmac()
  for mac in maclist:
    result = EPbyMac(mac)
    print(mac, result)

if __name__ == "__main__":
  main()
