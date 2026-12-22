from datetime import date

from gazette.spiders.base.procede_portal import BaseProcedePortalSpider


class BaMalhadaSpider(BaseProcedePortalSpider):
    TERRITORY_ID = "2920205"
    name = "ba_malhada"
    allowed_domains = ["malhada.ba.gov.br", "procede.api.br", "procede.org"]
    base_url = "https://malhada.ba.gov.br"
    start_date = date(2017, 1, 2)
