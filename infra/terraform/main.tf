terraform {
  required_version = ">= 1.7"
  backend "s3" {
    bucket = "tidewell-tfstate"
    key    = "platform/prod.tfstate"
    region = "us-east-1"
  }
}

provider "aws" {
  region = var.region
}

module "vpc" {
  source     = "./modules/vpc"
  cidr_block = "10.42.0.0/16"
}

module "ledger_db" {
  source          = "./modules/rds"
  identifier      = "ledger-prod"
  instance_class  = "db.r6g.xlarge"
  master_username = "tidewell_admin"
  master_password = var.db_master_password
  subnet_ids      = module.vpc.private_subnet_ids
}
