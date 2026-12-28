import os, json, time, hashlib, requests
from urllib.parse import quote

OUT = 'pesquisa/fontes-primarias/provas'
os.makedirs(OUT, exist_ok=True)
os.makedirs(OUT + '/txt', exist_ok=True)

files = [
 # PC MA 26 Investigador
 ('PC_MA_26_INVESTIGADOR','AAED06B47981545300F40651E70CBB8BE7667FB9484DF6A09CC437F80DBEC4AB.pdf','banca_pcma26_investigador_edital.pdf','Edital nº 1 - Abertura - Atualizado conforme retificações (13/07/2026)'),
 ('PC_MA_26_INVESTIGADOR','B1027A398201AAD450FE4815DFE2C82CABB3301DFBA4AE3C7F5F384750920650.pdf','banca_pcma26_investigador_prova_obj_g1.pdf','PROVA OBJETIVA - GRUPO I - CONHECIMENTOS GERAIS'),
 ('PC_MA_26_INVESTIGADOR','B5B9F4CEAC39D60644B73E376A56A7EA554D6F9510EBB2696074EA61E641958F.pdf','banca_pcma26_investigador_prova_obj_g2.pdf','PROVA OBJETIVA - GRUPO II - CONHECIMENTOS ESPECÍFICOS'),
 ('PC_MA_26_INVESTIGADOR','B0100234349B7B8A732A12F6AB19F96E829CF2B688BA52C0D4CA83136D613934.pdf','banca_pcma26_investigador_gab_prelim_g1.pdf','GABARITO PRELIMINAR - GRUPO I'),
 ('PC_MA_26_INVESTIGADOR','F4E2513C8F776541E1E3154F71E4975B34F25F6E4A808A6B24A15FBE73629C08.pdf','banca_pcma26_investigador_gab_prelim_g2.pdf','GABARITO PRELIMINAR - GRUPO II'),
 ('PC_MA_26_INVESTIGADOR','7E271625AF812ED202F47B1DA7CFC99E3BD368E59153C961CC5C42CABB6F7098.pdf','banca_pcma26_investigador_prova_disc.pdf','PROVA DISCURSIVA'),
 ('PC_MA_26_INVESTIGADOR','7A0A4D02B9F1116BBCC780889B68A9AB3AD36C21D775ABAC9449265EFB4A4912.pdf','banca_pcma26_investigador_padrao_disc.pdf','PADRÃO PRELIMINAR DE RESPOSTA - PROVA DISCURSIVA'),
 # PC AL 26
 ('PC_AL_26','5D5AD5B60F3E7BDD8865B1E3FB9965D652ADB351313D202E409B68BE1CEEFCC5.pdf','banca_pcal26_edital.pdf','Edital nº 1 - Abertura (03/07/2026)'),
 ('PC_AL_26','5A84644957AADC448D34ABC8774DBDCFB9334AEF7F888794F6C97B0A108F87A7.pdf','banca_pcal26_prova_obj_basicos.pdf','PROVA OBJETIVA - CONHECIMENTOS BÁSICOS PARA TODOS OS CARGOS'),
 ('PC_AL_26','B4569E730FC128A1AB875BDAD2E75F70EAF95C5A80491D22EA2C04EC74D3FC3A.pdf','banca_pcal26_prova_obj_esp_c1.pdf','PROVA OBJETIVA - CONHECIMENTOS ESPECÍFICOS - CARGO 1'),
 ('PC_AL_26','9CBBD472478A7BB37D897ED8FF10BA0938E84AB0A20FF5917C164B3C82E258EB.pdf','banca_pcal26_prova_obj_esp_c2.pdf','PROVA OBJETIVA - CONHECIMENTOS ESPECÍFICOS - CARGO 2'),
 ('PC_AL_26','9713E10643E09F9FE3770F2ED6CF09DD1E14ABC1454BBE8B85C40193C173F176.pdf','banca_pcal26_gab_prelim_basicos.pdf','GABARITO PRELIMINAR - CONHECIMENTOS BÁSICOS'),
 ('PC_AL_26','E0A923BC1F50E5A3A2D899351E4D9EBED536B0E18FCD5CEE63D612BB02C52BB6.pdf','banca_pcal26_prova_disc_c1.pdf','PROVA DISCURSIVA – CARGO 1'),
 ('PC_AL_26','0899AD5CFAAD740D83CDB823F21456E447C1CF1F95D74D3E2C1C4F20C49C54F8.pdf','banca_pcal26_padrao_disc_c1.pdf','PADRÃO PRELIMINAR DE RESPOSTA – PROVA DISCURSIVA – CARGO 1'),
 # PC DF 26 Delegado
 ('PC_DF_26_DELEGADO','0D616074EFE30F97B69C0B62003B1A66CA3330166AC50F786225B864E24A5443.pdf','banca_pcdf26_delegado_edital.pdf','Edital nº 1 - Abertura - atualizado conforme retificações'),
 ('PC_DF_26_DELEGADO','710BA7293977732DDD213CAE2E329E52507C348D3E446135F8978861CDA880F1.pdf','banca_pcdf26_delegado_prova_obj.pdf','PROVA OBJETIVA (P1) E GABARITO PRELIMINAR COM JUSTIFICATIVAS'),
 ('PC_DF_26_DELEGADO','B7FE9DD999164CDBF489CB9BA6AEBDB71557DFE872BCA5C82D4C04D8C26ADF9A.pdf','banca_pcdf26_delegado_prova_disc.pdf','PROVA DISCURSIVA'),
 ('PC_DF_26_DELEGADO','36640AF4FE123A064E3020F97373A4101716B94F99325C64E8C9F57AACA99B7E.pdf','banca_pcdf26_delegado_padrao_disc.pdf','PADRÃO DEFINITIVO DE RESPOSTAS – PROVA DISCURSIVA'),
 # PF 25
 ('PF_25','Ed_1_PF_25_Abertura.pdf','banca_pf25_edital.pdf','Edital nº 1 - Abertura'),
 ('PF_25','106_PF_002_01.pdf','banca_pf25_prova_obj_cargo2.pdf','PROVA OBJETIVA – CONHECIMENTOS ESPECÍFICOS – CARGO 2'),
 ('PF_25','B918D6A805194D299F15922339CA17D2C3921BF015DFD2B258EEFFE487A53F22.pdf','banca_pf25_gab_def_cargo2.pdf','GABARITO DEFINITIVO – CONHECIMENTOS ESPECÍFICOS – CARGO 2'),
 ('PF_25','PROVA DISCURSIVA – CARGO 2.pdf','banca_pf25_prova_disc_cargo2.pdf','PROVA DISCURSIVA – CARGO 2'),
 ('PF_25','A42D73A37D7C3C84265EBA68F0A8DD2ED24B7FDF2000A0D0C52DE4DB78A1DCC2.pdf','banca_pf25_padrao_disc_cargo2.pdf','PADRÃO DEFINITIVO DE RESPOSTA – PROVA DISCURSIVA – CARGO 2'),
 # PC CE 25 Delegado
 ('PC_CE_25_DELEGADO','Ed_1_2025_PC_CE_Delegado_Abertura.pdf','banca_pcce25_delegado_edital.pdf','Edital nº 1 – Abertura'),
 ('PC_CE_25_DELEGADO','084_PC_CE_001_01.pdf','banca_pcce25_delegado_prova_obj.pdf','PROVA OBJETIVA'),
 ('PC_CE_25_DELEGADO','Gab_Definitivo_084_PC_CE_001_01.pdf','banca_pcce25_delegado_gab_def.pdf','GABARITO DEFINITIVO – PROVA OBJETIVA'),
 ('PC_CE_25_DELEGADO','084_PC_CE_001_DISC.pdf','banca_pcce25_delegado_prova_disc.pdf','PROVA DISCURSIVA (P2)'),
 ('PC_CE_25_DELEGADO','PADRÃO DE RESPOSTA DEFINITIVO - PROVA DISCURSIVA P2.pdf','banca_pcce25_delegado_padrao_disc.pdf','PADRÃO DEFINITIVO DE RESPOSTAS – PROVA DISCURSIVA (P2)'),
 # PC PE 26
 ('PC_PE_26','19E649EFD47D414D072E0EBB585FDBE3E315F1A3D8F6C94626FB29E70ECB66FB.pdf','banca_pcpe26_edital.pdf','Edital nº 1 - Abertura - Atualizado conforme retificações'),
 # PC TO 26 outros cargos (apenas comparacao de formato discursivo)
 ('PC_TO_26_DELEGADO','20F85C2861FDA6790000B75AB78FB5EB2F52852F2C4A79DD9485CB5CF670254D.pdf','banca_pcto26_delegado_edital.pdf','Edital nº 1 - Abertura'),
 ('PC_TO_26_PERITO','6BD799F3624F0A60B59873FC1C2865080DB1E698A6038F25831F5775C44EFD89.pdf','banca_pcto26_perito_edital.pdf','Edital nº 1 - Abertura'),
 # CBM TO 22
 ('CBM_TO_22','ED_1_2022_CBM_TO_ABERTURA.PDF','banca_cbmto22_edital.pdf','Edital nº 1 – Abertura'),
 ('CBM_TO_22','795_CBM_TO_001_01.PDF','banca_cbmto22_prova_obj_c1.pdf','PROVA OBJETIVA - CARGO 1'),
]

