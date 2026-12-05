import json, re, urllib.request, urllib.parse, datetime
T=["Oil_Platform_Crew_Transfer.jpg","Williston_North_Dakota_Oil_Field_Oil_Rig_(5894614162).jpg","2026019-FS-SCM-010_(55196746856).jpg",
"FPSO_ARMADA_INTREPID_-_IMO_9183439,_Botlek,_Port_of_Rotterdam.JPG","Skarv,_Norskehavet_(28530082766).jpg","North_Sea_Oil_Rig_(7573694644).jpg","Kizomba_A.jpg",
"Oil_drilling_rig_on_the_Cheleken_Peninsula.jpg",
"US_Navy_090818-N-3392B-002_The_Military_Sealift_Command_offshore_petroleum_distribution_system_ship_MV_Vice_Adm._K.R._Wheeler_(foreground)_and_Military_Sealift_Command_tanker_USNS_Lawrence_H._Gianella_(background)_practice_runn.jpg"]
out={"checked_utc":datetime.datetime.utcnow().isoformat(),"files":{}}
for t in T:
    q=urllib.parse.urlencode({"action":"query","prop":"imageinfo|categories|templates","iiprop":"extmetadata|size|url","format":"json","titles":"File:"+t,"cllimit":"max","tllimit":"max","tlnamespace":"10"})
    r=urllib.request.Request("https://commons.wikimedia.org/w/api.php?"+q,headers={"User-Agent":"DAEKON-licence-check/1.0 (kft.uziel mockup; github.com/daekon-ship)"})
    d=json.load(urllib.request.urlopen(r,timeout=60))
    p=list(d["query"]["pages"].values())[0]
    if "imageinfo" not in p: out["files"][t]={"missing":True}; continue
    ii=p["imageinfo"][0]; m=ii.get("extmetadata",{})
    g=lambda k:(m.get(k) or {}).get("value")
    tpl=[x["title"] for x in p.get("templates",[])]
    flags=[x for x in tpl if any(w in x.lower() for w in ["delete","deletion","copyvio","nsd","npd","nld","no license","no source","flickrreview/failed"])]
    out["files"][t]={"license":g("LicenseShortName"),"license_url":g("LicenseUrl"),"artist":g("Artist"),"credit":g("Credit"),
      "usage_terms":g("UsageTerms"),"restrictions":g("Restrictions"),"size":[ii.get("width"),ii.get("height")],
      "problem_templates":flags,"flickrreview":[x for x in tpl if "flickrreview" in x.lower()],"pd_templates":[x for x in tpl if re.search(r"PD-|CC-zero|Cc-zero|PD-USGov",x)]}
LINKS=["https://creativecommons.org/licenses/by-sa/2.0/","https://creativecommons.org/licenses/by-sa/4.0/","https://creativecommons.org/licenses/by/2.0/","https://creativecommons.org/publicdomain/zero/1.0/"]+["https://commons.wikimedia.org/wiki/File:"+urllib.parse.quote(t) for t in T]
out["links"]={}
for u in LINKS:
    try:
        r=urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"DAEKON-licence-check/1.0"}),timeout=60); out["links"][u]=r.status
    except Exception as e: out["links"][u]=str(e)
json.dump(out,open("public/latvanytervek/uziel/_forras/licenc_2026-12-05_v45.json","w"),ensure_ascii=False,indent=1)
print(json.dumps(out,ensure_ascii=False,indent=1))
