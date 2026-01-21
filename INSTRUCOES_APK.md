# 📱 Como Gerar o APK do OPPO Sales Trainer

## Opção 1: EAS Build (Recomendado - Mais Fácil)

### Passo 1: Instalar EAS CLI
```bash
npm install -g eas-cli
```

### Passo 2: Fazer Login no Expo
```bash
cd /app/frontend
eas login
```
*Digite seu email e senha do Expo (crie uma conta grátis em expo.dev se não tiver)*

### Passo 3: Configurar o Projeto (primeira vez)
```bash
eas build:configure
```

### Passo 4: Gerar o APK
```bash
# Para teste/desenvolvimento
eas build --platform android --profile preview

# Para produção (Google Play Store)
eas build --platform android --profile production
```

### Passo 5: Aguardar e Baixar
- O build leva **15-30 minutos**
- Você receberá um link para **baixar o APK**
- Instale diretamente no Android

---

## Opção 2: Build Local (Avançado)

### Requisitos
- Android Studio instalado
- Java JDK 11 ou superior
- Android SDK

### Passos
```bash
cd /app/frontend

# 1. Gerar arquivos nativos
npx expo prebuild

# 2. Entrar no diretório Android
cd android

# 3. Gerar APK
./gradlew assembleRelease

# APK estará em:
# android/app/build/outputs/apk/release/app-release.apk
```

---

## ✅ Características do APK

- **Nome**: OPPO Sales Trainer
- **Package**: com.oppo.salestrainer
- **Tamanho**: ~50-80MB
- **Versão**: 1.0.0
- **Compatibilidade**: Android 5.0+

## 📋 Funcionalidades Incluídas

✅ 11 produtos OPPO completos  
✅ Comparador de até 4 modelos  
✅ 3 idiomas (PT/EN/ZH)  
✅ Modo offline com cache  
✅ Exportação PDF  
✅ Compartilhamento nativo  
✅ Argumentos de venda  
✅ Timeline OPPO

## 🔗 URLs do App

- **Web Preview**: https://oppo-mobile-app.preview.emergentagent.com
- **API Backend**: /api/* endpoints
- **QR Code**: Escanear no Expo Go para testar

---

**Desenvolvido por:** Pedro H. A. Batista  
**Tecnologia:** Expo + React Native + FastAPI + MongoDB
