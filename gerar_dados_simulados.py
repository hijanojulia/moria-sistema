#!/usr/bin/env python3
"""
Eu gero os dados SIMULADOS da Moriá para estudo.
Nada aqui é venda real. Preços reais de 05/12/2026, fornadas ter/sex,
Americana + KaBuM!. Seed fixa para reproduzir.
"""
import csv, random, datetime, pathlib, json, collections
random.seed(42)
base = pathlib.Path(__file__).parent / "dados"; base.mkdir(exist_ok=True)

produtos = [
 # id, nome, preco, custo_unitario_estimado, categoria
 ("intenso","Brownie Intenso sem adição de açúcar",15.00,4.50,"brownie"),
 ("castanhas","Brownie Castanhas sem adição de açúcar",18.00,5.80,"brownie"),
 ("geleia","Geleia caseira de morango sem açúcar 150ml",28.00,9.00,"geleia"),
 ("degustacao","Degustação 1+1",29.00,9.20,"kit"),
 ("kit4","Kit 4 brownies",59.00,17.50,"kit"),
 ("kitcafe","Kit café",39.00,12.00,"kit"),
]
# custo: brownie receita ~R$2,06/pedaço + embalagem/entrega rateada (estimativa de estudo)
pesos = [0.34,0.22,0.08,0.14,0.12,0.10]

bairros = ["Centro","Jardim Girassol","Vila Frezzarin","Cidade Jardim","Jardim São Paulo","Parque Universitário","Vila Belvedere","Jardim da Paz"]
origens = ["Instagram","Indicação","KaBuM!","WhatsApp","Parceria fitness"]
clientes=[]
for i in range(1,651):
    canal = "KaBuM!" if random.random()<0.28 else "Americana"
    clientes.append({
        "cliente_id":f"C{i:04d}","nome_simulado":f"Cliente simulada {i:03d}",
        "canal":canal,"bairro_ou_local":"KaBuM! Limeira" if canal=="KaBuM!" else random.choice(bairros),
        "origem": "KaBuM!" if canal=="KaBuM!" else random.choice(origens),
        "treina": random.choice(["sim","sim","sim","não informado"]),
        "data_cadastro": (datetime.date(2026,7,1)+datetime.timedelta(days=random.randint(0,150))).isoformat(),
        "simulado":"sim",
    })

# fornadas ter/sex por 6 meses: jul-dez 2026
inicio=datetime.date(2026,7,1); fim=datetime.date(2026,12,31)
fornadas=[inicio+datetime.timedelta(days=d) for d in range((fim-inicio).days+1)
          if (inicio+datetime.timedelta(days=d)).weekday() in (1,4)]  # ter=1 sex=4

pedidos=[]; itens=[]; pid=1
for idx,data in enumerate(fornadas):
    # crescimento simulado ao longo do tempo + sexta mais forte
    base_n = 8 + idx*0.35
    n = max(4,int(random.gauss(base_n*(1.25 if data.weekday()==4 else 1.0),3)))
    for _ in range(n):
        cli=random.choice(clientes)
        # recompra: clientes antigos têm mais chance (simples: escolha ponderada por id baixo)
        if random.random()<0.35:
            cli=random.choice(clientes[:200])
        qtd_itens = random.choices([1,2,3],weights=[0.62,0.28,0.10])[0]
        total=0; custo=0; linhas=[]
        for _ in range(qtd_itens):
            p=random.choices(produtos,weights=pesos)[0]
            q=random.choices([1,2],weights=[0.85,0.15])[0]
            linhas.append((p,q)); total+=p[2]*q; custo+=p[3]*q
        entrega = 0 if cli["canal"]=="KaBuM!" or total>=59 else 7.00
        pedidos.append({
            "pedido_id":f"P{pid:05d}","data":data.isoformat(),
            "dia_semana":"sexta" if data.weekday()==4 else "terça",
            "cliente_id":cli["cliente_id"],"canal":cli["canal"],
            "subtotal":f"{total:.2f}","entrega":f"{entrega:.2f}","total":f"{total+entrega:.2f}",
            "custo_estimado":f"{custo:.2f}","margem_estimada":f"{total-custo:.2f}",
            "pagamento":random.choice(["Pix","Pix","Pix","Cartão"]),
            "simulado":"sim",
        })
        for p,q in linhas:
            itens.append({"pedido_id":f"P{pid:05d}","data":data.isoformat(),"produto_id":p[0],
                          "produto":p[1],"quantidade":q,"preco_unitario":f"{p[2]:.2f}",
                          "receita":f"{p[2]*q:.2f}","custo_estimado":f"{p[3]*q:.2f}","simulado":"sim"})
        pid+=1

