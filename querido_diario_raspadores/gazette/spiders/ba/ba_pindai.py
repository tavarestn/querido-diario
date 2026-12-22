from datetime import date

from gazette.spiders.base.procede_portal import BaseProcedePortalSpider


class BaPindaiSpider(BaseProcedePortalSpider):
    TERRITORY_ID = "2924504"
    name = "ba_pindai"
    allowed_domains = ["pindai.ba.gov.br", "procede.api.br", "procede.org"]
    base_url = "https://pindai.ba.gov.br"
    start_date = date(2014, 5, 2)
