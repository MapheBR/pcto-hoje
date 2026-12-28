import requests, json, time, os
ids = ["PC_TO_26_OFICIAL","PC_TO_26_DELEGADO","PC_TO_26_PERITO","PC_AL_26","PC_DF_26_DELEGADO","PC_MA_26_DELEGADO","PC_MA_26_INVESTIGADOR","PC_PE_26","PF_25","PC_CE_25_DELEGADO","PC_PE_23","PC_MG_25_TPAG","PC_DF_24_ADM","PF_25_ADM","SEAP_PE_26","SEAP_MA_26_INSPETOR_MONITOR","SEAP_MA_26_ESPECIALISTA_ASSISTENTE","CBM_AL_26","CBM_MA_26","PM_AL_26","PM_MA_26","PM_DF_25_CFO","PERICIA_OFICIAL_MA_26","CBM_TO_22","CBM_TO_21","PC_AL_22_DELEGADO","PC_AL_21","PC_PB_21","PC_SE_21","PC_RJ_21_DELEGADO","POLC_AL_22","PRF_21","PF_21","PM_SC_23_SOLDADO","PM_SC_23_OFICIAL"]
s = requests.Session(); s.headers.update({'User-Agent':'Mozilla/5.0','Accept':'application/json'})
os.makedirs('pesquisa/dados/eventos_cebraspe', exist_ok=True)
for i in ids:
    try:
        r = s.get('https://apis.cebraspe.org.br/cebraspe/eventos/' + i, timeout=60)
        print('==', i, r.status_code, len(r.content))
        if r.status_code == 200:
            d = r.json()
            open(f'pesquisa/dados/eventos_cebraspe/{i}.json','wb').write(r.content)
            print('   ', d.get('eventoNomeCompleto'), '| ano', d.get('eventoAno'), '| vagas', d.get('eventoTotalVagas'), '| status', d.get('eventoStatus'))
            for a in (d.get('arquivosEdital') or []):
                print('    EDITAL:', a.get('dataArquivo'), '|', a.get('descricaoArquivo'), '|', a.get('nomeArquivo'))
            g = d.get('arquivosGabarito') or []
            print('    gabaritos:', len(g), [x.get('descricaoArquivo') for x in g[:4]])
    except Exception as e:
        print('ERR', i, repr(e))
    time.sleep(0.4)
