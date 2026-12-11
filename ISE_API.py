import getpass
import json
import os
import requests
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

configfile = 'ise_config.json'


def getconfig():
  global ise, apiuser, passw
  if os.path.isfile(configfile):
    with open(configfile) as f:
      config = json.load(f)
  else:
    config = {}
  if not config.get('ise'):
    config['ise'] = input('ISE server address: ').strip()
  if not config.get('apiuser'):
    config['apiuser'] = input('API user: ').strip()
  if not config.get('passw'):
    config['passw'] = getpass.getpass('API password: ')
  with open(configfile, 'w') as f:
    json.dump(config, f)
  ise = config['ise']
  apiuser = config['apiuser']
  passw = config['passw']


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


def GetGroup(groupid):
  url = f"https://{ise}/ers/config/endpointgroup/{groupid}"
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
  getconfig()
  maclist = readmac()
  for mac in maclist:
    result = EPbyMac(mac)
    if result.get('error') == 404:
      #print(mac, 'not found')
      gname = "not found"
      gdesc = ""
      continue
    
    if result.get('groupId'):
      group = GetGroup(result['groupId']).get('EndPointGroup', {})
      gname = group.get('name', '')
      gdesc = group.get('description', '')
    
    print(f"{mac}  {gname}   {gdesc} " )
     
if __name__ == "__main__":
  main()
