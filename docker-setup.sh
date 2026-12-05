#!/bin/sh
# @VanillaNahida
# BerkasUnduhBerkas, BuatDirektori
# X86Ubuntu, 

# Proses
handle_interrupt() {
    echo ""
 echo "Pengguna(Ctrl+CEsc)"
 echo ", Silakan "
    exit 1
}

# , ProsesCtrl+C
trap handle_interrupt SIGINT

# ProsesEsc
# Simpan
old_stty_settings=$(stty -g)
# Respons, 
stty -icanon -echo min 1 time 0

# Esc
(while true; do
    read -r key
    if [[ $key == $'\e' ]]; then
 # Esc, Proses
        kill -SIGINT $$
        break
    fi
done) &

# 
trap 'stty "$old_stty_settings"' EXIT


# 
echo -e "\e[1;32m" # 
cat << "EOF"
: @Bilibili 
 __      __            _  _  _            _   _         _      _      _        
 \ \    / /           (_)| || |          | \ | |       | |    (_)    | |       
  \ \  / /__ _  _ __   _ | || |  __ _    |  \| |  __ _ | |__   _   __| |  __ _ 
   \ \/ // _` || '_ \ | || || | / _` |   | . ` | / _` || '_ \ | | / _` | / _` |
    \  /| (_| || | | || || || || (_| |   | |\  || (_| || | | || || (_| || (_| |
     \/  \__,_||_| |_||_||_||_| \__,_|   |_| \_| \__,_||_| |_||_| \__,_| \__,_|                                                                                                                                                                                                                               
EOF
echo -e "\e[0m" # 
echo -e "\e[1;36m MrGreat Server Ver 0.2 2025820Perbarui \e[0m\n"
sleep 1



# whiptail
check_whiptail() {
    if ! command -v whiptail &> /dev/null; then
 echo "sedang whiptail..."
        apt update
        apt install -y whiptail
    fi
}

check_whiptail

# Buat
whiptail --title "" --yesno "MrGreat Server, ?" \
 --yes-button "" --no-button "Keluar" 10 50

# Pengguna
case $? in
  0)
    ;;
  1)
    exit 1
    ;;
esac

# rootIzin
if [ $EUID -ne 0 ]; then
 whiptail --title "IzinKesalahan" --msgbox "Silakan rootIzin" 10 50
    exit 1
fi

# 
if [ -f /etc/os-release ]; then
    . /etc/os-release
    if [ "$ID" != "debian" ] && [ "$ID" != "ubuntu" ]; then
 whiptail --title "Kesalahan" --msgbox "Debian/Ubuntu" 10 60
        exit 1
    fi
else
 whiptail --title "Kesalahan" --msgbox ", Debian/Ubuntu" 10 60
    exit 1
fi

# UnduhFile Konfigurasi
check_and_download() {
    local filepath=$1
    local url=$2
    if [ ! -f "$filepath" ]; then
        if ! curl -fL --progress-bar "$url" -o "$filepath"; then
 whiptail --title "Kesalahan" --msgbox "${filepath}BerkasUnduhGagal" 10 50
            exit 1
        fi
    else
 echo "${filepath}Berkas, Unduh"
    fi
}

# 
check_installed() {
 # Direktori
    if [ -d "/opt/mrgreat-server/" ] && [ "$(ls -A /opt/mrgreat-server/)" ]; then
        DIR_CHECK=1
    else
        DIR_CHECK=0
    fi
    
 # 
    if docker inspect mrgreat-server > /dev/null 2>&1; then
        CONTAINER_CHECK=1
    else
        CONTAINER_CHECK=0
    fi
    
 # 
    if [ $DIR_CHECK -eq 1 ] && [ $CONTAINER_CHECK -eq 1 ]; then
 return 0 # 
    else
 return 1 # 
    fi
}

# Perbarui
if check_installed; then
 if whiptail --title "" --yesno "MrGreat Server, ?" 10 60; then
 # Pengguna, 
 echo "..."
        
 # Hentikandocker-compose
        docker compose -f /opt/mrgreat-server/docker-compose_all.yml down
        
 # HentikanHapus(tidak ditemukan)
        containers=(
            "mrgreat-server"
            "mrgreat-server-web"
            "mrgreat-server-db"
            "mrgreat-server-redis"
        )
        
        for container in "${containers[@]}"; do
            if docker ps -a --format '{{.Names}}' | grep -q "^${container}$"; then
                docker stop "$container" >/dev/null 2>&1 && \
                docker rm "$container" >/dev/null 2>&1 && \
 echo "Berhasil: $container"
            else
 echo "tidak ditemukan, : $container"
            fi
        done
        
 # Hapus(tidak ditemukan)
        images=(
            "ghcr.nju.edu.cn/xinnan-tech/mrgreat-server:server_latest"
            "ghcr.nju.edu.cn/xinnan-tech/mrgreat-server:web_latest"
        )
        
        for image in "${images[@]}"; do
            if docker images --format '{{.Repository}}:{{.Tag}}' | grep -q "^${image}$"; then
                docker rmi "$image" >/dev/null 2>&1 && \
 echo "BerhasilHapus: $image"
            else
 echo "tidak ditemukan, : $image"
            fi
        done
        
 echo ""
        
 # File Konfigurasi
        mkdir -p /opt/mrgreat-server/backup/
        if [ -f /opt/mrgreat-server/data/.config.yaml ]; then
            cp /opt/mrgreat-server/data/.config.yaml /opt/mrgreat-server/backup/.config.yaml
 echo "File Konfigurasi /opt/mrgreat-server/backup/.config.yaml"
        fi
        
 # UnduhFile Konfigurasi
        check_and_download "/opt/mrgreat-server/docker-compose_all.yml" "https://ghfast.top/https://raw.githubusercontent.com/xinnan-tech/mrgreat-server/refs/heads/main/main/mrgreat-server/docker-compose_all.yml"
        check_and_download "/opt/mrgreat-server/data/.config.yaml" "https://ghfast.top/https://raw.githubusercontent.com/xinnan-tech/mrgreat-server/refs/heads/main/main/mrgreat-server/config_from_api.yaml"
        
 # MulaiDocker
 echo "Mulai..."
 # , Unduh
        UPGRADE_COMPLETED=1
        docker compose -f /opt/mrgreat-server/docker-compose_all.yml up -d
    else
 whiptail --title "" --msgbox ", . " 10 50
 # , 
    fi
fi


# curl
if ! command -v curl &> /dev/null; then
    echo "------------------------------------------------------------"
 echo "curl, sedang ..."
    apt update
    apt install -y curl
else
    echo "------------------------------------------------------------"
 echo "curl, "
fi

# Docker
if ! command -v docker &> /dev/null; then
    echo "------------------------------------------------------------"
 echo "Docker, sedang ..."
    
 # 
    DISTRO=$(lsb_release -cs)
    MIRROR_URL="https://mirrors.aliyun.com/docker-ce/linux/ubuntu"
    GPG_URL="https://mirrors.aliyun.com/docker-ce/linux/ubuntu/gpg"
    
 # 
    apt update
    apt install -y apt-transport-https ca-certificates curl software-properties-common gnupg
    
 # BuatKunci APIDirektoriKunci API
    mkdir -p /etc/apt/keyrings
    curl -fsSL "$GPG_URL" | gpg --dearmor -o /etc/apt/keyrings/docker.gpg
    
 # 
    echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.gpg] $MIRROR_URL $DISTRO stable" \
        > /etc/apt/sources.list.d/docker.list
    
 # Kunci API(Kunci APIVerifikasiGagal)
    apt-key adv --keyserver keyserver.ubuntu.com --recv-keys 7EA0A9C3F273FCD8 2>/dev/null || \
 echo "Peringatan: Kunci APIGagal, ..."
    
 # Docker
    apt update
    apt install -y docker-ce docker-ce-cli containerd.io
    
 # Mulai
    systemctl start docker
    systemctl enable docker
    
 # Berhasil
    if docker --version; then
        echo "------------------------------------------------------------"
 echo "Docker!"
    else
 whiptail --title "Kesalahan" --msgbox "DockerGagal, Silakan . " 10 50
        exit 1
    fi
else
 echo "Docker, "
fi

# DockerKonfigurasi
MIRROR_OPTIONS=(
 "1" " ()"
 "2" ""
 "3" ""
 "4" "163"
 "5" ""
 "6" ""
 "7" ""
 "8" "Konfigurasi"
)

MIRROR_CHOICE=$(whiptail --title "Docker" --menu "Silakan Docker" 20 60 10 \
"${MIRROR_OPTIONS[@]}" 3>&1 1>&2 2>&3) || {
 echo "Pengguna, Keluar"
    exit 1
}

case $MIRROR_CHOICE in
    1) MIRROR_URL="https://docker.xuanyuan.me" ;; 
    2) MIRROR_URL="https://mirror.ccs.tencentyun.com" ;; 
    3) MIRROR_URL="https://docker.mirrors.ustc.edu.cn" ;; 
    4) MIRROR_URL="https://hub-mirror.c.163.com" ;; 
    5) MIRROR_URL="https://05f073ad3c0010ea0f4bc00b7105ec20.mirror.swr.myhuaweicloud.com" ;; 
    6) MIRROR_URL="https://registry.aliyuncs.com" ;; 
 7) MIRROR_URL=$(whiptail --title "" --inputbox "Silakan URL:" 10 60 3>&1 1>&2 2>&3) ;; 
    8) MIRROR_URL="" ;; 
