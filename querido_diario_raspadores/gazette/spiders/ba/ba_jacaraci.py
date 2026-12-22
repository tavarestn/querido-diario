from datetime import date

from gazette.spiders.base.procede_portal import BaseProcedePortalSpider


class BaJacaraciSpider(BaseProcedePortalSpider):
    TERRITORY_ID = "2917409"
    name = "ba_jacaraci"
    allowed_domains = ["jacaraci.ba.gov.br", "procede.api.br", "procede.org"]
    base_url = "https://jacaraci.ba.gov.br"
    start_date = date(2019, 1, 3)
