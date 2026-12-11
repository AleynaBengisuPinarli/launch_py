cat << 'EOF' > ~/ros2_ws/src/launch_py/README.md
# İki Kaplumbağa ROS 2 Humble Launch ve YAML Parametre Çalışması

Bu çalışmada ROS 2 Humble üzerinde `launch_py` paketi aracılığıyla tek bir launch dosyasıyla iki ayrı isim alanında (`kt1` ve `kt2`) iki `turtlesim_node` ve iki hız kontrol düğümü (`daire_param_kt1`, `daire_param_kt2`) çalıştırılmış, isim alanı ve topic çakışmaları giderilmiş, bonus olarak hız parametreleri YAML dosyasından okunmuş ve düğüm-topic bağlantıları `rqt_graph` ile incelenmiştir.

## Sistem Mimarisi ve İsim Alanları

İki simülasyonun ve kontrol düğümünün birbirine karışmadan çalışması için `kt1` ve `kt2` isim alanları (`namespace`) kullanılmıştır:

* **`/kt1` İsim Alanı:**
  * Simülasyon düğümü: `/kt1/sim_kt1` (`turtlesim_node`)
  * Hız kontrol düğümü: `/kt1/daire_param_kt1` (`daire_param`)
  * Komut topic'i: `/kt1/turtle1/cmd_vel`
* **`/kt2` İsim Alanı:**
  * Simülasyon düğümü: `/kt2/sim_kt2` (`turtlesim_node`)
  * Hız kontrol düğümü: `/kt2/daire_param_kt2` (`daire_param`)
  * Komut topic'i: `/kt2/turtle1/cmd_vel`

## Yapılan İşlemler ve Çözümler

* **İki Kaplumbağanın Başlatılması:** `launch/iki_kaplumbaga.launch.py` dosyası ile `/kt1` ve `/kt2` isim alanlarında iki `turtlesim_node` ve iki hız kontrol düğümü tek komutla başlatıldı.
* **Topic ve İsim Alanı Düzenlemesi:** Hız komutlarının doğru kaplumbağalara (`/kt1/turtle1/cmd_vel` ve `/kt2/turtle1/cmd_vel`) iletilmesi için topic yolları ve isim alanları düzenlendi.
* **Derleme Sorununun Çözülmesi:** `--symlink-install` sırasında oluşan eski dosya ve sembolik bağlantı çakışmalarını gidermek için `build/launch_py` ve `install/launch_py` klasörleri temizlenip paket yeniden derlendi.
* **Bonus — YAML Parametre Okuma:** `config/kaplumbaga_param.yaml` dosyasında `daire_param_kt1` (`linear_x: 1.5`, `angular_z: 1.0`) ve `daire_param_kt2` (`linear_x: 2.5`, `angular_z: 1.5`) için `ros__parameters` tanımlandı; `iki_kaplumbaga.launch.py` içinde `get_package_share_directory('launch_py')` ile YAML yolu alınıp `ParameterValue(..., value_type=float)` kullanılarak düğümlere aktarıldı.
* **Düğüm-Topic Grafının İncelenmesi:** Sistem çalışırken `rqt_graph` açılarak düğümlerin ve `cmd_vel` bağlantılarının durumu incelendi.

### 1. Çalışan Simülasyon Görseli
Komut satırı argümanları (`hiz1`, `hiz2`) ile çalıştırma:
![iki_kaplumbaga](turtlesim.jpeg)

Bu görüntüde `ros2 launch launch_py iki_kaplumbaga.launch.py hiz1:=1.2 hiz2:=2.2` komutuyla başlatılan iki `turtlesim_node` penceresi ve iki `daire_param` hareket düğümü görülüyor; `/kt1` ve `/kt2` isim alanlarındaki kaplumbağalar kendi pencerelerinde dairesel yörünge çiziyor.

Bonus — YAML dosyası (`use_yaml:=true`) ile çalıştırma:
![yaml](kaplumbaga_param.yaml.jpeg)

Bu görüntüde `ros2 launch launch_py iki_kaplumbaga.launch.py use_yaml:=true` komutuyla çalıştırılan bonus YAML modu görülüyor; düğümler parametrelerini `config/iki_kaplumbaga.yaml` dosyasından okuyarak iki kaplumbağayı ayrı pencerelerde hareket ettiriyor.

`rqt_graph` düğüm ve topic bağlantı grafiği:
![rqt_graph](graph.jpeg)

Bu `rqt_graph` diyagramında `/kt1` ve `/kt2` isim alanlarının birbirinden izole olduğu açıkça görülüyor; `/kt1/daire_param_1` yalnızca `/kt1/turtle1/cmd_vel` üzerinden `/kt1/sim` düğümüne, `/kt2/daire_param_2` ise yalnızca `/kt2/turtle1/cmd_vel` üzerinden `/kt2/sim` düğümüne bağlanıyor ve isim alanları arasında çapraz bağlantı bulunmuyor.


## Derleme ve Çalıştırma Komutları

```bash
rm -rf ~/ros2_ws/build/launch_py ~/ros2_ws/install/launch_py
source /opt/ros/humble/setup.bash
cd ~/ros2_ws
colcon build --packages-select launch_py --symlink-install
source ~/ros2_ws/install/setup.bash
ros2 launch launch_py iki_kaplumbaga.launch.py