esac

if [ -n "$MIRROR_URL" ]; then
    mkdir -p /etc/docker
    if [ -f /etc/docker/daemon.json ]; then
        cp /etc/docker/daemon.json /etc/docker/daemon.json.bak
    fi
    cat > /etc/docker/daemon.json <<EOF
{
    "dns": ["8.8.8.8", "114.114.114.114"],
    "registry-mirrors": ["$MIRROR_URL"]
}
EOF
 whiptail --title "KonfigurasiBerhasil" --msgbox "Berhasil: $MIRROR_URL\nSilakan EnterMuat ulangDocker..." 12 60
    echo "------------------------------------------------------------"
 echo "Muat ulangDocker..."
    systemctl restart docker.service
fi

# BuatDirektori
echo "------------------------------------------------------------"
echo "BuatDirektori..."
# BuatDataDirektori
if [ ! -d /opt/mrgreat-server/data ]; then
    mkdir -p /opt/mrgreat-server/data
 echo "BuatDataDirektori: /opt/mrgreat-server/data"
else
 echo "Direktorimrgreat-server/data, Buat"
fi

# BuatDirektori
if [ ! -d /opt/mrgreat-server/models/SenseVoiceSmall ]; then
    mkdir -p /opt/mrgreat-server/models/SenseVoiceSmall
 echo "BuatDirektori: /opt/mrgreat-server/models/SenseVoiceSmall"
