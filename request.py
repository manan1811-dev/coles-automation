# from curl_cffi import requests as re
import requests as re

def request(url):
    headers = {
        'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
        'accept-language': 'en-US,en;q=0.9',
        'cache-control': 'max-age=0',
        'if-modified-since': 'Thu, 12 Feb 2026 01:25:20 GMT',
        'if-none-match': '"5d2-64a965ca30000-gzip"',
        'priority': 'u=0, i',
        'sec-ch-ua': '"Chromium";v="148", "Google Chrome";v="148", "Not/A)Brand";v="99"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-platform': '"Windows"',
        'sec-fetch-dest': 'document',
        'sec-fetch-mode': 'navigate',
        'sec-fetch-site': 'none',
        'sec-fetch-user': '?1',
        'upgrade-insecure-requests': '1',
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36',
        # 'cookie': 'visid_incap_2800108=6bxapm8nT+WMQEdkOBZYZa17HmoAAAAAQUIPAAAAAACkU9TYJOSCR0LDMgw04XhR; incap_ses_988_2800108=bzh2Nz6LLgSn5dr9AhW2Da17HmoAAAAA9b3srBxrv0tyj6Bw3WeCMQ==; s_rnd=91; ld_user=1ee5bd05-3200-4c35-8d3a-a039f6a26668; AMCVS_0B3D037254C7DE490A4C98A6%40AdobeOrg=1; AMCV_0B3D037254C7DE490A4C98A6%40AdobeOrg=179643557%7CMCIDTS%7C20607%7CMCMID%7C06400562240145430213375338369157385705%7CMCAAMLH-1780987438%7C12%7CMCAAMB-1780987438%7CRKhpRz8krg2tLO6pguXWp5olkAcUniQYPHaMWWgdJ3xzPWQmdj0y%7CMCOPTOUT-1780389839s%7CNONE%7CMCAID%7CNONE%7CvVersion%7C5.5.0; sessionId=da538e1a-0729-41a9-8695-068effcb308c; visitorId=5ee207e0-8c10-4006-a58c-51226064cf1f; nlbi_2800108_3037207=vIxSANrLdQPOKc0oQME8pAAAAABZCViZ/uARMhuXrIHmjD5k; analyticsIsLoggedIn=false; ldUserType=anonymous; at_check=true; _gcl_au=1.1.384582956.1780382641; kndctr_0B3D037254C7DE490A4C98A6_AdobeOrg_identity=CiYwNjQwMDU2MjI0MDE0NTQzMDIxMzM3NTMzODM2OTE1NzM4NTcwNVIRCLLUzLjoMxgBKgRJTkQxMAPwAbLUzLjoMw==; kndctr_0B3D037254C7DE490A4C98A6_AdobeOrg_cluster=ind1; BVBRANDID=65f91be7-cf90-4849-b39c-7729f37ca89a; BVBRANDSID=e1996db8-f5e9-48ba-877b-7f98ae8ff8b4; gpv_page=cusp%3Ahome; s_cc=true; _ga=GA1.1.1761916294.1780382646; _fbp=fb.2.1780382645807.75216796329176379; ApplicationGatewayAffinityCORS=ce1dd33cb7cfcf721c38e4c63f5c6894; ApplicationGatewayAffinity=ce1dd33cb7cfcf721c38e4c63f5c6894; nlbi_2800108=xm8dMaNhkkluOgMYQME8pAAAAAB5xK8LhpEwJAaidIatw2tB; nlbi_2800108_3084695=zzzYB/NVnQlMqhPsQME8pAAAAADRlz3bTzPetEY9v2aakhKi; s_ecid=MCMID|06400562240145430213375338369157385705; nlbi_2800108_2670698=hPoSC4DUHzzE7EK8QME8pAAAAADsSKaaAtr501KOouzkXinn; s_ips=585; visid_incap_3206490=5CAA4QdaQtKerPVQE9uCaQV9HmoAAAAAQUIPAAAAAAB3LRxTOn4WkXRFU/Y3aND9; nlbi_3206490=7iFefc7PPX9P2N6Mzp3KBgAAAACE3GEgAirouGp2aUhS3HiZ; incap_ses_988_3206490=MblKFMevGV/MeN79AhW2DQZ9HmoAAAAAtHnIbKn0vHsYEHkEA8pcIg==; gpv_pathNode=product%20details%3Aimages%3Azoom; s_sq=colesonline-coles-global-prod%3D%2526c.%2526a.%2526activitymap.%2526page%253Dcusp%25253Aproduct%25253Aproduct-details%2526link%253Dclose%252520dialog%2526region%253Dproduct-image-zoom-modal%2526pageIDType%253D1%2526.activitymap%2526.a%2526.c%2526pid%253Dcusp%25253Aproduct%25253Aproduct-details%2526pidt%253D1%2526oid%253Dfunctionrm%252528%252529%25257B%25257D%2526oidt%253D2%2526ot%253DSUBMIT; s_tp=4057; s_ppv=cusp%253Aproduct%253Aproduct-details%2C14%2C100%2C14%2C4057%2C6%2C6; _ga_C8RCBCKHNM=GS2.1.s1780382645$o1$g1$t1780383448$j60$l0$h0; OptanonConsent=isGpcEnabled=0&datestamp=Tue+Jun+02+2026+12%3A29%3A49+GMT%2B0530+(India+Standard+Time)&version=202603.1.0&browserGpcFlag=0&isIABGlobal=false&hosts=&consentId=4bbdce4e-596c-4e3b-8070-64f01c687ef9&interactionCount=1&isAnonUser=1&prevHadToken=0&landingPath=https%3A%2F%2Fwww.coles.com.au%2F&groups=BG4%3A1%2CC0003%3A1%2CC0004%3A1%2CC0002%3A1%2CC0001%3A1&crTime=1780382662804; nlbi_2800108_2147483392=o8eHbkL/FmudhzWZQME8pAAAAABlMtg+497076bkougEFc/0; reese84=3:FIFf0x7xH2foC2acdWRNcg==:kN1rDgfsSxQRncs3+YsMCS7H52Vvi6kJMoI5FiSEyJOx/GMOu7DCBUABVHx6K33lFoyczgQVW0Lx2cGlODjttQAvyKN98BnE8t4GWJtpQlq3oLVNiNUM0P4tcG+1cXSu+BMdiYft4bWHQywnbhx1kNw+uONT8mAQ51t3B74glzU=:pVarsT+LAmIOafEb2VEjilpFMis0Bh9pCTg3q31AZNo=:IZRVwUPo9irQ0To78whZh3FRJdUGtbOoFrC5FXsy51gbRlJAicemM6X4ONEi7V0PkAbbC5jdwW/Jrlf0r8So8g1zRWjwtO7+pQ81/TeC639uLmuT0h+lftTKN365R13sjl4SSl7jOhQNrMqKm997u/KwTFufDFzyz6hO7nJw2Ro5nzmdkQRVibys9dtCaF9gbnzqdzww6KxqFr8eLCoboD7/7zShvvQtLddPWMKT3DnwKThRYXWz7EDGUMoC5P91xWnBMwRYRDh736V4xpHE7ytH6tjYNA7ffU49AdvfGr0N6Ou4tu8B6vI49qHO9BOd0cqh/HVhghIb:; mbox=session#d2229e17d00e43bd80fe5ad7fc4bd5da#1780385450|PC#d2229e17d00e43bd80fe5ad7fc4bd5da.41_0#1843628390',
    }

    response = re.get(url, headers=headers)

    if response.status_code == 200:
        return response.text
    else:
        print(f"Request failed with status code: {response.status_code}")
        return None