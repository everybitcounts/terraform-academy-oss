variable "service" {
  type    = string
  default = "catalog"
}

module "database" {
  source  = "./modules/database"
  service = var.service
}

module "app" {
  source        = "./modules/app"
  service       = var.service
  database_name = module.database.name
}

output "connection" {
  value = module.app.connection
}
