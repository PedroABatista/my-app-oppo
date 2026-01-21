# 📱 OPPO Sales Trainer - App Mobile

![OPPO Logo](https://upload.wikimedia.org/wikipedia/commons/thumb/0/0a/OPPO_LOGO_2019.svg/320px-OPPO_LOGO_2019.svg.png)

## 🎯 Sobre o Projeto

Aplicativo móvel completo para capacitação de promotores da marca OPPO, replicando e melhorando o site original com funcionalidades nativas mobile.

### ✨ Principais Funcionalidades

- 📦 **Catálogo Completo**: 11 produtos OPPO com specs detalhadas
- 🔄 **Comparador Avançado**: Compare até 4 modelos simultaneamente
- 💬 **Argumentos de Venda**: Frases prontas e estratégias
- 🌐 **Multilíngue**: Português, Inglês e Mandarim (中文)
- 📴 **Modo Offline**: Cache inteligente para uso sem internet
- 📄 **Export PDF**: Gere e compartilhe comparações
- 🔗 **Compartilhamento**: WhatsApp, Email, Telegram, etc.

## 🚀 Como Usar

### Testar Online (Web)
```
https://oppo-mobile-app.preview.emergentagent.com
```

### Testar no Celular (Expo Go)

1. Instale o **Expo Go**:
   - [Android](https://play.google.com/store/apps/details?id=host.exp.exponent)
   - [iOS](https://apps.apple.com/app/expo-go/id982107779)

2. Escaneie o QR Code do terminal

3. O app será carregado instantaneamente!

## 📦 Gerar APK Android

### Método 1: EAS Build (Recomendado)

```bash
# Instalar EAS CLI
npm install -g eas-cli

# Entrar no projeto
cd /app/frontend

# Login
eas login

# Configurar (primeira vez)
eas build:configure

# Gerar APK
eas build --platform android --profile preview
```

Aguarde 15-30 minutos e você receberá o link do APK pronto!

### Método 2: Build Local

```bash
cd /app/frontend
npx expo prebuild
cd android
./gradlew assembleRelease
```

APK estará em: `android/app/build/outputs/apk/release/app-release.apk`

## 🏗️ Estrutura do Projeto

```
/app/
├── backend/               # API FastAPI + MongoDB
│   ├── server.py         # 11 produtos com dados completos
│   └── requirements.txt
├── frontend/             # Expo + React Native
│   ├── app/             # Rotas (File-based routing)
│   │   ├── (tabs)/      # 5 telas principais
│   │   └── _layout.tsx
│   ├── components/      # Componentes reutilizáveis
│   ├── services/        # API client + cache
│   ├── locales/         # PT, EN, ZH
│   └── utils/           # i18n
└── GUIA_COMPLETO.md     # Documentação detalhada
```

## 📱 Telas do App

### 1. Home (Início)
- Hero section OPPO
- Grid de recursos
- Estatísticas globais
- Seletor de idioma

### 2. Products (Produtos)
- Lista completa com filtros
- Categorias: Entrada, Intermediário, Premium
- Modal com detalhes e argumentos
- Pull-to-refresh

### 3. Compare (Comparar)
- Seleção de 4 produtos
- Tabela comparativa scrollável
- Export PDF
- Compartilhamento

### 4. Arguments (Argumentos)
- Cards expansíveis
- Cliente ideal
- Motivos para vender
- Frases prontas
- Dicas gerais

### 5. About (Sobre)
- Timeline OPPO (2004-2024)
- Missão e valores
- Estatísticas
- Links úteis

## 🛠️ Tecnologias Utilizadas

### Frontend
- **Expo** - Framework React Native
- **Expo Router** - File-based navigation
- **React Navigation** - Tab navigation
- **i18next** - Internacionalização
- **AsyncStorage** - Cache offline
- **Expo Print** - Geração PDF
- **Expo Sharing** - Compartilhamento
- **Ionicons** - Ícones

### Backend
- **FastAPI** - API REST
- **MongoDB** - Banco de dados
- **Motor** - MongoDB async driver
- **Pydantic** - Validação de dados

## 📊 Dados dos Produtos

### Série A (5 modelos)
- A5 4G - R$ 1.399
- A60 - R$ 1.299
- A40 - R$ 999
- A5 5G - R$ 1.899
- A5 Pro - R$ 2.199

### Série Reno (6 modelos)
- Reno 13 - R$ 2.999
- Reno 13F - R$ 2.799
- Reno 14 - R$ 3.299
- Reno 14F - R$ 3.499
- Reno 15 - R$ 3.799
- Reno 15 Pro Max - R$ 4.999

## 🎨 Design System

- **Cores Primárias**: OPPO Green (#008000), Black (#000000)
- **Tipografia**: Poppins (títulos), Inter (corpo)
- **Ícones**: Ionicons
- **Espaçamento**: Grid de 8pt
- **Bordas**: 12-16px arredondadas
- **Sombras**: Elevation system

## 🔧 APIs Disponíveis

```
GET    /api/products              # Lista produtos
GET    /api/products/{id}         # Detalhes
GET    /api/compare?ids=x,y,z     # Comparar
GET    /api/categories            # Categorias
POST   /api/seed                  # Popular DB
POST   /api/products              # Criar
PUT    /api/products/{id}         # Atualizar
DELETE /api/products/{id}         # Deletar
```

## 📝 Configuração

### Backend (.env)
```env
MONGO_URL=mongodb://localhost:27017
DB_NAME=oppo_trainer
```

### Frontend (.env)
```env
EXPO_PUBLIC_BACKEND_URL=https://seu-backend.com
```

## 🧪 Testar Backend

```bash
# Listar produtos
curl http://localhost:8001/api/products

# Popular banco
curl -X POST http://localhost:8001/api/seed

# Comparar
curl "http://localhost:8001/api/compare?ids=ID1,ID2"
```

## 🌐 Idiomas Suportados

- 🇧🇷 **Português** (padrão)
- 🇺🇸 **English**
- 🇨🇳 **中文** (Mandarim)

Troca automática baseada no idioma do dispositivo.

## 📄 Licença

Desenvolvido para fins de treinamento e capacitação.  
Todas as marcas e logotipos são propriedade da OPPO.

## 👨‍💻 Desenvolvedor

**Pedro H. A. Batista**
- LinkedIn: [/in/pedrohabatista](https://www.linkedin.com/in/pedrohabatista/)
- GitHub: [@PedroABatista](https://github.com/PedroABatista)

## 📚 Documentação Completa

Para instruções detalhadas, consulte:
- **[GUIA_COMPLETO.md](/app/GUIA_COMPLETO.md)** - Documentação técnica completa

---

**Versão:** 1.0.0  
**Última atualização:** Janeiro 2025  
**Status:** ✅ Produção