else
 echo "Direktorimrgreat-server/models/SenseVoiceSmall, Buat"
fi

echo "------------------------------------------------------------"
echo "UnduhPengenalan Suara (ASR)"
# UnduhBerkas
MODEL_PATH="/opt/mrgreat-server/models/SenseVoiceSmall/model.pt"
if [ ! -f "$MODEL_PATH" ]; then
    (
    for i in {1..20}; do
        echo $((i*5))
        sleep 0.5
    done
 ) | whiptail --title "Unduh" --gauge "UnduhPengenalan Suara (ASR)..." 10 60 0
    curl -fL --progress-bar https://modelscope.cn/models/iic/SenseVoiceSmall/resolve/master/model.pt -o "$MODEL_PATH" || {
 whiptail --title "Kesalahan" --msgbox "model.ptBerkasUnduhGagal" 10 50
        exit 1
    }
else
 echo "model.ptBerkas, Unduh"
fi

# , Unduh
if [ -z "$UPGRADE_COMPLETED" ]; then
    check_and_download "/opt/mrgreat-server/docker-compose_all.yml" "https://ghfast.top/https://raw.githubusercontent.com/xinnan-tech/mrgreat-server/refs/heads/main/main/mrgreat-server/docker-compose_all.yml"
    check_and_download "/opt/mrgreat-server/data/.config.yaml" "https://ghfast.top/https://raw.githubusercontent.com/xinnan-tech/mrgreat-server/refs/heads/main/main/mrgreat-server/config_from_api.yaml"
