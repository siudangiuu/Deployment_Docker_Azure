# 🚀 Lab6 WebAPI – Flask WebApp on Azure Container Registry & App Service

Dự án này là một **Flask Web Application** được đóng gói bằng **Docker**, push lên **Azure Container Registry (ACR)** và triển khai lên **Azure App Service (Linux, Custom Container)**.

---

## 🧩 Cấu trúc dự án

WebApp/
│
├── app.py
├── requirements.txt
├── Dockerfile
├── templates/
│ ├── index.html
│ ├── about.html
│ ├── services.html
│ └── contact.html
└── README.md

---

## ⚙️ 1. Cài đặt môi trường

Yêu cầu:
- [Docker Desktop](https://www.docker.com/products/docker-desktop/)
- [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
- Tài khoản [Microsoft Azure](https://portal.azure.com)

Kiểm tra phiên bản:
```bash
 docker --version

 az --version
2. Push image lên Azure Container Registry (ACR)

 3.1 Tạo ACR (chỉ tạo 1 lần)
az group create --name myResourceGroup --location eastus
az acr create --resource-group myResourceGroup --name thuytrinh172zhenarc --sku Basic

🔹3.2 Đăng nhập ACR
 az acr login -n thuytrinh172zhenarc

 az acr create --resource-group myResourceGroup --name thuytrinh172zhenarc --sku Basic

 az group create --name myResourceGroup --location eastus

 az provider register --namespace Microsoft.ContainerRegistry

 az webapp create --resource-group myResourceGroup --plan myAppServicePlan --name myLab6WebApp --deployment-container-image-name thuytrinh172zhenarc.azurecr.io/lab6-webapi:1.1
 
z acr update -n thuytrinh172zhenarc --admin-enabled true

az webapp config container set `
>>     --name myLab6WebApp `
>>     --resource-group myResourceGroup `
>>     --docker-custom-image-name thuytrinh172zhenarc.azurecr.io/lab6-webapi:1.1 `
>>     --docker-registry-server-url https://thuytrinh172zhenarc.azurecr.io `
>>     --docker-registry-server-user thuytrinh172zhenarc `
>>     --docker-registry-server-password *******************

az webapp log tail --name mylab6webapp --resource-group myResourceGroup

az webapp restart --name myLab6WebApp --resource-group myResourceGroup



3. Build và chạy local

+Tạo image Docker từ dự án Flask: 

docker tag lab6-webapi:1.0 thuytrinh172zhenarc.azurecr.io/lab6-webapi:1.0
docker build -t lab6-webapi:1.1 .
docker push thuytrinh172zhenarc.azurecr.io/lab6-webapi:1.1

🌏4. Truy cập ứng dụng

Sau khi deploy thành công, mở trình duyệt:

👉 https://mylab6webapp.azurewebsites.net




