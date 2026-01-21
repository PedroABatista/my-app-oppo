# OPPO Sales Trainer - Guia Completo

## 📱 Sobre o App

O **OPPO Sales Trainer** é um aplicativo móvel completo para capacitação de promotores da marca OPPO, desenvolvido com Expo (React Native), FastAPI e MongoDB.

### ✨ Funcionalidades Principais

1. **Catálogo de Produtos** - 11 modelos OPPO com especificações completas
2. **Comparador** - Compare até 4 modelos lado a lado
3. **Argumentos de Venda** - Frases prontas e estratégias para vendas
4. **Multilíngue** - Suporte para Português, Inglês e Mandarim
5. **Modo Offline** - Cache automático para uso sem internet
6. **Exportação PDF** - Gere e compartilhe comparações
7. **Compartilhamento** - Compartilhe via WhatsApp, email, etc.

### 📋 Produtos Incluídos

**Série A (Entrada/Intermediário):**
- OPPO A5 4G (R$ 1.399) - Bateria 6000mAh
- OPPO A60 (R$ 1.299) - 256GB armazenamento
- OPPO A40 (R$ 999) - Modelo mais acessível
- OPPO A5 5G (R$ 1.899) - Conectividade 5G
- OPPO A5 Pro (R$ 2.199) - OIS + 67W

**Série Reno (Premium):**
- OPPO Reno 13 (R$ 2.999) - 80W + IP69
- OPPO Reno 13F (R$ 2.799) - Tela 10000 nits
- OPPO Reno 14 (R$ 3.299) - Zoom 3.5x
- OPPO Reno 14F (R$ 3.499) - Bateria 6000mAh
- OPPO Reno 15 (R$ 3.799) - Zoom 5x periscópio
- OPPO Reno 15 Pro Max (R$ 4.999) - Câmera 200MP + 120W

## 🏗️ Arquitetura

```
Backend (FastAPI + MongoDB)
├── API REST completa com CRUD
├── Sistema de seed automático
├── Suporte multilíngue nos dados
└── Cache e otimizações

Frontend (Expo + React Native)
├── Navegação por tabs
├── Sistema i18n (PT/EN/ZH)
├── Cache offline (AsyncStorage)
├── Exportação PDF
└── Compartilhamento nativo
```

## 🚀 Como Testar o App

### 1. Via Web (Navegador)
Acesse diretamente no navegador:
- URL: `https://oppo-mobile-app.preview.emergentagent.com`

### 2. Via Expo Go (Celular Real)

**Passo 1:** Instale o Expo Go
- Android: https://play.google.com/store/apps/details?id=host.exp.exponent
- iOS: https://apps.apple.com/app/expo-go/id982107779

**Passo 2:** Escaneie o QR Code
- Abra o Expo Go no seu celular
- Toque em "Scan QR Code"
- Aponte para o QR code exibido no terminal/logs do Expo

### 3. Via Android Studio (Emulador)
```bash
cd /app/frontend
npx expo start --android
```

## 📦 Como Gerar o APK para Android

### Opção 1: Build Local (Desenvolvimento)

```bash
# 1. Instale o EAS CLI
npm install -g eas-cli

# 2. Entre no diretório do projeto
cd /app/frontend

# 3. Configure o EAS (primeira vez)
eas login
eas build:configure

# 4. Gere o APK
eas build --platform android --profile preview
```

O APK será gerado e você receberá um link para download.

### Opção 2: Build para Produção (Google Play)

```bash
# Build otimizado para produção
eas build --platform android --profile production
```

### Opção 3: APK Local (sem EAS)

```bash
# 1. Instale dependências Android
cd /app/frontend
npx expo prebuild

# 2. Gere APK
cd android
./gradlew assembleRelease

# APK estará em: android/app/build/outputs/apk/release/
```

## 🔧 Configurações do Backend

### Endpoints Disponíveis

```
GET  /api/products           - Lista todos os produtos
GET  /api/products/{id}      - Detalhes de um produto
POST /api/products           - Criar produto (admin)
PUT  /api/products/{id}      - Atualizar produto
DELETE /api/products/{id}    - Deletar produto
GET  /api/compare?ids=x,y,z  - Comparar produtos
GET  /api/categories         - Listar categorias
POST /api/seed               - Popular banco de dados
```

### Testar Backend

```bash
# Listar produtos
curl http://localhost:8001/api/products

# Popular banco (se vazio)
curl -X POST http://localhost:8001/api/seed

# Comparar 2 produtos (substitua pelos IDs reais)
curl "http://localhost:8001/api/compare?ids=ID1,ID2"

# Buscar por categoria
curl "http://localhost:8001/api/products?category=Premium"
```