fi

# MulaiDocker
(
echo "------------------------------------------------------------"
echo "sedang Docker..."
echo "Waktu, Silakan "
docker compose -f /opt/mrgreat-server/docker-compose_all.yml up -d

if [ $? -ne 0 ]; then
 whiptail --title "Kesalahan" --msgbox "DockerMulaiGagal, Silakan " 10 60
    exit 1
fi

echo "------------------------------------------------------------"
echo "sedang MulaiStatus..."
TIMEOUT=300
START_TIME=$(date +%s)
while true; do
    CURRENT_TIME=$(date +%s)
    if [ $((CURRENT_TIME - START_TIME)) -gt $TIMEOUT ]; then
 whiptail --title "Kesalahan" --msgbox "MulaiHabis waktu, Waktu" 10 60
        exit 1
    fi
    
    if docker logs mrgreat-server-web 2>&1 | grep -q "Started AdminApplication in"; then
        break
    fi
    sleep 1
done

 echo "MulaiBerhasil!sedang Konfigurasi..."
 echo "sedang Mulai..."
    docker compose -f /opt/mrgreat-server/docker-compose_all.yml up -d
 echo "Mulai!"
)

# Kunci APIKonfigurasi

# AmbilServerAlamat
PUBLIC_IP=$(hostname -I | awk '{print $1}')
whiptail --title "KonfigurasiServerKunci API" --msgbox "Silakan , , Konsol Web MrGreatDaftar: \n\nAlamat: http://127.0.0.1:8002/\nAlamat: http://$PUBLIC_IP:8002/ (ServerSilakan ServerPort 8000 8001 8002). \n\nDaftarPengguna, DaftarPenggunaPengguna. PenggunaPerangkatKonfigurasiAgen AI; , Pengguna, ParameterKonfigurasi. \n\nDaftarSilakan Enter" 18 70
SECRET_KEY=$(whiptail --title "KonfigurasiServerKunci API" --inputbox "Silakan MasukKonsol Web MrGreat\nAlamat: http://127.0.0.1:8002/\nAlamat: http://$PUBLIC_IP:8002/\n ParameterKamus → Parameter Parameter: server.secret (ServerKunci API) \nParameter\n\nSilakan Kunci API(Konfigurasi):" 15 60 3>&1 1>&2 2>&3)

if [ -n "$SECRET_KEY" ]; then
    python3 -c "
import sys, yaml; 
config_path = '/opt/mrgreat-server/data/.config.yaml'; 
with open(config_path, 'r') as f: 
    config = yaml.safe_load(f) or {}; 
config['manager-api'] = {'url': 'http://mrgreat-server-web:8002/mrgreat', 'secret': '$SECRET_KEY'}; 
with open(config_path, 'w') as f: 
    yaml.dump(config, f); 
"
    docker restart mrgreat-server
fi

# AmbilAlamat
LOCAL_IP=$(hostname -I | awk '{print $1}')

# BerkasAmbilws, 
whiptail --title "!" --msgbox "\
Alamat: \n\
Alamat: http://$LOCAL_IP:8002\n\
OTA Alamat: http://$LOCAL_IP:8002/mrgreat/ota/\n\
Alamat: http://$LOCAL_IP:8003/mcp/vision/explain\n\
WebSocket Alamat: ws://$LOCAL_IP:8000/mrgreat/v1/\n\
\n!!\nEnterKeluar..." 16 70
