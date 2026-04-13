import asyncio
import httpx
import sys

LOG_FILE = "dubai_ingestion.txt"

def log(msg):
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(str(msg) + "\n")

async def main():
    with open(LOG_FILE, "w", encoding="utf-8") as f:
        f.write("")
        
    async with httpx.AsyncClient() as client:
        # Test cadataapi structure
        resp = await client.get("https://cadataapi.state.gov/api/TravelAdvisories")
        data = resp.json().get('data', []) if isinstance(resp.json(), dict) else resp.json()
        
        # print first item keys
        if data:
            log("State Dept Item Keys: " + str(list(data[0].keys()) if isinstance(data[0], dict) else type(data[0])))
            
        log(f"Total State Dept Advisories: {len(data)}")
        ae_items = []
        for adv in data:
            if isinstance(adv, dict):
                country = adv.get('Country', adv.get('CountryCode', adv.get('country', '')))
                if 'AE' in str(country).upper() or 'UNITED ARAB EMIRATES' in str(country).upper() or 'UNITED ARAB EMIRATES' in str(adv).upper():
                    ae_items.append(adv)
        
        log(f"AE Items in State Dept: {len(ae_items)}")
        for i in ae_items:
            log(str(i))
            
        # Test ReliefWeb for AE
        rweb = await client.get(
            "https://api.reliefweb.int/v1/reports",
            params={
                "appname": "SmartTour360_Safety",
                "query[value]": "disaster OR conflict OR violence",
                "filter[field]": "country.name",
                "filter[value]": "United Arab Emirates",
                "limit": 5,
            }
        )
        log("ReliefWeb Total: " + str(rweb.json().get('totalCount')))

if __name__ == "__main__":
    asyncio.run(main())