## 🌐 Configuração de Idiomas

O app detecta automaticamente o idioma do dispositivo e oferece:
- 🇧🇷 Português (padrão)
- 🇺🇸 English
- 🇨🇳 中文 (Mandarim)

Para trocar manualmente, use o seletor no canto superior direito de cada tela.

## 📱 Funcionalidades por Tela

### 1. Home (Início)
- Hero section com call-to-actions
- Grid de recursos
- Estatísticas da OPPO
- Seeding automático do banco

### 2. Products (Produtos)
- Listagem completa com imagens
- Filtro por categoria
- Pull-to-refresh
- Modal com detalhes completos
- Specs técnicas
- Argumentos de venda por produto

### 3. Compare (Comparar)
- Seleção de até 4 produtos
- Tabela comparativa horizontal scrollável
- Destaque de diferenças
- Exportação para PDF
- Compartilhamento via apps nativos

### 4. Arguments (Argumentos)
- Cards expansíveis por produto
- Cliente ideal
- Motivos para vender
- Frases prontas
- Dicas gerais de vendas

### 5. About (Sobre)
- História da OPPO
- Timeline interativa
- Missão e valores
- Estatísticas
- Links úteis

## 🎨 Design System

### Cores
- Primary: `#008000` (OPPO Green)
- Secondary: `#000000` (Black)
- Background: `#F5F5F5`
- Text: `#212121`

### Tipografia
- Títulos: Poppins Bold
- Corpo: Inter Regular

### Componentes
- Cards com shadow elevation
- Bordas arredondadas (12-16px)
- Ícones do Ionicons
- Animações suaves

## 🔄 Cache e Offline

O app implementa cache inteligente:
- **Produtos**: Cache de 30 minutos
- **Categorias**: Cache de 30 minutos
- **Idioma**: Persistido permanentemente
- **Pull-to-refresh**: Força atualização

## 📤 Exportação e Compartilhamento

### PDF Export
- Layout otimizado
- Tabela comparativa
- Rodapé com data e marca
- Cores OPPO

### Compartilhamento
- WhatsApp
- Email
- Telegram
- Outros apps de mensagem

## 🐛 Troubleshooting

### App não carrega produtos
```bash
# Verifique se o backend está rodando
curl http://localhost:8001/api/products

# Popular o banco novamente
curl -X POST http://localhost:8001/api/seed
```

### Erro de build
```bash
# Limpe cache
cd /app/frontend
rm -rf node_modules
yarn install
```

### Problemas com i18n
```bash
# Verifique os arquivos de tradução
ls /app/frontend/locales/
```

## 📝 Próximos Passos

Para continuar o desenvolvimento:

1. **Adicionar mais produtos**: Edite `/app/backend/server.py` no endpoint `/seed`
2. **Customizar design**: Modifique os arquivos em `/app/frontend/app/(tabs)/`
3. **Adicionar idiomas**: Crie novos arquivos em `/app/frontend/locales/`
4. **Melhorar comparador**: Edite `/app/frontend/app/(tabs)/compare.tsx`

## 🎯 Para Gerar o APK Final

### Método Recomendado (EAS Build)

1. **Instale EAS CLI globalmente:**
```bash
npm install -g eas-cli
```

2. **Entre no projeto:**
```bash
cd /app/frontend
```

3. **Login no Expo:**
```bash
eas login
```

4. **Configure (primeira vez apenas):**
```bash
eas build:configure
```

5. **Gere o APK:**
```bash
# APK de desenvolvimento/teste
eas build --platform android --profile preview

# APK para produção (Google Play)
eas build --platform android --profile production
```

6. **Aguarde o build** (15-30 minutos)
   - Você receberá um link para download do APK
   - O APK pode ser instalado diretamente em dispositivos Android

### Observações Importantes

- **Primeira build**: Pode levar mais tempo
- **Créditos gratuitos**: Expo oferece builds gratuitos limitados
- **Assinatura**: Para produção, você precisará de uma chave de assinatura
- **Tamanho**: APK final terá aproximadamente 50-80MB

## 📞 Suporte

Para dúvidas ou problemas:
- Backend: Verifique logs em `/var/log/supervisor/backend.err.log`
- Frontend: Verifique logs em `/var/log/supervisor/expo.out.log`
- MongoDB: Verifique conexão com `curl http://localhost:8001/api/products`

---

**Desenvolvido por:** Pedro H. A. Batista  
**Tecnologias:** Expo, React Native, FastAPI, MongoDB  
**Versão:** 1.0.0
