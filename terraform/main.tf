terraform {
  required_version = ">= 1.5.0"

  required_providers {
    docker = {
      source = "kreuzwerker/docker"
      version = "~> 3.0"
    }
  }
}

provider "docker" {}

resource "docker_image" "mongodb" {
  name         = "mongo:8.0"
  keep_locally = true 
}

resource "docker_container" "mongodb" {
  name  = "tasknexus-terraform-mongodb"
  image = docker_image.mongodb.image_id 

  ports {
    internal = 27017
    external = 27018
  }

  restart = "unless-stopped"
}