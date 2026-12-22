from datetime import date

from gazette.spiders.base.procede_portal import BaseProcedePortalSpider


class BaRiachoDeSantanaSpider(BaseProcedePortalSpider):
    TERRITORY_ID = "2926400"
    name = "ba_riacho_de_santana"
    allowed_domains = ["riachodesantana.ba.gov.br", "procede.api.br", "procede.org"]
    base_url = "https://riachodesantana.ba.gov.br"
    start_date = date(2015, 1, 6)
