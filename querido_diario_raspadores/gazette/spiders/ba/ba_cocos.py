from datetime import date

from gazette.spiders.base.procede_portal import BaseProcedePortalSpider


class BaCocosSpider(BaseProcedePortalSpider):
    TERRITORY_ID = "2908101"
    name = "ba_cocos"
    allowed_domains = ["cocos.ba.gov.br", "procede.api.br", "procede.org"]
    base_url = "https://cocos.ba.gov.br"
    start_date = date(2019, 1, 2)
