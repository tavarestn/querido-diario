from datetime import date

from gazette.spiders.base.procede_portal import BaseProcedePortalSpider


class BaCaculeSpider(BaseProcedePortalSpider):
    TERRITORY_ID = "2905008"
    name = "ba_cacule"
    allowed_domains = ["cacule.ba.gov.br", "procede.api.br", "procede.org"]
    base_url = "https://cacule.ba.gov.br"
    start_date = date(2021, 1, 5)
