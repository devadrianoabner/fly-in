# Mapa de Estudos & Escada de Evolução — `fly-in`

> **Diretório de trabalho:** `/home/adrianda/cc/fly-in/studies`  
> **Objetivo:** Dominar Python do fundamento à arquitetura, com autonomia total para explicar e defender cada decisão técnica nas avaliações da 42.  
> **Registro Casa Astrid:** Documento vivo para mapear não só *o que* foi aprendido, mas *como* cada conceito encaixou melhor.

---

## 1. Dinâmicas de Aprendizado (Base Adaptável)

A abordagem de cada escopo ou degrau será decidida em conjunto antes de começar, podendo alternar entre:

- **Mesa de Cluster (Debate + Contraste com C):** Entender o porquê da ferramenta, o que o Python abstrai por baixo dos panos (memória, ponteiros, complexidade) e como o mesmo problema seria resolvido em C.
- **Mini-Sistema Vivo:** Aplicar os conceitos em um projeto pequeno com propósito lógico (joguinho, esteira, simulador de turnos) que evolui a cada ferramenta nova, evitando exercícios artificiais isolados.
- **Banca da 42 Invertida:** Simulação de defesa técnica ao final de cada marco (*"por que essa estrutura?", "qual o custo disso?", "como evita deadlock?"*).

---

## 2. Mapa de Escopos

### Escopo 1 — Dados & Coleções
*Como o Python organiza, acessa e manipula memória dinâmica.*

- **Básico:** `list` (`.append`, `.pop`, índices negativos, slicing), `tuple` (imutabilidade).
- **Intermediário:** `dict` (tabelas hash, mapeamento chave → valor), `set` (pertencimento em $O(1)$), list/dict comprehensions.
- **Avançado:** `collections.deque` (fila eficiente em $O(1)$ nas pontas), `heapq` (fila de prioridade / min-heap).
- **Papel no `fly-in`:** Representar o mapa (lista de adjacência), rastrear nós visitados sem custo linear, gerir filas de busca e priorizar rotas por custo.

---

### Escopo 2 — Modelagem & Contratos
*Como estruturar código limpo, legível e seguro contra entradas quebradas.*

- **Básico:** Funções puras, `unpacking`, manipulação de strings e parsing básico de arquivos.
- **Intermediário:** Orientação a Objetos prática (`class`, `self`, métodos), `@dataclass` para modelar dados sem boilerplate.
- **Avançado:** Type hints rigorosos (`mypy`, `flake8`), validação defensiva de entradas e separação clara de responsabilidades.
- **Papel no `fly-in`:** Ler e validar o mapa de entrada sem quebrar em casos de borda e modelar entidades claras (`Zone`, `Drone`, `Graph`) fáceis de explicar na avaliação.

---

### Escopo 3 — Grafos & Pathfinding
*Como navegar conexões e encontrar caminhos eficientes sem bibliotecas externas.*

- **Básico:** Construção de grafo na mão (nós e arestas via `dict` + `list`) e **BFS** (menor número de saltos).
- **Intermediário:** **Dijkstra** (caminhos mínimos com pesos/custos diferentes usando `heapq`).
- **Avançado:** **A\*** (busca informada com heurística e trade-offs de performance).
- **Papel no `fly-in`:** Calcular rotas válidas e otimizadas entre origem e destino, sabendo justificar por que determinado algoritmo vence em cada topologia de mapa.

---

### Escopo 4 — Simulação & Concorrência em Turnos
*Como coordenar múltiplos agentes no tempo sem colisões nem travamentos.*

- **Básico:** Loop de turnos, estados discretos e movimentação passo a passo.
- **Intermediário:** Tabela de reservas `(nó, turno)` e `(aresta, turno)` para controle de capacidade e conflitos.
- **Avançado:** **Space-Time Pathfinding** (espera estratégica, desvio de gargalos e prevenção de deadlocks).
- **Papel no `fly-in`:** Orquestrar múltiplos drones simultaneamente respeitando limites de capacidade das zonas — a mesma lógica de concorrência do C, traduzida para turnos discretos.

---

## 3. Escada de Evolução (Fatias Verticais)

Em vez de esgotar um escopo inteiro antes de tocar no próximo, avançamos por degraus que combinam ferramentas que se conversam:

| Degrau | Foco Combinado | Marco de Domínio | Status |
| :--- | :--- | :--- | :--- |
| **Degrau 1 — Fundação Dinâmica** | Escopo 1 (Básico/Interm.) + Escopo 2 (Básico) | Manipular `list`, `dict`, `set` e funções limpas entendendo custo de tempo e memória em contraste com C. | `[ ]` Em preparação |
| **Degrau 2 — O Mapa Vivo** | Escopo 2 (Interm.) + Escopo 3 (Básico) | Modelar entidades com classes/`@dataclass`, montar um grafo na mão e percorrer com BFS. | `[ ]` Pendente |
| **Degrau 3 — Rotas Inteligentes** | Escopo 1 (Avançado) + Escopo 3 (Interm./Avançado) | Destravar `deque` e `heapq` para evoluir de BFS para Dijkstra / A\*, justificando cada escolha. | `[ ]` Pendente |
| **Degrau 4 — Orquestração & Defesa** | Escopo 4 (Completo) + Escopo 2 (Avançado) | Simular múltiplos agentes por turno com tabela de reservas, tipagem sólida e defesa completa estilo 42. | `[ ]` Pendente |

---

## 4. Diário de Bordo — Registro Casa Astrid

> *Espaço para registrar, ao final de cada escopo/degrau, qual abordagem funcionou melhor, insights importantes e pontos de atenção.*

### Degrau 1 — Fundação Dinâmica
- **Abordagem escolhida:** *(a definir no debate)*
- **Insights / Viradas de chave:**
- **O que funcionou / O que evitar:**

### Degrau 2 — O Mapa Vivo
- **Abordagem escolhida:**
- **Insights / Viradas de chave:**
- **O que funcionou / O que evitar:**

### Degrau 3 — Rotas Inteligentes
- **Abordagem escolhida:**
- **Insights / Viradas de chave:**
- **O que funcionou / O que evitar:**

### Degrau 4 — Orquestração & Defesa
- **Abordagem escolhida:**
- **Insights / Viradas de chave:**
- **O que funcionou / O que evitar:**