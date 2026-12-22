from datetime import date

from gazette.spiders.base.procede_portal import BaseProcedePortalSpider


class BaLicinioDeAlmeidaSpider(BaseProcedePortalSpider):
    TERRITORY_ID = "2919405"
    name = "ba_licinio_de_almeida"
    allowed_domains = ["liciniodealmeida.ba.gov.br", "procede.api.br", "procede.org"]
    base_url = "https://liciniodealmeida.ba.gov.br"
    start_date = date(2018, 12, 13)
