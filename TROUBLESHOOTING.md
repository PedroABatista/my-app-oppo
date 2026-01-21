# 🔧 Guia de Troubleshooting - OPPO Sales Trainer

## ✅ Status Atual: APP FUNCIONANDO!

Os erros foram corrigidos! O app agora está rodando sem problemas.

---

## 📱 Como Testar no Celular

### Opção 1: Expo Go (Recomendado para Teste Rápido)

1. **Instale o Expo Go no seu celular:**
   - Android: https://play.google.com/store/apps/details?id=host.exp.exponent
   - iOS: https://apps.apple.com/app/expo-go/id982107779

2. **Abra o Expo Go**

3. **Escaneie o QR Code:**
   - O QR code aparece nos logs do Expo
   - Ou acesse: https://oppo-trainer-mobile.ngrok.io

4. **Aguarde carregar** (primeira vez pode demorar 30-60 segundos)

### Opção 2: Web Preview

Acesse diretamente no navegador:
```
https://oppo-mobile-app.preview.emergentagent.com
```

---

## 🐛 Problemas Comuns e Soluções

### ❌ Problema: "Unable to resolve module"
**Solução:**
```bash
cd /app/frontend
rm -rf node_modules
yarn install
sudo supervisorctl restart expo
```

### ❌ Problema: App fica na tela de loading
**Solução:**
```bash
# Limpe o cache do Metro
cd /app/frontend
npx expo start --clear
```

### ❌ Problema: "Network request failed"
**Causa:** Backend não está respondendo

**Solução:**
```bash
# Verifique o backend
curl http://localhost:8001/api/products

# Se não responder, reinicie
sudo supervisorctl restart backend

# Popular o banco novamente
curl -X POST http://localhost:8001/api/seed
```

### ❌ Problema: App carrega mas não mostra produtos
**Solução:**
```bash
# Verifique se há produtos no banco
curl http://localhost:8001/api/products | jq '. | length'

# Se retornar 0, popular:
curl -X POST http://localhost:8001/api/seed
```

### ❌ Problema: Erro "window is not defined"
**Status:** ✅ **JÁ CORRIGIDO!**

Os arquivos foram atualizados para usar `Platform.OS` e evitar AsyncStorage no servidor.

### ❌ Problema: Expo reinicia constantemente
**Solução:**
```bash
# Mate todos os processos
sudo supervisorctl stop expo
pkill -9 node
pkill -9 ngrok
sleep 3

# Reinicie limpo
sudo supervisorctl start expo
```

---

## 📊 Verificar Status dos Serviços

```bash
# Ver status geral
sudo supervisorctl status

# Backend deve estar RUNNING
# Expo deve estar RUNNING
# MongoDB deve estar RUNNING
```

## 🔍 Ver Logs em Tempo Real

```bash
# Logs do Expo (frontend)
tail -f /var/log/supervisor/expo.out.log

# Erros do Expo
tail -f /var/log/supervisor/expo.err.log

# Logs do Backend
tail -f /var/log/supervisor/backend.out.log
```

---

## ✅ Checklist de Verificação

Antes de testar no celular, confirme:

- [ ] Backend está RUNNING
- [ ] MongoDB está RUNNING  
- [ ] Expo está RUNNING
- [ ] Sem erros em `/var/log/supervisor/expo.err.log`
- [ ] API responde: `curl http://localhost:8001/api/products`
- [ ] Produtos no banco: `curl http://localhost:8001/api/products | jq length` (deve ser 11)
- [ ] Tunnel ready aparece nos logs

---

## 🚀 Se Tudo Estiver OK

1. **No Expo Go:** Escaneie o QR code
2. **Aguarde 30-60 segundos** (primeira carga)
3. **App deve abrir** na tela Home

---

## 📱 Testando Funcionalidades

### Teste 1: Home Screen
- Deve mostrar logo OPPO
- 4 cards de funcionalidades
- Estatísticas (50+ países, 400M+ usuários)

### Teste 2: Products
- Listagem de 11 produtos
- Filtro por categoria (Entrada, Intermediário, Premium)
- Clicar em um produto abre modal com detalhes

### Teste 3: Compare
- Selecione até 4 produtos
- Tabela comparativa aparece
- Botões "Baixar PDF" e "Compartilhar" funcionam

### Teste 4: Arguments
- Cards expansíveis por produto
- Cliente ideal, motivos, frases prontas

### Teste 5: About
- Timeline OPPO
- Links funcionam

---

## 🌐 Testar Idiomas

1. Toque no seletor de idioma (canto superior direito)
2. Escolha: Português, English ou 中文
3. Todo o app muda de idioma

---

## 🔄 Reiniciar Tudo do Zero

Se nada funcionar:

```bash
# Pare tudo
sudo supervisorctl stop all

# Mate processos órfãos
pkill -9 node
pkill -9 ngrok

# Limpe cache
cd /app/frontend
rm -rf .expo
rm -rf node_modules/.cache

# Inicie tudo
sudo supervisorctl start all

# Aguarde 30 segundos
sleep 30

# Verifique status
sudo supervisorctl status
```

---

## 📞 Ainda com Problemas?

Me envie estas informações:

1. **Screenshot do erro no celular**
2. **Últimas 50 linhas dos logs:**
```bash
tail -50 /var/log/supervisor/expo.err.log
```

3. **Status dos serviços:**
```bash
sudo supervisorctl status
```

4. **Teste do backend:**
```bash
curl http://localhost:8001/api/products | jq '. | length'
```

---

## ✅ Correções Já Aplicadas

1. ✅ Corrigido erro "window is not defined" no i18n
2. ✅ Corrigido AsyncStorage para funcionar só no mobile
3. ✅ Adicionado Platform.OS checks
4. ✅ Cache offline funciona apenas no nativo
5. ✅ Backend populado com 11 produtos

**O app está pronto para testar! 🚀**
