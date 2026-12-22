from datetime import date

from gazette.spiders.base.procede_portal import BaseProcedePortalSpider


class BaIuiuSpider(BaseProcedePortalSpider):
    TERRITORY_ID = "2917334"
    name = "ba_iuiu"
    allowed_domains = ["iuiu.ba.gov.br", "procede.api.br", "procede.org"]
    base_url = "https://iuiu.ba.gov.br"
    start_date = date(2017, 1, 3)
