import httpx


class UrjaPortalClient:

    def __init__(self):
        self.base_url = "https://urja-ops.flockenergy.tech"

        # Keep cookies between requests
        self.client = httpx.Client(
            follow_redirects=True,
            timeout=30.0
        )

    def login(self):

        payload = {
            "email": "operator@urja.local",
            "password": "urja-ops-2026"
        }

        headers = {
            "Accept": "application/json",
            "Content-Type": "application/x-www-form-urlencoded",
            "Origin": "https://urja-ops.flockenergy.tech",
            "Referer": "https://urja-ops.flockenergy.tech/login",
            "X-SvelteKit-Action": "true",
            "User-Agent": "Mozilla/5.0"
        }

        response = self.client.post(
            f"{self.base_url}/login",
            data=payload,
            headers=headers
        )

        print("=" * 60)
        print("LOGIN RESPONSE")
        print("=" * 60)
        print("Status Code :", response.status_code)
        print("Response    :", response.text)
        print("Cookies     :", self.client.cookies)
        print("=" * 60)

        return response

    def get_meters(self):

        # Login first
        self.login()

        response = self.client.get(
            f"{self.base_url}/portal/meters/search?q=&page=1"
        )

        print("=" * 60)
        print("METER RESPONSE")
        print("=" * 60)
        print("Status Code :", response.status_code)
        print("Response    :", response.text[:500])
        print("=" * 60)

        return response.json()

    def get_meter_geo(self, meter_id):

        self.login()

        response = self.client.get(
            f"{self.base_url}/portal/meters/{meter_id}/geo"
        )

        print("=" * 60)
        print("GEO RESPONSE")
        print("=" * 60)
        print("Status Code :", response.status_code)
        print("Response    :", response.text)
        print("=" * 60)

        return response.json()

    def get_meter_energy(self, meter_id):

        self.login()

        response = self.client.get(
            f"{self.base_url}/portal/meters/{meter_id}/energy"
        )

        print("=" * 60)
        print("ENERGY RESPONSE")
        print("=" * 60)
        print("Status Code :", response.status_code)
        print("Response    :", response.text[:500])
        print("=" * 60)

        return response.json()