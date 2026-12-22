from datetime import date

from gazette.spiders.base.procede_portal import BaseProcedePortalSpider


class BaParamirimSpider(BaseProcedePortalSpider):
    TERRITORY_ID = "2923605"
    name = "ba_paramirim"
    allowed_domains = ["paramirim.ba.gov.br", "procede.api.br", "procede.org"]
    base_url = "https://paramirim.ba.gov.br"
    start_date = date(2021, 1, 5)
