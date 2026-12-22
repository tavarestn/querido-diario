from datetime import date

from gazette.spiders.base.procede_portal import BaseProcedePortalSpider


class BaItabunaSpider(BaseProcedePortalSpider):
    TERRITORY_ID = "2914802"
    name = "ba_itabuna"
    allowed_domains = ["itabuna.ba.gov.br", "procede.api.br", "procede.org"]
    base_url = "https://itabuna.ba.gov.br"
    start_date = date(2023, 3, 3)
