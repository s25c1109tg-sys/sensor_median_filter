# sensor_median_filter

センサーの値を受信し、直近の値の中央値を配信するROS 2パッケージです。
一時的に大きな値や小さな値が混ざったとき、その影響を抑えるために利用できます。

## 動作環境

- Ubuntu 24.04
- ROS 2 Jazzy
- Python 3

## ノード

`median_filter` はセンサー値を受信して中央値を計算するノードです。

## トピック

| トピック | メッセージ型 | 役割 |
| --- | --- | --- |
| `/sensor/raw` | `std_msgs/msg/Float64` | センサー値を受信する |
| `/sensor/filtered` | `std_msgs/msg/Float64` | 中央値を配信する |

## パラメータ

`window_size` は中央値の計算に使用する値の最大個数です。
初期値は `5` です。正の奇数を指定してください。

## 起動方法

ワークスペースでビルドしてから環境を読み込みます。

```sh
$ cd ~/sensor_filter_ws
$ colcon build --packages-select sensor_median_filter
$ source install/setup.bash
$ ros2 run sensor_median_filter median_filter
```

値の個数を変更する場合は、次のように起動します。

```sh
$ ros2 run sensor_median_filter median_filter --ros-args -p window_size:=3
```

## 動作確認

別の端末で出力を受信します。

```sh
$ source ~/sensor_filter_ws/install/setup.bash
$ ros2 topic echo /sensor/filtered std_msgs/msg/Float64
```

さらに別の端末から値を送ります。

```sh
$ source ~/sensor_filter_ws/install/setup.bash
$ ros2 topic pub --once /sensor/raw std_msgs/msg/Float64 "{data: 10.0}"
```

受信側に `data: 10.0` と表示されます。

## テスト

```sh
$ cd ~/sensor_filter_ws
$ source install/setup.bash
$ colcon test --packages-select sensor_median_filter
$ colcon test-result --verbose
```

## ライセンス

パッケージの独自コードはBSD-3-Clauseライセンスです。
詳細は `LICENSE` を参照してください。

ROS 2の生成したテストファイルにはApache-2.0の表示を残しています。
ライセンス文は `LICENSES/Apache-2.0.txt` にあります。

© 2026 Yuusyou Mihara
