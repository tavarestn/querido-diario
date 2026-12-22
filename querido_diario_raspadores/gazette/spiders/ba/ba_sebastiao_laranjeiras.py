from datetime import date

from gazette.spiders.base.procede_portal import BaseProcedePortalSpider


class BaSebastiaoLaranjeirasSpider(BaseProcedePortalSpider):
    TERRITORY_ID = "2930006"
    name = "ba_sebastiao_laranjeiras"
    allowed_domains = ["sebastiaolaranjeiras.ba.gov.br", "procede.api.br", "procede.org"]
    base_url = "https://sebastiaolaranjeiras.ba.gov.br"
    start_date = date(2014, 12, 17)
