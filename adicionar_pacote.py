import json, os, re
DATA_DIR = 'data'
EXTRA_ITEMS = [
  [
    "квартира",
    "apartamento",
    "Я снимаю маленькую квартиру.",
    "Eu alugo um apartamento pequeno.",
    "casa"
  ],
  [
    "комната",
    "quarto / cômodo",
    "В этой комнате много света.",
    "Neste quarto tem muita luz.",
    "casa"
  ],
  [
    "кухня",
    "cozinha",
    "Завтрак уже на кухне.",
    "O café da manhã já está na cozinha.",
    "casa"
  ],
  [
    "ванная",
    "banheiro (com banheira)",
    "Ванная сейчас занята.",
    "O banheiro está ocupado agora.",
    "casa"
  ],
  [
    "туалет",
    "banheiro / lavabo",
    "Где здесь туалет?",
    "Onde fica o banheiro aqui?",
    "casa"
  ],
  [
    "спальня",
    "quarto de dormir",
    "Наша спальня очень тихая.",
    "Nosso quarto é muito silencioso.",
    "casa"
  ],
  [
    "гостиная",
    "sala de estar",
    "Мы смотрим фильм в гостиной.",
    "Estamos vendo um filme na sala.",
    "casa"
  ],
  [
    "балкон",
    "varanda",
    "Выйдем на балкон?",
    "Vamos sair na varanda?",
    "casa"
  ],
  [
    "коридор",
    "corredor",
    "Оставь обувь в коридоре.",
    "Deixe os sapatos no corredor.",
    "casa"
  ],
  [
    "дверь",
    "porta",
    "Закрой, пожалуйста, дверь.",
    "Feche a porta, por favor.",
    "casa"
  ],
  [
    "окно",
    "janela",
    "Открой окно, здесь жарко.",
    "Abra a janela, aqui está quente.",
    "casa"
  ],
  [
    "стена",
    "parede",
    "На стене висит картина.",
    "Um quadro está pendurado na parede.",
    "casa"
  ],
  [
    "пол",
    "chão / piso",
    "Пол ещё мокрый.",
    "O chão ainda está molhado.",
    "casa"
  ],
  [
    "потолок",
    "teto",
    "Высокий потолок в комнате.",
    "Teto alto no quarto.",
    "casa"
  ],
  [
    "крыша",
    "telhado",
    "На крыше сидит голубь.",
    "Um pombo está sentado no telhado.",
    "casa"
  ],
  [
    "лестница",
    "escada",
    "Поднимемся по лестнице.",
    "Vamos subir pela escada.",
    "casa"
  ],
  [
    "лифт",
    "elevador",
    "Лифт сегодня не работает.",
    "O elevador não funciona hoje.",
    "casa"
  ],
  [
    "кровать",
    "cama",
    "Я хочу лечь в кровать.",
    "Quero deitar na cama.",
    "casa"
  ],
  [
    "диван",
    "sofá",
    "Сядь на диван.",
    "Sente no sofá.",
    "casa"
  ],
  [
    "стол",
    "mesa",
    "Книга лежит на столе.",
    "O livro está em cima da mesa.",
    "casa"
  ],
  [
    "стул",
    "cadeira",
    "Возьми свободный стул.",
    "Pegue uma cadeira livre.",
    "casa"
  ],
  [
    "кресло",
    "poltrona",
    "Удобное кресло у окна.",
    "Poltrona confortável perto da janela.",
    "casa"
  ],
  [
    "шкаф",
    "armário / guarda-roupa",
    "Куртка висит в шкафу.",
    "A jaqueta está no armário.",
    "casa"
  ],
  [
    "полка",
    "prateleira",
    "Поставь кружку на полку.",
    "Coloque a caneca na prateleira.",
    "casa"
  ],
  [
    "зеркало",
    "espelho",
    "Посмотри в зеркало.",
    "Olhe no espelho.",
    "casa"
  ],
  [
    "лампа",
    "lâmpada / luminária",
    "Включи лампу на столе.",
    "Ligue a luminária da mesa.",
    "casa"
  ],
  [
    "ковер",
    "tapete",
    "Мягкий ковёр на полу.",
    "Tapete macio no chão.",
    "casa"
  ],
  [
    "подушка",
    "travesseiro / almofada",
    "Мне нужна вторая подушка.",
    "Preciso de um segundo travesseiro.",
    "casa"
  ],
  [
    "одеяло",
    "cobertor / edredom",
    "Укройся тёплым одеялом.",
    "Cubra-se com o cobertor quente.",
    "casa"
  ],
  [
    "простыня",
    "lençol",
    "Поменяй простыню.",
    "Troque o lençol.",
    "casa"
  ],
  [
    "полотенце",
    "toalha",
    "Дай мне чистое полотенце.",
    "Me dê uma toalha limpa.",
    "casa"
  ],
  [
    "холодильник",
    "geladeira",
    "Молоко в холодильнике.",
    "O leite está na geladeira.",
    "casa"
  ],
  [
    "плита",
    "fogão",
    "Суп стоит на плите.",
    "A sopa está no fogão.",
    "casa"
  ],
  [
    "духовка",
    "forno",
    "Пирог печётся в духовке.",
    "A torta está assando no forno.",
    "casa"
  ],
  [
    "стиральная машина",
    "máquina de lavar",
    "Стиральная машина шумит.",
    "A máquina de lavar faz barulho.",
    "casa"
  ],
  [
    "пылесос",
    "aspirador de pó",
    "Включи пылесос.",
    "Ligue o aspirador.",
    "casa"
  ],
  [
    "утюг",
    "ferro de passar",
    "Где стоит утюг?",
    "Onde está o ferro de passar?",
    "casa"
  ],
  [
    "ключ",
    "chave",
    "Я забыл ключи дома.",
    "Esqueci as chaves em casa.",
    "casa"
  ],
  [
    "замок",
    "fechadura / cadeado",
    "Замок плохо закрывается.",
    "A fechadura não fecha bem.",
    "casa"
  ],
  [
    "розетка",
    "tomada",
    "Есть ли рядом розетка?",
    "Tem uma tomada por perto?",
    "casa"
  ],
  [
    "зарядка",
    "carregador",
    "Дай мне зарядку для телефона.",
    "Me dê o carregador do celular.",
    "casa"
  ],
  [
    "посуда",
    "louça",
    "Нужно помыть посуду.",
    "Precisa lavar a louça.",
    "casa"
  ],
  [
    "тарелка",
    "prato",
    "Возьми большую тарелку.",
    "Pegue um prato grande.",
    "casa"
  ],
  [
    "чашка",
    "xícara",
    "Чашка горячего чая.",
    "Uma xícara de chá quente.",
    "casa"
  ],
  [
    "кружка",
    "caneca",
    "Моя любимая кружка.",
    "Minha caneca favorita.",
    "casa"
  ],
  [
    "стакан",
    "copo",
    "Налей стакан воды.",
    "Sirva um copo de água.",
    "casa"
  ],
  [
    "ложка",
    "colher",
    "Мне нужна чайная ложка.",
    "Preciso de uma colher de chá.",
    "casa"
  ],
  [
    "вилка",
    "garfo",
    "Положи вилку справа.",
    "Coloque o garfo à direita.",
    "casa"
  ],
  [
    "нож",
    "faca",
    "Осторожно, нож очень острый.",
    "Cuidado, a faca está muito afiada.",
    "casa"
  ],
  [
    "кастрюля",
    "panela",
    "Вода кипит в кастрюле.",
    "A água ferve na panela.",
    "casa"
  ],
  [
    "сковорода",
    "frigideira",
    "Пожарь яйца на сковороде.",
    "Frite os ovos na frigideira.",
    "casa"
  ],
  [
    "чайник",
    "chaleira",
    "Поставь чайник.",
    "Coloque a chaleira no fogo.",
    "casa"
  ],
  [
    "бутылка",
    "garrafa",
    "Купи бутылку воды.",
    "Compre uma garrafa de água.",
    "casa"
  ],
  [
    "пакет",
    "sacola / pacote",
    "Вам нужен пакет?",
    "Você precisa de sacola?",
    "casa"
  ],
  [
    "коробка",
    "caixa",
    "Убери вещи в коробку.",
    "Guarde as coisas na caixa.",
    "casa"
  ],
  [
    "мусор",
    "lixo",
    "Вынеси мусор, пожалуйста.",
    "Tire o lixo, por favor.",
    "casa"
  ],
  [
    "мыло",
    "sabonete / sabão",
    "Помой руки с мылом.",
    "Lave as mãos com sabonete.",
    "casa"
  ],
  [
    "шампунь",
    "xampu",
    "Шампунь закончился.",
    "O xampu acabou.",
    "casa"
  ],
  [
    "зубная щётка",
    "escova de dentes",
    "Возьми новую зубную щётку.",
    "Pegue uma escova de dentes nova.",
    "casa"
  ],
  [
    "зубная паста",
    "pasta de dente",
    "Нужно купить зубную пасту.",
    "Precisa comprar pasta de dente.",
    "casa"
  ],
  [
    "расчёска",
    "pente / escova de cabelo",
    "Где моя расчёска?",
    "Onde está meu pente?",
    "casa"
  ],
  [
    "ножницы",
    "tesoura",
    "Дай мне ножницы.",
    "Me dê a tesoura.",
    "casa"
  ],
  [
    "зонт",
    "guarda-chuva",
    "Возьми зонт, будет дождь.",
    "Leve guarda-chuva, vai chover.",
    "casa"
  ],
  [
    "очки",
    "óculos",
    "Без очков я плохо вижу.",
    "Sem óculos eu enxergo mal.",
    "casa"
  ],
  [
    "часы",
    "relógio",
    "Мои часы остановились.",
    "Meu relógio parou.",
    "casa"
  ],
  [
    "кошелёк",
    "carteira",
    "Я потерял кошелёк.",
    "Perdi minha carteira.",
    "casa"
  ],
  [
    "рюкзак",
    "mochila",
    "Тяжёлый рюкзак.",
    "Mochila pesada.",
    "casa"
  ],
  [
    "чемодан",
    "mala",
    "Собери чемодан к вечеру.",
    "Arrume a mala até a noite.",
    "casa"
  ],
  [
    "хлеб",
    "pão",
    "Купи свежий хлеб.",
    "Compre pão fresco.",
    "comida"
  ],
  [
    "масло",
    "manteiga / óleo",
    "Хлеб с маслом.",
    "Pão com manteiga.",
    "comida"
  ],
  [
    "сыр",
    "queijo",
    "Я люблю твёрдый сыр.",
    "Eu gosto de queijo duro.",
    "comida"
  ],
  [
    "молоко",
    "leite",
    "Кофе с молоком.",
    "Café com leite.",
    "comida"
  ],
  [
    "яйцо",
    "ovo",
    "Два варёных яйца.",
    "Dois ovos cozidos.",
    "comida"
  ],
  [
    "мясо",
    "carne",
    "Мы редко едим мясо.",
    "Nós raramente comemos carne.",
    "comida"
  ],
  [
    "курица",
    "frango",
    "Курица с рисом.",
    "Frango com arroz.",
    "comida"
  ],
  [
    "говядина",
    "carne bovina",
    "Тушёная говядина.",
    "Carne bovina ensopada.",
    "comida"
  ],
  [
    "свинина",
    "carne de porco",
    "Он не ест свинину.",
    "Ele não come carne de porco.",
    "comida"
  ],
  [
    "рыба",
    "peixe",
    "Свежая рыба на ужин.",
    "Peixe fresco no jantar.",
    "comida"
  ],
  [
    "колбаса",
    "linguiça / embutido",
    "Бутерброд с колбасой.",
    "Sanduíche com embutido.",
    "comida"
  ],
  [
    "рис",
    "arroz",
    "Свари немного риса.",
    "Cozinhe um pouco de arroz.",
    "comida"
  ],
  [
    "макароны",
    "macarrão",
    "Дети любят макароны.",
    "As crianças gostam de macarrão.",
    "comida"
  ],
  [
    "картошка",
    "batata",
    "Жареная картошка.",
    "Batata frita.",
    "comida"
  ],
  [
    "суп",
    "sopa",
    "Горячий суп зимой.",
    "Sopa quente no inverno.",
    "comida"
  ],
  [
    "салат",
    "salada",
    "Лёгкий овощной салат.",
    "Salada leve de legumes.",
    "comida"
  ],
  [
    "овощи",
    "legumes / verduras",
    "Ешь больше овощей.",
    "Coma mais legumes.",
    "comida"
  ],
  [
    "фрукты",
    "frutas",
    "Свежие фрукты на рынке.",
    "Frutas frescas na feira.",
    "comida"
  ],
  [
    "помидор",
    "tomate",
    "Спелый красный помидор.",
    "Tomate vermelho maduro.",
    "comida"
  ],
  [
    "огурец",
    "pepino",
    "Свежий огурец в салате.",
    "Pepino fresco na salada.",
    "comida"
  ],
  [
    "лук",
    "cebola",
    "Без лука, пожалуйста.",
    "Sem cebola, por favor.",
    "comida"
  ],
  [
    "чеснок",
    "alho",
    "Добавь немного чеснока.",
    "Adicione um pouco de alho.",
    "comida"
  ],
  [
    "морковь",
    "cenoura",
    "Натри морковь.",
    "Rale a cenoura.",
    "comida"
  ],
  [
    "перец",
    "pimenta / pimentão",
    "Чёрный перец на столе.",
    "Pimenta-do-reino na mesa.",
    "comida"
  ],
  [
    "соль",
    "sal",
    "Передай мне соль.",
    "Me passe o sal.",
    "comida"
  ],
  [
    "сахар",
    "açúcar",
    "Чай без сахара.",
    "Chá sem açúcar.",
    "comida"
  ],
  [
    "мёд",
    "mel",
    "Молоко с мёдом.",
    "Leite com mel.",
    "comida"
  ],
  [
    "мука",
    "farinha",
    "Нужна пшеничная мука.",
    "Precisa de farinha de trigo.",
    "comida"
  ],
  [
    "яблоко",
    "maçã",
    "Зелёное яблоко.",
    "Maçã verde.",
    "comida"
  ],
  [
    "банан",
    "banana",
    "Я съел банан.",
    "Eu comi uma banana.",
    "comida"
  ],
  [
    "апельсин",
    "laranja",
    "Сладкий апельсин.",
    "Laranja doce.",
    "comida"
  ],
  [
    "лимон",
    "limão",
    "Чай с лимоном.",
    "Chá com limão.",
    "comida"
  ],
  [
    "виноград",
    "uva",
    "Кисть винограда.",
    "Um cacho de uva.",
    "comida"
  ],
  [
    "клубника",
    "morango",
    "Сезон клубники.",
    "Temporada de morango.",
    "comida"
  ],
  [
    "шоколад",
    "chocolate",
    "Горький шоколад.",
    "Chocolate amargo.",
    "comida"
  ],
  [
    "торт",
    "bolo",
    "Праздничный торт.",
    "Bolo de festa.",
    "comida"
  ],
  [
    "печенье",
    "biscoito",
    "Печенье к чаю.",
    "Biscoito para o chá.",
    "comida"
  ],
  [
    "мороженое",
    "sorvete",
    "Я хочу мороженое.",
    "Eu quero sorvete.",
    "comida"
  ],
  [
    "сок",
    "suco",
    "Апельсиновый сок.",
    "Suco de laranja.",
    "comida"
  ],
  [
    "вода",
    "água",
    "Стакан холодной воды.",
    "Um copo de água fria.",
    "comida"
  ],
  [
    "чай",
    "chá",
    "Зелёный или чёрный чай?",
    "Chá verde ou preto?",
    "comida"
  ],
  [
    "кофе",
    "café",
    "Крепкий чёрный кофе.",
    "Café preto forte.",
    "comida"
  ],
  [
    "пиво",
    "cerveja",
    "Кружка холодного пива.",
    "Uma caneca de cerveja gelada.",
    "comida"
  ],
  [
    "вино",
    "vinho",
    "Бокал красного вина.",
    "Uma taça de vinho tinto.",
    "comida"
  ],
  [
    "завтрак",
    "café da manhã",
    "Завтрак в восемь.",
    "Café da manhã às oito.",
    "comida"
  ],
  [
    "обед",
    "almoço",
    "Время обеда.",
    "Hora do almoço.",
    "comida"
  ],
  [
    "ужин",
    "jantar",
    "Спасибо за вкусный ужин.",
    "Obrigado pelo jantar gostoso.",
    "comida"
  ],
  [
    "перекус",
    "lanche",
    "Быстрый перекус.",
    "Lanche rápido.",
    "comida"
  ],
  [
    "вкусный",
    "gostoso / saboroso",
    "Очень вкусный пирог.",
    "Torta muito gostosa.",
    "comida"
  ],
  [
    "сладкий",
    "doce",
    "Слишком сладкий чай.",
    "Chá doce demais.",
    "comida"
  ],
  [
    "солёный",
    "salgado",
    "Суп слишком солёный.",
    "A sopa está salgada demais.",
    "comida"
  ],
  [
    "острый",
    "picante / apimentado",
    "Острое блюдо.",
    "Prato apimentado.",
    "comida"
  ],
  [
    "кислый",
    "azedo",
    "Кислый лимон.",
    "Limão azedo.",
    "comida"
  ],
  [
    "горький",
    "amargo",
    "Горький кофе.",
    "Café amargo.",
    "comida"
  ],
  [
    "голодный",
    "com fome",
    "Я очень голодный.",
    "Estou com muita fome.",
    "comida"
  ],
  [
    "сытый",
    "satisfeito (de comida)",
    "Спасибо, я уже сыт.",
    "Obrigado, já estou satisfeito.",
    "comida"
  ],
  [
    "одежда",
    "roupa",
    "Тёплая зимняя одежда.",
    "Roupa quente de inverno.",
    "roupa"
  ],
  [
    "обувь",
    "calçado",
    "Удобная обувь.",
    "Calçado confortável.",
    "roupa"
  ],
  [
    "футболка",
    "camiseta",
    "Белая футболка.",
    "Camiseta branca.",
    "roupa"
  ],
  [
    "рубашка",
    "camisa",
    "Синяя рубашка.",
    "Camisa azul.",
    "roupa"
  ],
  [
    "свитер",
    "suéter",
    "Шерстяной свитер.",
    "Suéter de lã.",
    "roupa"
  ],
  [
    "куртка",
    "jaqueta",
    "Надень куртку, там ветер.",
    "Vista a jaqueta, está ventando.",
    "roupa"
  ],
  [
    "пальто",
    "casaco / sobretudo",
    "Длинное пальто.",
    "Casaco comprido.",
    "roupa"
  ],
  [
    "брюки",
    "calça social",
    "Чёрные брюки.",
    "Calça preta.",
    "roupa"
  ],
  [
    "джинсы",
    "jeans",
    "Старые джинсы.",
    "Jeans velho.",
    "roupa"
  ],
  [
    "шорты",
    "shorts",
    "Летом я ношу шорты.",
    "No verão eu uso shorts.",
    "roupa"
  ],
  [
    "платье",
    "vestido",
    "Красивое платье.",
    "Vestido bonito.",
    "roupa"
  ],
  [
    "юбка",
    "saia",
    "Короткая юбка.",
    "Saia curta.",
    "roupa"
  ],
  [
    "носки",
    "meias",
    "Чистые носки.",
    "Meias limpas.",
    "roupa"
  ],
  [
    "шапка",
    "gorro / touca",
    "Надень шапку.",
    "Coloque o gorro.",
    "roupa"
  ],
  [
    "шарф",
    "cachecol",
    "Тёплый шарф.",
    "Cachecol quente.",
    "roupa"
  ],
  [
    "перчатки",
    "luvas",
    "Кожаные перчатки.",
    "Luvas de couro.",
    "roupa"
  ],
  [
    "ремень",
    "cinto",
    "Чёрный ремень.",
    "Cinto preto.",
    "roupa"
  ],
  [
    "ботинки",
    "botas / sapatos",
    "Зимние ботинки.",
    "Botas de inverno.",
    "roupa"
  ],
  [
    "кроссовки",
    "tênis",
    "Удобные кроссовки для бега.",
    "Tênis confortável para correr.",
    "roupa"
  ],
  [
    "туфли",
    "sapatos sociais",
    "Новые туфли.",
    "Sapatos novos.",
    "roupa"
  ],
  [
    "тапочки",
    "chinelos / pantufas",
    "Домашние тапочки.",
    "Chinelos de casa.",
    "roupa"
  ],
  [
    "карман",
    "bolso",
    "Ключи в кармане.",
    "As chaves estão no bolso.",
    "roupa"
  ],
  [
    "пуговица",
    "botão",
    "Оторвалась пуговица.",
    "O botão caiu.",
    "roupa"
  ],
  [
    "город",
    "cidade",
    "Большой шумный город.",
    "Cidade grande e barulhenta.",
    "cidade"
  ],
  [
    "улица",
    "rua",
    "Я живу на этой улице.",
    "Eu moro nesta rua.",
    "cidade"
  ],
  [
    "площадь",
    "praça",
    "Встретимся на площади.",
    "Nos encontramos na praça.",
    "cidade"
  ],
  [
    "парк",
    "parque",
    "Прогулка в парке.",
    "Passeio no parque.",
    "cidade"
  ],
  [
    "мост",
    "ponte",
    "Старый мост через реку.",
    "Ponte velha sobre o rio.",
    "cidade"
  ],
  [
    "перекрёсток",
    "cruzamento",
    "Поверни на перекрёстке.",
    "Vire no cruzamento.",
    "cidade"
  ],
  [
    "светофор",
    "semáforo",
    "Остановись на светофоре.",
    "Pare no semáforo.",
    "cidade"
  ],
  [
    "тротуар",
    "calçada",
    "Иди по тротуару.",
    "Ande pela calçada.",
    "cidade"
  ],
  [
    "дом",
    "casa / prédio",
    "Мой дом рядом.",
    "Minha casa é perto.",
    "cidade"
  ],
  [
    "подъезд",
    "entrada do prédio",
    "Жду у подъезда.",
    "Espero na entrada do prédio.",
    "cidade"
  ],
  [
    "этаж",
    "andar",
    "Я живу на пятом этаже.",
    "Moro no quinto andar.",
    "cidade"
  ],
  [
    "сосед",
    "vizinho",
    "Наш сосед очень добрый.",
    "Nosso vizinho é muito gentil.",
    "cidade"
  ],
  [
    "магазин",
    "loja / mercado",
    "Магазин открыт до десяти.",
    "A loja abre até as dez.",
    "cidade"
  ],
  [
    "рынок",
    "feira / mercado livre",
    "Свежие овощи на рынке.",
    "Legumes frescos na feira.",
    "cidade"
  ],
  [
    "аптека",
    "farmácia",
    "Аптека за углом.",
    "A farmácia fica na esquina.",
    "cidade"
  ],
  [
    "больница",
    "hospital",
    "Его отвезли в больницу.",
    "Levaram ele ao hospital.",
    "cidade"
  ],
  [
    "банк",
    "banco",
    "Банк закрыт в воскресенье.",
    "O banco fecha no domingo.",
    "cidade"
  ],
  [
    "почта",
    "correio",
    "Мне нужно на почту.",
    "Preciso ir ao correio.",
    "cidade"
  ],
  [
    "школа",
    "escola",
    "Школа недалеко от дома.",
    "A escola é perto de casa.",
    "cidade"
  ],
  [
    "университет",
    "universidade",
    "Он учится в университете.",
    "Ele estuda na universidade.",
    "cidade"
  ],
  [
    "библиотека",
    "biblioteca",
    "Тихо в библиотеке.",
    "Silêncio na biblioteca.",
    "cidade"
  ],
  [
    "музей",
    "museu",
    "Интересный музей.",
    "Museu interessante.",
    "cidade"
  ],
  [
    "театр",
    "teatro",
    "Билеты в театр.",
    "Ingressos para o teatro.",
    "cidade"
  ],
  [
    "кинотеатр",
    "cinema",
    "Новый фильм в кинотеатре.",
    "Filme novo no cinema.",
    "cidade"
  ],
  [
    "ресторан",
    "restaurante",
    "Столик в ресторане.",
    "Mesa no restaurante.",
    "cidade"
  ],
  [
    "кафе",
    "café / cafeteria",
    "Встретимся в кафе.",
    "Nos vemos no café.",
    "cidade"
  ],
  [
    "гостиница",
    "hotel",
    "Номер в гостинице.",
    "Quarto no hotel.",
    "cidade"
  ],
  [
    "вокзал",
    "estação ferroviária",
    "Поезд уходит с вокзала.",
    "O trem sai da estação.",
    "cidade"
  ],
  [
    "аэропорт",
    "aeroporto",
    "Дорога в аэропорт.",
    "Caminho para o aeroporto.",
    "cidade"
  ],
  [
    "метро",
    "metrô",
    "Быстрее всего на метро.",
    "Mais rápido de metrô.",
    "cidade"
  ],
  [
    "автобус",
    "ônibus",
    "Последний автобус.",
    "O último ônibus.",
    "cidade"
  ],
  [
    "трамвай",
    "bonde",
    "Старый трамвай.",
    "Bonde antigo.",
    "cidade"
  ],
  [
    "поезд",
    "trem",
    "Ночной поезд.",
    "Trem noturno.",
    "cidade"
  ],
  [
    "самолёт",
    "avião",
    "Билет на самолёт.",
    "Passagem de avião.",
    "cidade"
  ],
  [
    "машина",
    "carro",
    "Мы поехали на машине.",
    "Nós fomos de carro.",
    "cidade"
  ],
  [
    "такси",
    "táxi",
    "Вызови такси.",
    "Chame um táxi.",
    "cidade"
  ],
  [
    "велосипед",
    "bicicleta",
    "Кататься на велосипеде.",
    "Andar de bicicleta.",
    "cidade"
  ],
  [
    "водитель",
    "motorista",
    "Осторожный водитель.",
    "Motorista cuidadoso.",
    "cidade"
  ],
  [
    "пассажир",
    "passageiro",
    "Места для пассажиров.",
    "Assentos para passageiros.",
    "cidade"
  ],
  [
    "билет",
    "passagem / ingresso",
    "Сколько стоит билет?",
    "Quanto custa a passagem?",
    "cidade"
  ],
  [
    "пробка",
    "engarrafamento",
    "Мы стоим в пробке.",
    "Estamos parados no trânsito.",
    "cidade"
  ],
  [
    "карта",
    "mapa / cartão",
    "Покажи на карте.",
    "Mostre no mapa.",
    "cidade"
  ],
  [
    "адрес",
    "endereço",
    "Напиши свой адрес.",
    "Escreva seu endereço.",
    "cidade"
  ],
  [
    "работа",
    "trabalho",
    "Много работы сегодня.",
    "Muito trabalho hoje.",
    "trabalho"
  ],
  [
    "офис",
    "escritório",
    "Я уже в офисе.",
    "Já estou no escritório.",
    "trabalho"
  ],
  [
    "начальник",
    "chefe",
    "Разговор с начальником.",
    "Conversa com o chefe.",
    "trabalho"
  ],
  [
    "коллега",
    "colega de trabalho",
    "Новый коллега.",
    "Novo colega.",
    "trabalho"
  ],
  [
    "зарплата",
    "salário",
    "Зарплата в конце месяца.",
    "Salário no fim do mês.",
    "trabalho"
  ],
  [
    "деньги",
    "dinheiro",
    "У меня мало денег.",
    "Tenho pouco dinheiro.",
    "trabalho"
  ],
  [
    "цена",
    "preço",
    "Хорошая цена.",
    "Bom preço.",
    "trabalho"
  ],
  [
    "скидка",
    "desconto",
    "Сегодня большая скидка.",
    "Hoje tem um grande desconto.",
    "trabalho"
  ],
  [
    "счёт",
    "conta",
    "Принесите счёт, пожалуйста.",
    "Traga a conta, por favor.",
    "trabalho"
  ],
  [
    "чек",
    "recibo / nota fiscal",
    "Возьмите чек.",
    "Pegue o recibo.",
    "trabalho"
  ],
  [
    "наличные",
    "dinheiro em espécie",
    "Оплата наличными.",
    "Pagamento em dinheiro.",
    "trabalho"
  ],
  [
    "документ",
    "documento",
    "Подпиши документ.",
    "Assine o documento.",
    "trabalho"
  ],
  [
    "паспорт",
    "passaporte / identidade",
    "Покажите паспорт.",
    "Mostre o documento.",
    "trabalho"
  ],
  [
    "письмо",
    "carta / e-mail",
    "Я отправил письмо.",
    "Eu enviei a carta.",
    "trabalho"
  ],
  [
    "сообщение",
    "mensagem",
    "Пришло новое сообщение.",
    "Chegou uma nova mensagem.",
    "trabalho"
  ],
  [
    "звонок",
    "ligação / chamada",
    "Важный звонок.",
    "Ligação importante.",
    "trabalho"
  ],
  [
    "встреча",
    "reunião / encontro",
    "Встреча перенесена на завтра.",
    "A reunião foi adiada para amanhã.",
    "trabalho"
  ],
  [
    "задача",
    "tarefa / problema",
    "Сложная задача.",
    "Tarefa difícil.",
    "trabalho"
  ],
  [
    "проект",
    "projeto",
    "Мы работаем над проектом.",
    "Estamos trabalhando no projeto.",
    "trabalho"
  ],
  [
    "отпуск",
    "férias",
    "Я ухожу в отпуск.",
    "Estou entrando de férias.",
    "trabalho"
  ],
  [
    "перерыв",
    "pausa / intervalo",
    "Короткий перерыв.",
    "Pausa curta.",
    "trabalho"
  ],
  [
    "расписание",
    "horário / cronograma",
    "Посмотри расписание.",
    "Olhe o horário.",
    "trabalho"
  ],
  [
    "экзамен",
    "prova / exame",
    "Трудный экзамен.",
    "Prova difícil.",
    "trabalho"
  ],
  [
    "урок",
    "aula",
    "Урок начинается в девять.",
    "A aula começa às nove.",
    "trabalho"
  ],
  [
    "слово",
    "palavra",
    "Новое слово.",
    "Palavra nova.",
    "trabalho"
  ],
  [
    "предложение",
    "frase / proposta",
    "Длинное предложение.",
    "Frase longa.",
    "trabalho"
  ],
  [
    "книга",
    "livro",
    "Интересная книга.",
    "Livro interessante.",
    "trabalho"
  ],
  [
    "тетрадь",
    "caderno",
    "Запиши в тетрадь.",
    "Anote no caderno.",
    "trabalho"
  ],
  [
    "ручка",
    "caneta",
    "Дай мне ручку.",
    "Me dê uma caneta.",
    "trabalho"
  ],
  [
    "карандаш",
    "lápis",
    "Простой карандаш.",
    "Lápis comum.",
    "trabalho"
  ],
  [
    "бумага",
    "papel",
    "Лист бумаги.",
    "Folha de papel.",
    "trabalho"
  ],
  [
    "компьютер",
    "computador",
    "Работать за компьютером.",
    "Trabalhar no computador.",
    "trabalho"
  ],
  [
    "телефон",
    "telefone / celular",
    "Телефон разрядился.",
    "O celular descarregou.",
    "trabalho"
  ],
  [
    "интернет",
    "internet",
    "Плохой интернет.",
    "Internet ruim.",
    "trabalho"
  ],
  [
    "пароль",
    "senha",
    "Я забыл пароль.",
    "Esqueci a senha.",
    "trabalho"
  ],
  [
    "файл",
    "arquivo",
    "Отправь мне файл.",
    "Me envie o arquivo.",
    "trabalho"
  ],
  [
    "голова",
    "cabeça",
    "У меня болит голова.",
    "Estou com dor de cabeça.",
    "saude"
  ],
  [
    "лицо",
    "rosto",
    "Умой лицо.",
    "Lave o rosto.",
    "saude"
  ],
  [
    "глаз",
    "olho",
    "Карие глаза.",
    "Olhos castanhos.",
    "saude"
  ],
  [
    "ухо",
    "ouvido / orelha",
    "Болит ухо.",
    "Está doendo o ouvido.",
    "saude"
  ],
  [
    "нос",
    "nariz",
    "Заложило нос.",
    "O nariz entupiu.",
    "saude"
  ],
  [
    "рот",
    "boca",
    "Открой рот.",
    "Abra a boca.",
    "saude"
  ],
  [
    "зуб",
    "dente",
    "Болит зуб.",
    "Está doendo o dente.",
    "saude"
  ],
  [
    "горло",
    "garganta",
    "У меня болит горло.",
    "Estou com dor de garganta.",
    "saude"
  ],
  [
    "шея",
    "pescoço",
    "Болит шея после сна.",
    "O pescoço dói depois de dormir.",
    "saude"
  ],
  [
    "спина",
    "costas",
    "Устала спина.",
    "As costas cansaram.",
    "saude"
  ],
  [
    "рука",
    "mão / braço",
    "Вымой руки.",
    "Lave as mãos.",
    "saude"
  ],
  [
    "нога",
    "pé / perna",
    "Болят ноги.",
    "As pernas doem.",
    "saude"
  ],
  [
    "палец",
    "dedo",
    "Порезал палец.",
    "Cortei o dedo.",
    "saude"
  ],
  [
    "сердце",
    "coração",
    "Сердце бьётся быстро.",
    "O coração bate rápido.",
    "saude"
  ],
  [
    "живот",
    "barriga / estômago",
    "Болит живот.",
    "Está doendo a barriga.",
    "saude"
  ],
  [
    "кожа",
    "pele",
    "Сухая кожа.",
    "Pele seca.",
    "saude"
  ],
  [
    "кровь",
    "sangue",
    "Анализ крови.",
    "Exame de sangue.",
    "saude"
  ],
  [
    "врач",
    "médico",
    "Нужно сходить к врачу.",
    "Precisa ir ao médico.",
    "saude"
  ],
  [
    "лекарство",
    "remédio / medicamento",
    "Прими лекарство.",
    "Tome o remédio.",
    "saude"
  ],
  [
    "таблетка",
    "comprimido",
    "Выпей таблетку.",
    "Tome um comprimido.",
    "saude"
  ],
  [
    "температура",
    "febre / temperatura",
    "Высокая температура.",
    "Febre alta.",
    "saude"
  ],
  [
    "насморк",
    "coriza / resfriado",
    "Сильный насморк.",
    "Resfriado forte.",
    "saude"
  ],
  [
    "кашель",
    "tosse",
    "Сухой кашель.",
    "Tosse seca.",
    "saude"
  ],
  [
    "боль",
    "dor",
    "Сильная боль.",
    "Dor forte.",
    "saude"
  ],
  [
    "здоровье",
    "saúde",
    "Будь здоров!",
    "Saúde!",
    "saude"
  ],
  [
    "сон",
    "sono / sonho",
    "Хороший сон.",
    "Bom sono.",
    "saude"
  ],
  [
    "усталость",
    "cansaço",
    "Чувствую усталость.",
    "Sinto cansaço.",
    "saude"
  ],
  [
    "семья",
    "família",
    "Большая дружная семья.",
    "Família grande e unida.",
    "pessoas"
  ],
  [
    "родители",
    "pais",
    "Я навещаю родителей.",
    "Eu visito meus pais.",
    "pessoas"
  ],
  [
    "мама",
    "mãe",
    "Моя мама звонила.",
    "Minha mãe ligou.",
    "pessoas"
  ],
  [
    "папа",
    "pai",
    "Папа работает.",
    "Meu pai está trabalhando.",
    "pessoas"
  ],
  [
    "брат",
    "irmão",
    "Старший брат.",
    "Irmão mais velho.",
    "pessoas"
  ],
  [
    "сестра",
    "irmã",
    "Младшая сестра.",
    "Irmã mais nova.",
    "pessoas"
  ],
  [
    "муж",
    "marido",
    "Её муж врач.",
    "O marido dela é médico.",
    "pessoas"
  ],
  [
    "жена",
    "esposa",
    "Его жена учительница.",
    "A esposa dele é professora.",
    "pessoas"
  ],
  [
    "сын",
    "filho",
    "Их сын ходит в школу.",
    "O filho deles vai à escola.",
    "pessoas"
  ],
  [
    "дочь",
    "filha",
    "У них есть дочь.",
    "Eles têm uma filha.",
    "pessoas"
  ],
  [
    "ребёнок",
    "criança",
    "Маленький ребёнок.",
    "Criança pequena.",
    "pessoas"
  ],
  [
    "дедушка",
    "avô",
    "Дедушка читает газету.",
    "O avô lê o jornal.",
    "pessoas"
  ],
  [
    "бабушка",
    "avó",
    "Бабушка печёт пирожки.",
    "A avó assa pastéis.",
    "pessoas"
  ],
  [
    "друг",
    "amigo",
    "Лучший друг.",
    "Melhor amigo.",
    "pessoas"
  ],
  [
    "подруга",
    "amiga",
    "Близкая подруга.",
    "Amiga próxima.",
    "pessoas"
  ],
  [
    "парень",
    "rapaz / namorado",
    "Хороший парень.",
    "Bom rapaz.",
    "pessoas"
  ],
  [
    "девушка",
    "moça / namorada",
    "Молодая девушка.",
    "Jovem moça.",
    "pessoas"
  ],
  [
    "человек",
    "pessoa / ser humano",
    "Добрый человек.",
    "Pessoa bondosa.",
    "pessoas"
  ],
  [
    "люди",
    "pessoas / gente",
    "Многие люди так думают.",
    "Muitas pessoas pensam assim.",
    "pessoas"
  ],
  [
    "ребята",
    "pessoal / galera",
    "Привет, ребята!",
    "Oi, pessoal!",
    "pessoas"
  ],
  [
    "гость",
    "convidado / visita",
    "У нас сегодня гости.",
    "Temos visitas hoje.",
    "pessoas"
  ],
  [
    "время",
    "tempo / hora",
    "У меня нет времени.",
    "Não tenho tempo.",
    "tempo"
  ],
  [
    "год",
    "ano",
    "Прошлый год.",
    "Ano passado.",
    "tempo"
  ],
  [
    "месяц",
    "mês",
    "В этом месяце.",
    "Neste mês.",
    "tempo"
  ],
  [
    "неделя",
    "semana",
    "На следующей неделе.",
    "Na próxima semana.",
    "tempo"
  ],
  [
    "день",
    "dia",
    "Хороший день.",
    "Bom dia.",
    "tempo"
  ],
  [
    "утро",
    "manhã",
    "Раннее утро.",
    "Manhã cedo.",
    "tempo"
  ],
  [
    "вечер",
    "noite (fim de tarde)",
    "Свободный вечер.",
    "Noite livre.",
    "tempo"
  ],
  [
    "ночь",
    "noite (madrugada)",
    "Тихая ночь.",
    "Noite silenciosa.",
    "tempo"
  ],
  [
    "час",
    "hora",
    "Через один час.",
    "Daqui a uma hora.",
    "tempo"
  ],
  [
    "минута",
    "minuto",
    "Подожди одну минуту.",
    "Espere um minuto.",
    "tempo"
  ],
  [
    "секунда",
    "segundo",
    "Секунду, сейчас посмотрю.",
    "Um segundo, já vejo.",
    "tempo"
  ],
  [
    "сегодня",
    "hoje",
    "Сегодня пятница.",
    "Hoje é sexta.",
    "tempo"
  ],
  [
    "вчера",
    "ontem",
    "Вчера шёл дождь.",
    "Ontem choveu.",
    "tempo"
  ],
  [
    "завтра",
    "amanhã",
    "Увидимся завтра.",
    "Nos vemos amanhã.",
    "tempo"
  ],
  [
    "сейчас",
    "agora",
    "Я занят сейчас.",
    "Estou ocupado agora.",
    "tempo"
  ],
  [
    "всегда",
    "sempre",
    "Он всегда опаздывает.",
    "Ele sempre se atrasa.",
    "tempo"
  ],
  [
    "никогда",
    "nunca",
    "Я никогда там не был.",
    "Nunca estive lá.",
    "tempo"
  ],
  [
    "часто",
    "frequentemente",
    "Мы часто гуляем.",
    "Nós passeamos com frequência.",
    "tempo"
  ],
  [
    "редко",
    "raramente",
    "Я редко смотрю телевизор.",
    "Raramente vejo TV.",
    "tempo"
  ],
  [
    "иногда",
    "às vezes",
    "Иногда я устаю.",
    "Às vezes fico cansado.",
    "tempo"
  ],
  [
    "погода",
    "clima / tempo",
    "Какая сегодня погода?",
    "Como está o tempo hoje?",
    "tempo"
  ],
  [
    "солнце",
    "sol",
    "Яркое солнце.",
    "Sol brilhante.",
    "tempo"
  ],
  [
    "дождь",
    "chuva",
    "Идёт сильный дождь.",
    "Está chovendo forte.",
    "tempo"
  ],
  [
    "снег",
    "neve",
    "Идёт снег.",
    "Está nevando.",
    "tempo"
  ],
  [
    "ветер",
    "vento",
    "Холодный ветер.",
    "Vento frio.",
    "tempo"
  ],
  [
    "облако",
    "nuvem",
    "На небе нет облаков.",
    "Não há nuvens no céu.",
    "tempo"
  ],
  [
    "туман",
    "neblina",
    "Утренний туман.",
    "Neblina da manhã.",
    "tempo"
  ],
  [
    "жара",
    "calor forte",
    "Сильная жара.",
    "Calor forte.",
    "tempo"
  ],
  [
    "мороз",
    "geada / frio intenso",
    "На улице мороз.",
    "Está congelando lá fora.",
    "tempo"
  ],
  [
    "зима",
    "inverno",
    "Холодная зима.",
    "Inverno frio.",
    "tempo"
  ],
  [
    "весна",
    "primavera",
    "Тёплая весна.",
    "Primavera morna.",
    "tempo"
  ],
  [
    "лето",
    "verão",
    "Жаркое лето.",
    "Verão quente.",
    "tempo"
  ],
  [
    "осень",
    "outono",
    "Дождливая осень.",
    "Outono chuvoso.",
    "tempo"
  ],
  [
    "думать",
    "pensar / achar",
    "Я думаю, ты прав.",
    "Eu acho que você tem razão.",
    "verbos"
  ],
  [
    "знать",
    "saber / conhecer",
    "Я не знаю ответа.",
    "Eu não sei a resposta.",
    "verbos"
  ],
  [
    "понимать",
    "entender",
    "Ты меня понимаешь?",
    "Você me entende?",
    "verbos"
  ],
  [
    "говорить",
    "falar / dizer",
    "Говорите медленнее.",
    "Fale mais devagar.",
    "verbos"
  ],
  [
    "сказать",
    "dizer",
    "Я хочу сказать правду.",
    "Quero dizer a verdade.",
    "verbos"
  ],
  [
    "спросить",
    "perguntar",
    "Можно спросить?",
    "Posso perguntar?",
    "verbos"
  ],
  [
    "ответить",
    "responder",
    "Он не ответил.",
    "Ele não respondeu.",
    "verbos"
  ],
  [
    "слышать",
    "ouvir",
    "Я плохо слышу.",
    "Eu ouço mal.",
    "verbos"
  ],
  [
    "слушать",
    "escutar",
    "Я слушаю музыку.",
    "Estou escutando música.",
    "verbos"
  ],
  [
    "видеть",
    "ver",
    "Я ничего не вижу.",
    "Não vejo nada.",
    "verbos"
  ],
  [
    "смотреть",
    "olhar / assistir",
    "Смотри сюда.",
    "Olhe aqui.",
    "verbos"
  ],
  [
    "читать",
    "ler",
    "Я люблю читать.",
    "Gosto de ler.",
    "verbos"
  ],
  [
    "писать",
    "escrever",
    "Напиши мне.",
    "Me escreva.",
    "verbos"
  ],
  [
    "делать",
    "fazer",
    "Что ты делаешь?",
    "O que você está fazendo?",
    "verbos"
  ],
  [
    "работать",
    "trabalhar",
    "Он работает из дома.",
    "Ele trabalha de casa.",
    "verbos"
  ],
  [
    "отдыхать",
    "descansar",
    "Нужно немного отдохнуть.",
    "Precisa descansar um pouco.",
    "verbos"
  ],
  [
    "спать",
    "dormir",
    "Я хочу спать.",
    "Quero dormir.",
    "verbos"
  ],
  [
    "просыпаться",
    "acordar",
    "Я просыпаюсь рано.",
    "Eu acordo cedo.",
    "verbos"
  ],
  [
    "вставать",
    "levantar",
    "Пора вставать.",
    "Hora de levantar.",
    "verbos"
  ],
  [
    "есть",
    "comer",
    "Что будем есть?",
    "O que vamos comer?",
    "verbos"
  ],
  [
    "пить",
    "beber",
    "Хочешь пить?",
    "Quer beber algo?",
    "verbos"
  ],
  [
    "готовить",
    "cozinhar / preparar",
    "Она вкусно готовит.",
    "Ela cozinha bem.",
    "verbos"
  ],
  [
    "покупать",
    "comprar",
    "Где ты покупаешь хлеб?",
    "Onde você compra pão?",
    "verbos"
  ],
  [
    "платить",
    "pagar",
    "Я заплачу картой.",
    "Vou pagar no cartão.",
    "verbos"
  ],
  [
    "открыть",
    "abrir",
    "Открой дверь.",
    "Abra a porta.",
    "verbos"
  ],
  [
    "закрыть",
    "fechar",
    "Закрой окно.",
    "Feche a janela.",
    "verbos"
  ],
  [
    "включить",
    "ligar (aparelho/luz)",
    "Включи свет.",
    "Acenda a luz.",
    "verbos"
  ],
  [
    "выключить",
    "desligar (aparelho/luz)",
    "Выключи телевизор.",
    "Desligue a TV.",
    "verbos"
  ],
  [
    "дать",
    "dar",
    "Дай мне минуту.",
    "Me dê um minuto.",
    "verbos"
  ],
  [
    "взять",
    "pegar / levar",
    "Можно взять это?",
    "Posso pegar isso?",
    "verbos"
  ],
  [
    "положить",
    "colocar (deitado)",
    "Положи на стол.",
    "Coloque na mesa.",
    "verbos"
  ],
  [
    "поставить",
    "colocar (em pé)",
    "Поставь стакан.",
    "Coloque o copo.",
    "verbos"
  ],
  [
    "искать",
    "procurar",
    "Я ищу ключи.",
    "Estou procurando as chaves.",
    "verbos"
  ],
  [
    "ждать",
    "esperar",
    "Я жду тебя.",
    "Estou te esperando.",
    "verbos"
  ],
  [
    "помогать",
    "ajudar",
    "Спасибо, что помогаешь.",
    "Obrigado por ajudar.",
    "verbos"
  ],
  [
    "любить",
    "amar / gostar muito",
    "Я люблю этот город.",
    "Eu amo esta cidade.",
    "verbos"
  ],
  [
    "нравиться",
    "agradar / gostar",
    "Мне нравится эта песня.",
    "Eu gosto dessa música.",
    "verbos"
  ],
  [
    "хотеть",
    "querer",
    "Я хочу домой.",
    "Eu quero ir para casa.",
    "verbos"
  ],
  [
    "мочь",
    "poder / conseguir",
    "Я не могу прийти.",
    "Não posso ir.",
    "verbos"
  ],
  [
    "жить",
    "morar / viver",
    "Где ты живёшь?",
    "Onde você mora?",
    "verbos"
  ],
  [
    "идти",
    "ir (a pé)",
    "Я иду домой.",
    "Estou indo para casa.",
    "verbos"
  ],
  [
    "ехать",
    "ir (de transporte)",
    "Мы едем на автобусе.",
    "Estamos indo de ônibus.",
    "verbos"
  ],
  [
    "приходить",
    "chegar / vir (a pé)",
    "Он приходит вечером.",
    "Ele vem à noite.",
    "verbos"
  ],
  [
    "уходить",
    "ir embora / sair",
    "Мне пора уходить.",
    "Preciso ir embora.",
    "verbos"
  ],
  [
    "начинать",
    "começar",
    "Когда мы начинаем?",
    "Quando começamos?",
    "verbos"
  ],
  [
    "заканчивать",
    "terminar",
    "Я скоро заканчиваю.",
    "Já estou terminando.",
    "verbos"
  ],
  [
    "платить",
    "pagar",
    "Сколько нужно платить?",
    "Quanto preciso pagar?",
    "verbos"
  ],
  [
    "стоить",
    "custar",
    "Сколько это стоит?",
    "Quanto custa isso?",
    "verbos"
  ],
  [
    "бояться",
    "ter medo",
    "Не бойся.",
    "Não tenha medo.",
    "verbos"
  ],
  [
    "улыбаться",
    "sorrir",
    "Она часто улыбается.",
    "Ela sorri com frequência.",
    "verbos"
  ],
  [
    "смеяться",
    "rir",
    "Мы долго смеялись.",
    "Nós rimos muito.",
    "verbos"
  ],
  [
    "плакать",
    "chorar",
    "Почему ты плачешь?",
    "Por que você está chorando?",
    "verbos"
  ],
  [
    "гулять",
    "passear",
    "Пойдём гулять.",
    "Vamos passear.",
    "verbos"
  ],
  [
    "бегать",
    "correr",
    "Он бегает по утрам.",
    "Ele corre de manhã.",
    "verbos"
  ],
  [
    "плавать",
    "nadar",
    "Я умею плавать.",
    "Eu sei nadar.",
    "verbos"
  ],
  [
    "учиться",
    "estudar / aprender",
    "Я учу русский язык.",
    "Estou estudando russo.",
    "verbos"
  ],
  [
    "учить",
    "ensinar / decorar",
    "Учи новые слова.",
    "Estude palavras novas.",
    "verbos"
  ],
  [
    "мыть",
    "lavar",
    "Мой руки перед едой.",
    "Lave as mãos antes de comer.",
    "verbos"
  ],
  [
    "убирать",
    "arrumar / limpar",
    "Нужно убрать комнату.",
    "Precisa arrumar o quarto.",
    "verbos"
  ],
  [
    "звонить",
    "ligar (telefone)",
    "Я позвоню тебе позже.",
    "Te ligo mais tarde.",
    "verbos"
  ],
  [
    "приносить",
    "trazer",
    "Он приносит кофе.",
    "Ele traz café.",
    "verbos"
  ],
  [
    "показывать",
    "mostrar",
    "Покажи мне фото.",
    "Me mostre a foto.",
    "verbos"
  ],
  [
    "объяснять",
    "explicar",
    "Он хорошо объясняет.",
    "Ele explica bem.",
    "verbos"
  ],
  [
    "верить",
    "acreditar",
    "Я тебе верю.",
    "Eu acredito em você.",
    "verbos"
  ],
  [
    "надеяться",
    "esperar / ter esperança",
    "Я надеюсь на лучшее.",
    "Espero pelo melhor.",
    "verbos"
  ],
  [
    "большой",
    "grande",
    "Большой дом.",
    "Casa grande.",
    "adjetivos"
  ],
  [
    "маленький",
    "pequeno",
    "Маленькая собака.",
    "Cachorro pequeno.",
    "adjetivos"
  ],
  [
    "новый",
    "novo",
    "Новый телефон.",
    "Celular novo.",
    "adjetivos"
  ],
  [
    "старый",
    "velho / antigo",
    "Старый друг.",
    "Velho amigo.",
    "adjetivos"
  ],
  [
    "хороший",
    "bom",
    "Хорошая идея.",
    "Boa ideia.",
    "adjetivos"
  ],
  [
    "плохой",
    "ruim",
    "Плохая погода.",
    "Tempo ruim.",
    "adjetivos"
  ],
  [
    "красивый",
    "bonito",
    "Красивый вид.",
    "Vista bonita.",
    "adjetivos"
  ],
  [
    "быстрый",
    "rápido",
    "Быстрый поезд.",
    "Trem rápido.",
    "adjetivos"
  ],
  [
    "медленный",
    "lento",
    "Медленный интернет.",
    "Internet lenta.",
    "adjetivos"
  ],
  [
    "высокий",
    "alto",
    "Высокое здание.",
    "Prédio alto.",
    "adjetivos"
  ],
  [
    "низкий",
    "baixo",
    "Низкая цена.",
    "Preço baixo.",
    "adjetivos"
  ],
  [
    "длинный",
    "longo / comprido",
    "Длинная дорога.",
    "Estrada longa.",
    "adjetivos"
  ],
  [
    "короткий",
    "curto",
    "Короткий текст.",
    "Texto curto.",
    "adjetivos"
  ],
  [
    "широкий",
    "largo",
    "Широкая улица.",
    "Rua larga.",
    "adjetivos"
  ],
  [
    "узкий",
    "estreito",
    "Узкий переулок.",
    "Beco estreito.",
    "adjetivos"
  ],
  [
    "тяжёлый",
    "pesado",
    "Тяжёлая сумка.",
    "Bolsa pesada.",
    "adjetivos"
  ],
  [
    "лёгкий",
    "leve / fácil",
    "Лёгкая задача.",
    "Tarefa fácil.",
    "adjetivos"
  ],
  [
    "горячий",
    "quente (escaldante)",
    "Горячий чай.",
    "Chá quente.",
    "adjetivos"
  ],
  [
    "тёплый",
    "morno / quente (agradável)",
    "Тёплая вода.",
    "Água morna.",
    "adjetivos"
  ],
  [
    "холодный",
    "frio",
    "Холодный ветер.",
    "Vento frio.",
    "adjetivos"
  ],
  [
    "чистый",
    "limpo",
    "Чистая посуда.",
    "Louça limpa.",
    "adjetivos"
  ],
  [
    "грязный",
    "sujo",
    "Грязный пол.",
    "Chão sujo.",
    "adjetivos"
  ],
  [
    "тихий",
    "silencioso / calmo",
    "Тихий район.",
    "Bairro silencioso.",
    "adjetivos"
  ],
  [
    "громкий",
    "alto (som) / barulhento",
    "Громкая музыка.",
    "Música alta.",
    "adjetivos"
  ],
  [
    "сильный",
    "forte",
    "Сильный ветер.",
    "Vento forte.",
    "adjetivos"
  ],
  [
    "слабый",
    "fraco",
    "Слабый сигнал.",
    "Sinal fraco.",
    "adjetivos"
  ],
  [
    "дорогой",
    "caro / querido",
    "Дорогой ресторан.",
    "Restaurante caro.",
    "adjetivos"
  ],
  [
    "дешёвый",
    "barato",
    "Дешёвый билет.",
    "Passagem barata.",
    "adjetivos"
  ],
  [
    "полный",
    "cheio",
    "Полный стакан.",
    "Copo cheio.",
    "adjetivos"
  ],
  [
    "пустой",
    "vazio",
    "Пустая комната.",
    "Quarto vazio.",
    "adjetivos"
  ],
  [
    "светлый",
    "claro / iluminado",
    "Светлая кухня.",
    "Cozinha clara.",
    "adjetivos"
  ],
  [
    "тёмный",
    "escuro",
    "Тёмный коридор.",
    "Corredor escuro.",
    "adjetivos"
  ],
  [
    "интересный",
    "interessante",
    "Интересный фильм.",
    "Filme interessante.",
    "adjetivos"
  ],
  [
    "скучный",
    "entediante / chato",
    "Скучная лекция.",
    "Palestra chata.",
    "adjetivos"
  ],
  [
    "умный",
    "inteligente",
    "Умный человек.",
    "Pessoa inteligente.",
    "adjetivos"
  ],
  [
    "добрый",
    "gentil / bondoso",
    "Доброе сердце.",
    "Coração bondoso.",
    "adjetivos"
  ],
  [
    "весёлый",
    "alegre",
    "Весёлая компания.",
    "Companhia alegre.",
    "adjetivos"
  ],
  [
    "грустный",
    "triste",
    "Грустная песня.",
    "Música triste.",
    "adjetivos"
  ],
  [
    "усталый",
    "cansado",
    "Усталый взгляд.",
    "Olhar cansado.",
    "adjetivos"
  ],
  [
    "правый",
    "direito / certo",
    "Правая рука.",
    "Mão direita.",
    "adjetivos"
  ],
  [
    "левый",
    "esquerdo",
    "Левый поворот.",
    "Curva à esquerda.",
    "adjetivos"
  ],
  [
    "разный",
    "diferente / variado",
    "Разные мнения.",
    "Opiniões diferentes.",
    "adjetivos"
  ],
  [
    "похожий",
    "parecido",
    "Похожие слова.",
    "Palavras parecidas.",
    "adjetivos"
  ],
  [
    "белый",
    "branco",
    "Белый снег.",
    "Neve branca.",
    "cores"
  ],
  [
    "чёрный",
    "preto",
    "Чёрный кофе.",
    "Café preto.",
    "cores"
  ],
  [
    "красный",
    "vermelho",
    "Красное яблоко.",
    "Maçã vermelha.",
    "cores"
  ],
  [
    "синий",
    "azul escuro",
    "Синее небо.",
    "Céu azul.",
    "cores"
  ],
  [
    "голубой",
    "azul claro",
    "Голубая рубашка.",
    "Camisa azul clara.",
    "cores"
  ],
  [
    "зелёный",
    "verde",
    "Зелёный чай.",
    "Chá verde.",
    "cores"
  ],
  [
    "жёлтый",
    "amarelo",
    "Жёлтый лимон.",
    "Limão amarelo.",
    "cores"
  ],
  [
    "оранжевый",
    "laranja (cor)",
    "Оранжевый цвет.",
    "Cor laranja.",
    "cores"
  ],
  [
    "розовый",
    "rosa",
    "Розовые цветы.",
    "Flores cor-de-rosa.",
    "cores"
  ],
  [
    "фиолетовый",
    "roxo",
    "Фиолетовый шарф.",
    "Cachecol roxo.",
    "cores"
  ],
  [
    "коричневый",
    "marrom",
    "Коричневая сумка.",
    "Bolsa marrom.",
    "cores"
  ],
  [
    "серый",
    "cinza",
    "Серый день.",
    "Dia cinza.",
    "cores"
  ],
  [
    "лес",
    "floresta / mata",
    "Прогулка в лесу.",
    "Passeio na floresta.",
    "natureza"
  ],
  [
    "река",
    "rio",
    "Широкая река.",
    "Rio largo.",
    "natureza"
  ],
  [
    "озеро",
    "lago",
    "Чистое озеро.",
    "Lago limpo.",
    "natureza"
  ],
  [
    "море",
    "mar",
    "Тёплое море.",
    "Mar quente.",
    "natureza"
  ],
  [
    "гора",
    "montanha",
    "Высокая гора.",
    "Montanha alta.",
    "natureza"
  ],
  [
    "поле",
    "campo",
    "Зелёное поле.",
    "Campo verde.",
    "natureza"
  ],
  [
    "дерево",
    "árvore",
    "Высокое дерево.",
    "Árvore alta.",
    "natureza"
  ],
  [
    "цветок",
    "flor",
    "Красивый цветок.",
    "Flor bonita.",
    "natureza"
  ],
  [
    "трава",
    "grama",
    "Мокрая трава.",
    "Grama molhada.",
    "natureza"
  ],
  [
    "камень",
    "pedra",
    "Тяжёлый камень.",
    "Pedra pesada.",
    "natureza"
  ],
  [
    "земля",
    "terra / chão",
    "Сырая земля.",
    "Terra úmida.",
    "natureza"
  ],
  [
    "небо",
    "céu",
    "Чистое небо.",
    "Céu limpo.",
    "natureza"
  ],
  [
    "звезда",
    "estrela",
    "Яркая звезда.",
    "Estrela brilhante.",
    "natureza"
  ],
  [
    "луна",
    "lua",
    "Полная луна.",
    "Lua cheia.",
    "natureza"
  ],
  [
    "воздух",
    "ar",
    "Свежий воздух.",
    "Ar fresco.",
    "natureza"
  ],
  [
    "огонь",
    "fogo",
    "Тепло от огня.",
    "Calor do fogo.",
    "natureza"
  ],
  [
    "собака",
    "cachorro",
    "Добрая собака.",
    "Cachorro dócil.",
    "natureza"
  ],
  [
    "кошка",
    "gato",
    "Кошка спит на диване.",
    "O gato dorme no sofá.",
    "natureza"
  ],
  [
    "птица",
    "pássaro",
    "Птица поёт.",
    "O pássaro canta.",
    "natureza"
  ]
]
def norm_text(t):
    t = re.sub(r'[^\wа-я]+', ' ', (t or '').strip().lower().replace('ё', 'е'))
    return re.sub(r'\s+', ' ', t).strip()
def main():
    p = os.path.join(DATA_DIR, 'vocabulary.json')
    if not os.path.exists(p): return print('data/vocabulary.json nao encontrado')
    vocab = json.load(open(p, encoding='utf-8'))
    seen = {norm_text(v.get('ru')) for v in vocab}
    added = 0
    for ru, pt, ex_ru, ex_pt, tag in EXTRA_ITEMS:
        if norm_text(ru) not in seen:
            vocab.append({'ru': ru, 'pt': pt, 'tag': f'diaadia_{tag}', 'example': ex_ru, 'example_pt': ex_pt})
            seen.add(norm_text(ru))
            added += 1
    json.dump(vocab, open(p, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print(f'Verificado! Total vocabulario: {len(vocab)} (novas nesta execucao: {added})')
if __name__ == '__main__': main()
