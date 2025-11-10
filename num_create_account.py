import v3_11 as v3
import json
import requests
import sys
import re
import datetime
import time

def l2dict2_p( ledger ):
  #ll=[]
  #print(addr)
  url = "https://api.mainnet.minepi.com/ledgers/" + str(ledger) + "/payments?limit=200"
  #print("url",url)
  session = requests.Session()
  dd = session.get(url, timeout=10)
  #dd = session_get(url,session)
  jd = json.loads(dd.text)
  #time.sleep(3)
  return jd

#11/1 UTC 0:00 https://api.mainnet.minepi.com/ledgers/11477720

#n_st=11477720 - 17280
n_st=11461295 # 10/30 0:00 UTC
n_st=17225760 # 10/15/2024 11:40 PM
#n_st=17198950 # 10/14/2024 8:58 AM
#n_st=17199000
n_st= 17215570
n_st= 17215540
n_st= 17182340	# 2024-10-12T23:59:52Z
n_st= 17215570
n_st= 17132710	# 2024-10-09T23:59:41Z


#n_chk = int(30  * 3600 / 5)
#n_chk = int(3*24  * 3600 / 5) # 51280
#n_chk = 50000
n_chk = 60
n_chk = int(3*24  * 3600 / 5) # 51280

#n_ofs =       3 * 3600 / 5
n_ofs =       0
n_sto = int( n_st - n_ofs )

'''##################################
l_chk=[ "operation_count", "tx_set_operation_count", "closed_at", "sequence" ]
buf="time,"
for xx in l_chk:
  buf+=xx+","
print(buf)
'''##################################

num_mig = 0
s_ttt      = "XX"
s_last_ttt = "XX"
s_dat      = "2XXX-XX-XX"
s_last_dat = "2XXX-XX-XX"
num_last_mig = -1
for ii in range(n_sto, n_sto+n_chk):
  jd_p=l2dict2_p( ii  )
  if '_embedded' in jd_p:
    lp = jd_p['_embedded']['records']
    #print(len(lp))
    if len(lp)>0 :
      s_adat = lp[0]['created_at']
      s_dat = re.sub('T.*Z','',s_adat)
      s_ttt = re.sub('.*T','',s_adat)
      s_ttt = re.sub(':..:..Z','',s_ttt)
      #print(s_ttt)
  if s_ttt=="00" and s_ttt!=s_last_ttt and s_last_dat!=s_dat :
  #if re.match('[0-9][0-9]',s_ttt) and s_ttt!=s_last_ttt and s_last_dat!=s_dat :
      print("###",s_dat,num_mig)
      s_last_dat = s_dat
      s_last_ttt = s_ttt
      num_last_mig = num_mig
      num_mig = 0
  #print(jd_p)
  #print(jd_p['_embedded']['records'])
  if '_embedded' in jd_p:
    lp=jd_p['_embedded']['records']
    for ep in lp:
      #s_adat = ep['created_at']
      #s_dat = re.sub('T.*Z','',s_adat)
      #s_ttt = re.sub('.*T','',s_adat)
      #s_ttt = re.sub(':..:..Z','',s_ttt)
      if ep['type']=="create_account":
        #print(ii,ep['type'],ep['created_at'])
        num_mig+=1
      #print("s_ttt",s_ttt,"   s_last_ttt",s_last_ttt)
        

print("###",s_dat,num_mig,ep['created_at'])
 



exit()
