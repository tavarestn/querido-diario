from datetime import date

from gazette.spiders.base.procede_portal import BaseProcedePortalSpider


class BaItaguacuDaBahiaSpider(BaseProcedePortalSpider):
    TERRITORY_ID = "2915353"
    name = "ba_itaguacu_da_bahia"
    allowed_domains = ["itaguacudabahia.ba.gov.br", "procede.api.br", "procede.org"]
    base_url = "https://itaguacudabahia.ba.gov.br"
    start_date = date(2020, 2, 4)
