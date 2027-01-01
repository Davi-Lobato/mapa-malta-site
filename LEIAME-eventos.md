# eventos.json

A lista de eventos que o app Mapa de Malta baixa. Uma tarefa semanal envia uma nova versão para um ramo `claude/`, e
`.github/workflows/eventos.yml` a confere com `.github/conferir.py` e a publica. Uma lista recusada não muda nada.

- `updated`: o dia da pesquisa, AAAA-MM-DD.
- `sources`: cada fonte tem `name` e `url` (https). O app mostra o link.
- `events`: `source` (uma das fontes), `title`, `place`, `locality`, e `days` (lista de dias) ou `from` e `to` (todos os dias do
  período). `time` é opcional: horário, preço ou aviso curto. Textos em português do Brasil, sem links, com até 160 letras.

Localidades (Gozo: MT-10, 13, 14, 16, 22, 36, 37, 42, 45, 50, 52, 61, 62, 65; Comino fica em MT-13):

- MT-01 Attard (com Ta’ Qali)
- MT-02 Balzan
- MT-03 Birgu
- MT-04 Birkirkara
- MT-05 Birżebbuġa
- MT-06 Cospicua
- MT-07 Dingli
- MT-08 Fgura
- MT-09 Floriana
- MT-10 Fontana
- MT-11 Gudja
- MT-12 Gżira
- MT-13 Għajnsielem
- MT-14 Għarb
- MT-15 Għargħur
- MT-16 Għasri
- MT-17 Għaxaq
- MT-18 Ħamrun
- MT-19 Iklin
- MT-20 Senglea
- MT-21 Kalkara
- MT-22 Kerċem
- MT-23 Kirkop
- MT-24 Lija
- MT-25 Luqa
- MT-26 Marsa
- MT-27 Marsaskala
- MT-28 Marsaxlokk
- MT-29 Mdina
- MT-30 Mellieħa
- MT-31 Mġarr
- MT-32 Mosta
- MT-33 Mqabba
- MT-34 Msida
- MT-35 Mtarfa
- MT-36 Munxar
- MT-37 Nadur
- MT-38 Naxxar
- MT-39 Paola
- MT-40 Pembroke
- MT-41 Pietà
- MT-42 Qala
- MT-43 Qormi
- MT-44 Qrendi
- MT-45 Victoria
- MT-46 Rabat
- MT-47 Safi
- MT-48 St. Julian's
- MT-49 San Ġwann
- MT-50 San Lawrenz
- MT-51 St. Paul's Bay
- MT-52 Sannat
- MT-53 Santa Luċija
- MT-54 Santa Venera
- MT-55 Siġġiewi
- MT-56 Sliema
- MT-57 Swieqi
- MT-58 Ta' Xbiex
- MT-59 Tarxien
- MT-60 Valletta
- MT-61 Xagħra
- MT-62 Xewkija
- MT-63 Xgħajra
- MT-64 Żabbar
- MT-65 Żebbuġ (Gozo, com Marsalforn)
- MT-66 Żebbuġ (Malta)
- MT-67 Żejtun
- MT-68 Żurrieq

## Cuidados na pesquisa

- A agenda de eventsingozo.com mostra só alguns eventos por página, a partir do dia pedido. Um evento que se repete precisa
  ser conferido na própria página dele, dia a dia (`/event/nome/AAAA-MM-DD/`; um dia que não existe leva a outra data).
  Não liste só os dias em que ele apareceu na agenda.
- Sites que juntam eventos de outros (Spotlight Malta, Oazis, What's On) não bastam sozinhos para um evento novo: confirme
  a data com o teatro, o organizador ou a venda oficial de ingressos. Sem essa confirmação, deixe de fora.
- O app acha a posição no mapa pelo nome em `place`. Se o lugar já apareceu na lista, escreva o nome exatamente igual.
