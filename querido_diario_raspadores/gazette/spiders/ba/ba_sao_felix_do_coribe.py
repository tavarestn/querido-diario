from datetime import date

from gazette.spiders.base.procede_portal import BaseProcedePortalSpider


class BaSaoFelixDoCoribeSpider(BaseProcedePortalSpider):
    TERRITORY_ID = "2929057"
    name = "ba_sao_felix_do_coribe"
    allowed_domains = ["saofelixdocoribe.ba.gov.br", "procede.api.br", "procede.org"]
    base_url = "https://saofelixdocoribe.ba.gov.br"
    start_date = date(2017, 7, 12)
