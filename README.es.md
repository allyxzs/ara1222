# ARA 1222 · Panel de Entregas

**English** · [Português](README.pt-BR.md) · [Español](README.es.md)

![Demostración de ARA 1222](assets/demo.gif)

<img src="assets/logo.svg" alt="ARA 1222 logo" width="96" align="left">

**Sus números y metas de entregas, en un panel local.**

Visualiza números y metas de entregas: cumplimiento, puntualidad, distancia, mejores y peores días y rachas de meta.

<br clear="left">

![Página de ARA 1222](assets/print.png)

## Qué hace

- Visualiza números y metas de entregas: cumplimiento, puntualidad, distancia, mejores y peores días y rachas de meta.
- Página trilingüe: interfaz completa en inglés (predeterminado), portugués y español, selector EN/PT/ES visible, preferencia guardada en `localStorage`, diseño adaptable en los tres idiomas.
- API JSON local y CLI con demostración determinista sin conexión (datos ficticios, fecha de referencia fija 2026-12-17) y gráfico generado por el propio agente.

![Gráfico de ARA 1222 generado por el agente](assets/grafico.svg)

## Ejemplo real (demostración determinista)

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

## Cómo ejecutar

Solo requiere la biblioteca estándar / runtime de Python — cero dependencias, sin cuenta, sin red externa.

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

## Pruebas

Las pruebas cubren el núcleo, la API HTTP y los tres idiomas (claves i18n equivalentes, selector, preferencia guardada y los tres README enlazados). `make check` también compara el gráfico generado y ejecuta la demostración y el ejemplo.

```console
make check
```

## Privacidad

Se ejecuta solo en `127.0.0.1:12220`. Nada sale de su máquina: sin telemetría, sin CDN, sin nube. La entrada queda en su navegador/terminal, salvo que usted la comparta.

## Límites honestos

Solo visualiza registros que usted ingresa; no se conecta a transportistas, GPS ni hojas de cálculo, y los totales dependen de la entrada.

## Licencia

MIT © 2026 allyxzs. Part of the ARA family (12xx — Work, Business & Production).
