from datetime import date

from gazette.spiders.base.procede_portal import BaseProcedePortalSpider


class BaItambeSpider(BaseProcedePortalSpider):
    TERRITORY_ID = "2915809"
    name = "ba_itambe"
    allowed_domains = ["itambe.ba.gov.br", "procede.api.br", "procede.org"]
    base_url = "https://itambe.ba.gov.br"
    start_date = date(2017, 9, 1)
