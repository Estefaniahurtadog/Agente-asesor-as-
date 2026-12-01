provider "azurerm" {
  subscription_id = var.subscription_id
  features {}
}

provider "azurerm" {
  alias           = "sc-shaser-prod"
  subscription_id = var.subscription_sc_shaser_prod_obj.subscription_id
  features {}
}

provider "azapi" {
  alias           = "sc-shaser-prod"
  subscription_id = var.subscription_sc_shaser_prod_obj.subscription_id
}

terraform {
  required_version = ">= 0.14.0"
  #experiments      = [module_variable_optional_attrs]
  required_providers {
    azurerm = {
      source  = "hashicorp/azurerm"
      #version = ">=2.40.0"
      #version = ">=3.90.0"
      version = "~> 4.0"
    }
    azapi = {
      source  = "azure/azapi"
      version = "~> 1.0"
    }
  }
  backend "s3" {
    bucket = "devops-s3-tfstate-prod"
    region = "us-east-1"
    key                  = "ift-transunion/environment/prod/terraform.tfstate"
  }
}
