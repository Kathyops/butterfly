cmake_minimum_required(VERSION 3.8)
project(butterfly_w)

find_package(ament_cmake REQUIRED)

# 重点：确保这行代码存在，把 launch 目录安装到 share/butterfly_w 下
install(DIRECTORY urdf meshes launch config
  DESTINATION share/${PROJECT_NAME}
)

ament_package()