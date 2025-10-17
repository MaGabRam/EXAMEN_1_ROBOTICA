cmake_minimum_required(VERSION 3.8)
project(filtered_sensor)

# Opcional: flags de compilación si luego agregas C/C++
if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

# ==== Dependencias para generar mensajes ====
find_package(rosidl_default_generators REQUIRED)

# ==== Declarar los .msg que quieres generar ====
rosidl_generate_interfaces(${PROJECT_NAME}
  "msg/FilteredSensor.msg"
)

# ==== Exportar runtime de mensajes ====
ament_export_dependencies(rosidl_default_runtime)

ament_package()
