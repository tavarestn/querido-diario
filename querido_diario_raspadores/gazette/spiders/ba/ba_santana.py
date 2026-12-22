from datetime import date

from gazette.spiders.base.procede_portal import BaseProcedePortalSpider


class BaSantanaSpider(BaseProcedePortalSpider):
    TERRITORY_ID = "2928208"
    name = "ba_santana"
    allowed_domains = ["santana.ba.gov.br", "procede.api.br", "procede.org"]
    base_url = "https://santana.ba.gov.br"
    start_date = date(2023, 2, 7)
