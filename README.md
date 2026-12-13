Recomendações técnicas à equipe de manutenção
Apoós a análises exploratórias e do agrupamento realizado com o algoritmo K-Means, é visivel algumas melhorias

As principais recomendações são:
1. Foram identificados mais falhas no clusters 0 e 3: tem a maioria dos defeitos, a caracteristica mais clara é estarem com a vibração média elevada.
2. Ir checando a principalmente temperatura: os valores médios da temperatura são bem elevados nas máquinas defeituosas, enquanto a corrente elétrica também apresenta números elevados.
3. Falta produtividade: os valores de produtividade caem em máquinas defeituosas, provavelmente necessidade de para e consertos constantes.
4. Fazer monitoramento continuo: Identificar essas características com monitoramento por mais tempo, com mais dados será possível apontar precisamente quais características são perigosas.

Questões:

Com base nos resultados apresentados na dashboard, respondam às seguintes perguntas:

1. Qual cluster apresenta a maior concentração de máquinas defeituosas?

Com a análise deo gráfico do cootovelo, foi escolhido clusters, sendo o cluster 0 com mais defeitos, com 14 defeituosas.

2. Quais características operacionais são predominantes nessegrupo?

Temperatura, vibração média e corrente elevadas.

3. Existem máquinas não defeituosas com comportamento semelhante ao das máquinas defeituosas? Justifiquem.

As máquinas defeituosas tiveram em geral um dados da temperatura, vibração média e corrente elevadas. Mas há máquinas, como por exemplo a M10 que apresenta os dados de uma máquina não defeituosa, quando na realidade ela é defeituosa.

4. Alterar o número de clusters melhora a interpretação dos dados? Comparem os resultados para K = 2, K = 3 e K = 4.

Com 2 Clusters ele separou as máquinas com a temperatura alta com a baixa, mas ainda estão muito misturados, não ajudando para encontrar  máquinas defeituosas.
Com 3 Clusters já se identifica bem as máquinas defeituosas.
Com 4 também se é criado dois grupos de máquinas defituosas, com temperatura mais mediana e outra mais elevada.

5. Como os agrupamentos obtidos podem auxiliar a empresa na elaboração de uma estratégia de manutenção preditiva?

Tendo esses dados em mãos, junto com um monitoramente continuo, será possível identificar quando as máquinas estão próximas dessas características de perigo, assim fazendo manutenções preditivas.
