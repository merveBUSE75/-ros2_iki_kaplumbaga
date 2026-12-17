ROS 2 - İki Kaplumbağa Projesi
Projenin Amacı

ROS 2 kullanarak iki farklı turtlesim kaplumbağasını aynı anda, farklı hızlarda dairesel hareket ettirmek.

Kullanılan Teknolojiler
Ubuntu
ROS 2
Python
Turtlesim
Launch Files
YAML Parameters
Proje Özellikleri
İki farklı namespace kullanılmıştır: kt1 ve kt2.
Her kaplumbağa ayrı node tarafından kontrol edilmektedir.
Hız parametreleri YAML dosyasından alınmaktadır.
İki kaplumbağa farklı hızlarda dairesel hareket etmektedir.
Çalıştırma
bash
cd ~/ros2_ws
colcon build --packages-select launch_py --symlink-install
source install/setup.bash
ros2 launch launch_py iki_kaplumbaga.launch.py

Ekran Görüntüleri
İki Kaplumbağa

!İki Kaplumbağa

RQT Graph

!RQT Graph
