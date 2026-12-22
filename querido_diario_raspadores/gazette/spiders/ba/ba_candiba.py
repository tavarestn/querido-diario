from datetime import date

from gazette.spiders.base.procede_portal import BaseProcedePortalSpider


class BaCandibaSpider(BaseProcedePortalSpider):
    TERRITORY_ID = "2906600"
    name = "ba_candiba"
    allowed_domains = ["candiba.ba.gov.br", "procede.api.br", "procede.org"]
    base_url = "https://candiba.ba.gov.br"
    start_date = date(2014, 4, 14)
