# AstroStep Energy 🚀

## Descrição do Projeto
O **AstroStep Energy** é uma solução inovadora de *Energy Harvesting* (colheita de energia) projetada para trajes espaciais. O sistema utiliza sensores piezoelétricos integrados às botas dos astronautas para converter a energia cinética dos passos em eletricidade, otimizando a autonomia energética em missões de exploração em ambientes de baixa gravidade, como a Lua e Marte.

## Funcionalidades
- **Autenticação Segura:** Sistema de cadastro e login para controle de acesso.
- **Simulação Planetária:** Escolha entre diferentes ambientes (Lua ou Marte) para calcular a eficiência energética baseada na gravidade local.
- **Cálculo de Energia:** Processamento em tempo real da geração de Joules (J) por passo.
- **Monitoramento de Bateria:** Exibição da porcentagem de carga acumulada no traje.
- **Menu Interativo:** Interface via terminal intuitiva e de fácil navegação.

## Como Utilizar

### Pré-requisitos
- Python 3.x instalado.

### Passo a Passo
1. Clone este repositório:
   `git clone https://github.com/seu-usuario/astrostep-energy.git`
2. Acesse o diretório do projeto:
   `cd astrostep-energy`
3. Execute o script principal:
   `python astrostep.py`
4. Siga as instruções no menu interativo para realizar o login e iniciar a simulação.

## Modelagem Matemática
O sistema baseia-se nas seguintes equações físicas para determinar a geração de energia:

1. **Força do Passo (F):**
   `P = m * g`
   *(Onde 'm' é a massa do astronauta e 'g' a aceleração da gravidade do corpo celeste)*

2. **Energia Gerada (E):**
   `E = F * d * eficiência`
   *(Onde 'd' é a distância do deslocamento e 'eficiência' o fator de conversão do material piezoelétrico)*

## Autor
- Jean Rodrigues Matias

---
*Desenvolvido para otimização de sistemas de suporte à vida em missões espaciais.*