cmake_minimum_required(VERSION 3.8)
project(butterfly_w)

find_package(ament_cmake REQUIRED)

# 安装 URDF/meshes/launch/worlds 等文件
install(
  DIRECTORY urdf meshes launch worlds
  DESTINATION share/${PROJECT_NAME}
)

ament_package()