custos=[]
for data in fornadas:
    custos.append({"data":data.isoformat(),"fornada":"sexta" if data.weekday()==4 else "terça",
                   "ingredientes_estimado":f"{random.uniform(90,220):.2f}",
                   "embalagem_estimado":f"{random.uniform(20,55):.2f}",
                   "gas_energia_estimado":f"{random.uniform(12,28):.2f}","simulado":"sim"})

def write(name, rows):
    with open(base/name,"w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)

write("clientes_simulados.csv",clientes)
write("produtos.csv",[{"produto_id":p[0],"produto":p[1],"preco_real_2026_12_05":p[2],"custo_unitario_estimado":p[3],"categoria":p[4],"simulado":"preço real, custo estimado"} for p in produtos])
write("pedidos_simulados.csv",pedidos)
write("itens_pedido_simulados.csv",itens)
write("custos_fornada_simulados.csv",custos)

# insights
receita=sum(float(p["subtotal"]) for p in pedidos); margem=sum(float(p["margem_estimada"]) for p in pedidos)
ticket=receita/len(pedidos)
por_cliente=collections.Counter(p["cliente_id"] for p in pedidos)
recompra=sum(1 for c,n in por_cliente.items() if n>1)/len(por_cliente)
por_prod=collections.Counter(); rec_prod=collections.Counter()
for it in itens: por_prod[it["produto_id"]]+=int(it["quantidade"]); rec_prod[it["produto_id"]]+=float(it["receita"])
por_dia=collections.Counter(p["dia_semana"] for p in pedidos)
por_canal=collections.Counter(p["canal"] for p in pedidos)
por_mes=collections.Counter(); rec_mes=collections.Counter()
for p in pedidos: por_mes[p["data"][:7]]+=1; rec_mes[p["data"][:7]]+=float(p["subtotal"])
insights={
 "periodo":"2026-07-01 a 2026-12-31 (SIMULADO)","fornadas":len(fornadas),
 "clientes_simulados":len(clientes),"clientes_com_pedido":len(por_cliente),
 "pedidos":len(pedidos),"itens":len(itens),
 "receita_simulada":round(receita,2),"margem_estimada_simulada":round(margem,2),
 "margem_pct":round(100*margem/receita,1),"ticket_medio":round(ticket,2),
 "recompra_pct_clientes_com_pedido":round(100*recompra,1),
 "pedidos_por_dia":dict(por_dia),"pedidos_por_canal":dict(por_canal),
 "unidades_por_produto":dict(por_prod.most_common()),
 "receita_por_produto":{k:round(v,2) for k,v in rec_prod.most_common()},
 "pedidos_por_mes":dict(sorted(por_mes.items())),
 "receita_por_mes":{k:round(v,2) for k,v in sorted(rec_mes.items())},
 "lucro_mensal_medio_estimado":round(margem/6,2),
}
(base/"insights_simulados.json").write_text(json.dumps(insights,ensure_ascii=False,indent=2),encoding="utf-8")
print(json.dumps(insights,ensure_ascii=False,indent=2))
# validações
assert all(datetime.date.fromisoformat(p["data"]).weekday() in (1,4) for p in pedidos)
assert abs(sum(float(i["receita"]) for i in itens)-receita)<0.01
print("OK validações: só ter/sex, itens somam receita")
