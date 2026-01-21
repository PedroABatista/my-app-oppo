# 📦 COMO GERAR O APK - GUIA PASSO A PASSO

## ✅ Opção 1: EAS Build (Recomendado - Mais Fácil)

### Passo 1: Instalar EAS CLI
```bash
npm install -g eas-cli
```

### Passo 2: Fazer Login
```bash
cd /app/frontend
eas login
```
- Se não tiver conta, crie em: https://expo.dev/signup
- Digite seu email e senha

### Passo 3: Configurar o Projeto (primeira vez)
```bash
eas build:configure
```
- Escolha "All" quando perguntar sobre plataformas

### Passo 4: Gerar o APK
```bash
# APK para instalar diretamente no celular (RECOMENDADO)
eas build --platform android --profile preview

# OU para produção (Google Play Store)
eas build --platform android --profile production
```

### Passo 5: Aguardar
- Build leva **15-30 minutos**
- Você receberá um **link para download** do APK
- O link fica disponível por 30 dias

### Passo 6: Instalar
1. Baixe o APK no celular
2. Abra o arquivo
3. Permita instalação de fontes desconhecidas (se pedir)
4. Instale e use!

---

## 🔧 Opção 2: Build Local (Avançado)

### Requisitos:
- Android Studio instalado
- Java JDK 11+
- Android SDK

### Comandos:
```bash
cd /app/frontend

# 1. Gerar arquivos nativos
npx expo prebuild --clean

# 2. Entrar no diretório Android
cd android

# 3. Gerar APK
./gradlew assembleRelease

# APK estará em:
# android/app/build/outputs/apk/release/app-release.apk
```

---

## 📱 Opção 3: Usar Expo Application Services (Web)

1. Acesse: https://expo.dev
2. Faça login
3. Crie um novo projeto
4. Faça upload do código
5. Clique em "Build" → "Android" → "APK"
6. Aguarde e baixe

---

## ⚡ Método Mais Rápido (Recomendado)

```bash
# Um comando só:
cd /app/frontend && npx eas-cli login && eas build -p android --profile preview
```

Depois é só aguardar o link do APK!

---

## 🎯 Detalhes Importantes

### APK Preview vs Production

**Preview (Recomendado para você):**
- APK que pode ser instalado diretamente
- Não precisa da Google Play Store
- Ideal para testes e distribuição interna
- Comando: `eas build -p android --profile preview`

**Production:**
- Para publicar na Google Play Store
- Requer assinatura de app
- Processo mais longo
- Comando: `eas build -p android --profile production`

### Credenciais

Se o EAS pedir credenciais Android:
- Pode deixar o EAS gerar automaticamente
- Ou fornecer suas próprias credenciais

### Builds Gratuitas

- Expo oferece builds gratuitos limitados
- Depois pode precisar de plano pago
- 1-2 builds devem ser suficientes

---

## 📋 Checklist Antes de Gerar

✅ App funcionando (você já testou)
✅ Comparador funcionando
✅ Suas informações no About
✅ 11 produtos carregados
✅ Backend rodando

---

## 🚀 Comando Final Recomendado

```bash
cd /app/frontend
npm install -g eas-cli
eas login
eas build --platform android --profile preview
```

Aguarde 15-30 minutos e você terá o **link do APK**!

---

## ❓ Troubleshooting

### "Command not found: eas"
```bash
npm install -g eas-cli
```

### "Not logged in"
```bash
eas login
```

### "No eas.json found"
```bash
eas build:configure
```

### Build falhou
- Verifique os logs
- Geralmente é problema de credenciais
- Deixe o EAS gerar automaticamente

---

## 📞 Suporte EAS

- Documentação: https://docs.expo.dev/build/setup/
- Forum: https://forums.expo.dev

---

## 🎉 Resultado Final

Após o build você terá:
- **arquivo.apk** (~50-80MB)
- Pode instalar em qualquer Android
- App funciona offline (com cache)
- Todas as funcionalidades incluídas

---

**BOA SORTE COM O BUILD!** 🚀

Se tiver algum erro, me avise!