s = requests.Session(); s.headers.update({'User-Agent':'Mozilla/5.0'})
manifest = []
for ev, fn, out, desc in files:
    slug = ev.lower()
    url = f'https://cdn.cebraspe.org.br/concursos/{slug}/arquivos/{quote(fn)}'
    dst = os.path.join(OUT, out)
    ok = False
    for attempt in range(3):
        try:
            r = s.get(url, timeout=120)
            if r.status_code == 200 and r.content[:4] == b'%PDF':
                open(dst,'wb').write(r.content)
                ok = True
                break
            else:
                print('FAIL', out, r.status_code, r.content[:60])
                break
        except Exception as e:
            print('ERR', out, repr(e)[:150]); time.sleep(2)
    if ok:
        b = open(dst,'rb').read()
        h = hashlib.sha256(b).hexdigest()
        manifest.append({'evento': ev, 'arquivo_origem': fn, 'url': url, 'descricao': desc, 'arquivo_local': dst, 'bytes': len(b), 'sha256': h})
        print('OK', out, len(b), h[:12])
    time.sleep(0.3)

json.dump(manifest, open('pesquisa/dados/bancas_manifest_downloads.json','w',encoding='utf-8'), ensure_ascii=False, indent=2)
print('TOTAL OK', len(manifest), 'de', len(files))
