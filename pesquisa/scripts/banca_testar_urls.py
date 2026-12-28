import requests
tests = [
 ('pc_ma_26_investigador','AAED06B47981545300F40651E70CBB8BE7667FB9484DF6A09CC437F80DBEC4AB.pdf'),
 ('pc_al_26','5D5AD5B60F3E7BDD8865B1E3FB9965D652ADB351313D202E409B68BE1CEEFCC5.pdf'),
 ('pc_df_26_delegado','0D616074EFE30F97B69C0B62003B1A66CA3330166AC50F786225B864E24A5443.pdf'),
 ('pc_to_26_delegado','20F85C2861FDA6790000B75AB78FB5EB2F52852F2C4A79DD9485CB5CF670254D.pdf'),
 ('pf_25','Ed_1_PF_25_Abertura.pdf'),
 ('pc_ce_25_delegado','Ed_1_2025_PC_CE_Delegado_Abertura.pdf'),
 ('pc_pe_26','19E649EFD47D414D072E0EBB585FDBE3E315F1A3D8F6C94626FB29E70ECB66FB.pdf'),
]
s = requests.Session(); s.headers.update({'User-Agent':'Mozilla/5.0'})
for ev, fn in tests:
    url = f'https://cdn.cebraspe.org.br/concursos/{ev}/arquivos/{fn}'
    try:
        r = s.head(url, timeout=30, allow_redirects=True)
        print(ev, r.status_code, r.headers.get('content-type'), r.headers.get('content-length'), url[:110])
    except Exception as e:
        print(ev, 'ERR', repr(e))
