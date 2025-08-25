import pandas as pd


def calcular_dados_demograficos(imprimir_dados=True):
    # Carrega o arquivo CSV com dados demográficos
    df = pd.read_csv('adult.data.csv')

    # Conta o número de pessoas de cada raça no dataset
    contagem_racas = df['race'].value_counts()

    # Calcula a idade média dos homens
    idade_media_homens = round(df[df['sex'] == 'Male']['age'].mean(), 1)

    # Calcula a porcentagem de pessoas com diploma de bacharel
    total_pessoas = len(df)
    contagem_bachareis = len(df[df['education'] == 'Bachelors'])
    porcentagem_bachareis = round((contagem_bachareis / total_pessoas) * 100, 1)

    # Separa pessoas com e sem educação avançada (Bachelors, Masters ou Doctorate)
    educacao_avancada = df[df['education'].isin(['Bachelors', 'Masters', 'Doctorate'])]
    educacao_basica = df[~df['education'].isin(['Bachelors', 'Masters', 'Doctorate'])]

    # Calcula porcentagem de pessoas com salário >50K em cada grupo educacional
    educacao_avancada_ricos = round((len(educacao_avancada[educacao_avancada['salary'] == '>50K']) / len(educacao_avancada)) * 100, 1)
    educacao_basica_ricos = round((len(educacao_basica[educacao_basica['salary'] == '>50K']) / len(educacao_basica)) * 100, 1)

    # Encontra o número mínimo de horas trabalhadas por semana
    horas_minimas_trabalho = df['hours-per-week'].min()

    # Calcula porcentagem de pessoas que trabalham o mínimo de horas e ganham >50K
    trabalhadores_minimos = df[df['hours-per-week'] == horas_minimas_trabalho]
    num_trabalhadores_minimos = len(trabalhadores_minimos)
    
    ricos_trabalhadores_minimos = len(trabalhadores_minimos[trabalhadores_minimos['salary'] == '>50K'])
    porcentagem_ricos_minimos = round((ricos_trabalhadores_minimos / num_trabalhadores_minimos) * 100, 1)

    # Encontra o país com maior porcentagem de pessoas ganhando >50K
    estatisticas_paises = df.groupby('native-country').apply(
        lambda x: round((len(x[x['salary'] == '>50K']) / len(x)) * 100, 1), include_groups=False
    ).sort_values(ascending=False)
    
    pais_maior_renda = estatisticas_paises.index[0]
    porcentagem_maior_renda_pais = estatisticas_paises.iloc[0]

    # Identifica a ocupação mais popular entre indianos que ganham >50K
    indianos_ricos = df[(df['native-country'] == 'India') & (df['salary'] == '>50K')]
    ocupacao_popular_india = indianos_ricos['occupation'].mode()[0]

    # Exibe os resultados se solicitado
    if imprimir_dados:
        print("Número de cada raça:\n", contagem_racas) 
        print("Idade média dos homens:", idade_media_homens)
        print(f"Porcentagem com diploma de bacharel: {porcentagem_bachareis}%")
        print(f"Porcentagem com educação avançada que ganham >50K: {educacao_avancada_ricos}%")
        print(f"Porcentagem sem educação avançada que ganham >50K: {educacao_basica_ricos}%")
        print(f"Tempo mínimo de trabalho: {horas_minimas_trabalho} horas/semana")
        print(f"Porcentagem de ricos entre aqueles que trabalham menos horas: {porcentagem_ricos_minimos}%")
        print("País com maior porcentagem de ricos:", pais_maior_renda)
        print(f"Maior porcentagem de pessoas ricas no país: {porcentagem_maior_renda_pais}%")
        print("Principais ocupações na Índia:", ocupacao_popular_india)

    # Retorna dicionário com todos os resultados calculados
    return {
        'race_count': contagem_racas,
        'average_age_men': idade_media_homens,
        'percentage_bachelors': porcentagem_bachareis,
        'higher_education_rich': educacao_avancada_ricos,
        'lower_education_rich': educacao_basica_ricos,
        'min_work_hours': horas_minimas_trabalho,
        'rich_percentage': porcentagem_ricos_minimos,
        'highest_earning_country': pais_maior_renda,
        'highest_earning_country_percentage': porcentagem_maior_renda_pais,
        'top_IN_occupation': ocupacao_popular_india
    }
