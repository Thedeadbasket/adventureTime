import os
from dotenv import load_dotenv
import requests
import json
import time

load_dotenv()
api_key = os.getenv('API-KEY')
api_url = 'https://europe.api.riotgames.com/riot/account/v1/accounts/by-riot-id/ToxicBasket/EUW'


url = api_url + '&api_key=' + api_key
apiKey = '&api_key=' + api_key

req = requests.get(url)

max_pages = 3


all_puuids = set()
all_matchIds = set()
ranks = ['BRONZE', 'SILVER']

divisions  = ['IV', 'III', 'II', 'I']





def getSummonerByRank(currenRang, currentDivision, currentPage):
    api_url_ranks = 'https://euw1.api.riotgames.com/lol/league-exp/v4/entries/RANKED_SOLO_5x5/' + currenRang + '/' + currentDivision
    page = '?page=' + str(currentPage) + apiKey
    lol = api_url_ranks + page
    rel = requests.get(lol)
    rawdata = rel.json()
    


    if rel.status_code == 249:
        print('waiting 3min')
        time.sleep(180)
       
    elif rel.status_code == 401:
        print ('idk what happend')
        return rel.status_code
    
    return rawdata




def getMoreRanks():
    for rank in ranks:
        for division in divisions :
            print(f'\n=== {rank} {division} ===')
            page = 1
            while page <= max_pages:
                print(f'Seite {page}...', end=' ')
                data = getSummonerByRank(rank, division, page)
                puuids = [entry["puuid"] for entry in data if "puuid" in entry]
                all_puuids.update(puuids)
                print(f'{len(puuids)} PUUIDs')
                page += 1

    with open('all_puuids.json', 'w') as f:
        json.dump(list(all_puuids), f, indent=2)
    print(f'\n {len(all_puuids)} eindeutige PUUIDs gespeichert')




def getMatchIds():
    i = 0
    with open('all_puuids.json', 'r') as file:
        data = json.load(file)

    
    
    for i, puuid in enumerate(data):
        url = f'https://europe.api.riotgames.com/lol/match/v5/matches/by-puuid/{puuid}/ids?start=0&count=5' + apiKey
        req = requests.get(url)

        if req.status_code == 200:
            match_ids = req.json()
            all_matchIds.update(match_ids)
            print(f'Haben {len(all_matchIds)} MatchIDs gefunden')
        elif req.status_code == 429:
            print('Warten...')
            time.sleep(125)
        else: 
            print('andere Fehler dont know')
    with open('all_matchIds.json', 'w') as f:
        json.dump(list(all_matchIds), f, indent=2)
    print(f'\n {len(all_matchIds)} eindeutige MatchIDs gespeichert')



getMatchIds()
    
