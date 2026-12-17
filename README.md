# İki Kaplumbağa Launch Dosyası (`launch_py`)

Bu paket, `turtlesim_node` ve `daire_param` düğümlerini `kt1` ve `kt2` namespace'leri altında başlatarak iki kaplumbağayı farklı hızlarda hareket ettirir.

## Derleme
```bash
cd ~/ros2_ws
colcon build --packages-select launch_py
source install/setup.bash
```

## Çalıştırma
```bash
ros2 launch launch_py iki_kaplumbaga.launch.py hiz1:=1.5 hiz2:=2.5
```

## rqt_graph
![rqt_graph](rqt_graph.png)
