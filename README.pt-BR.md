# ARA 1222 · Painel de Entregas

**English** · [Português](README.pt-BR.md) · [Español](README.es.md)

![Demo do ARA 1222](assets/demo.gif)

<img src="assets/logo.svg" alt="ARA 1222 logo" width="96" align="left">

**Seus números e metas de entregas, em um painel local.**

Visualiza números e metas de entregas: atingimento, pontualidade, distância, melhores e piores dias e sequências de meta.

<br clear="left">

![Página do ARA 1222](assets/print.png)

## O que faz

- Visualiza números e metas de entregas: atingimento, pontualidade, distância, melhores e piores dias e sequências de meta.
- Página trilíngue: interface completa em inglês (padrão), português e espanhol, seletor EN/PT/ES visível, preferência salva em `localStorage`, layout responsivo nos três idiomas.
- API JSON local e CLI com demo determinística offline (dados fictícios, data de referência fixa 2026-12-17) e gráfico gerado pelo próprio agente.

![Gráfico do ARA 1222 gerado pelo agente](assets/grafico.svg)

## Exemplo real (demo determinística)

```console
$ ./bin/ara1222 demo
ARA 1222 Delivery Dashboard — demo (fictional days) (2026-12-17)
Days: 7 · Delivered: 863/875 (98.63%) · On-time: 93.28%
Failed: 25 · Distance: 3055.3 km · Avg/day: 123.29 · Best goal streak: 2
  2026-12-10: 118/120 (98.33%), on-time 92.37%, failed 4
  2026-12-11: 126/120 (105.0%), on-time 94.44%, failed 2
  2026-12-12: 131/125 (104.8%), on-time 94.66%, failed 1
  2026-12-13: 97/125 (77.6%), on-time 86.6%, failed 9
  2026-12-14: 129/125 (103.2%), on-time 93.8%, failed 3
  2026-12-15: 134/130 (103.08%), on-time 95.52%, failed 2
  2026-12-16: 128/130 (98.46%), on-time 93.75%, failed 4
Recommendations: rec_below_goal, rec_on_time, rec_failed
```

## Como rodar

Requer apenas a biblioteca padrão / runtime de Python — zero dependências, sem conta, sem rede externa.

```console
./bin/ara1222 --version
./bin/ara1222 demo
./bin/ara1222 panel exemplo/dias.json
./bin/ara1222 grafico > assets/grafico.svg
./bin/ara1222 serve        # http://127.0.0.1:12220
make check
```

## API

| Method | Route | Description |
|---|---|---|
| GET | `/` | Trilingual page (EN default / PT / ES) |
| GET | `/api/health` | `{"ok":true,"agente":"ara1222","porta":12220}` |
| GET | `/api/demo` | Deterministic demo result as JSON |
| POST | `/api/panel` | Main analysis; JSON body as in `exemplo/dias.json` |

## Testes

Os testes cobrem o núcleo, a API HTTP e os três idiomas (chaves i18n equivalentes, seletor, preferência salva e os três READMEs linkados). `make check` também compara o gráfico gerado e roda a demo e o exemplo.

```console
make check
```

## Privacidade

Roda só em `127.0.0.1:12220`. Nada sai da sua máquina: sem telemetria, sem CDN, sem nuvem. A entrada fica no seu navegador/terminal, salvo se você mesmo compartilhar.

## Limites honestos

Só visualiza registros inseridos por você; não conecta a transportadoras, GPS ou planilhas, e os totais dependem da entrada.

## Licença

MIT © 2026 allyxzs. Part of the ARA family (12xx — Work, Business & Production).
