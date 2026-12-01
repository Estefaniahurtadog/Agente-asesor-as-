#-------------------------------
# Client Config Creation
#-------------------------------
data "azurerm_client_config" "client_config" {
}
#-------------------------------
# Resource Group Creation
#-------------------------------
resource "azurerm_resource_group" "rg" {
  name     = "${var.tags.name_app}-rg-${var.tags.environment}"
  location = var.resource_group_location
  tags     = var.tags
}
#---------------------------------------------------------
# Data Resource group - network-busup-ift-rg
#---------------------------------------------------------
data "azurerm_resource_group" "resourceg_network_busup_ift" {
  name = "${var.resourceg_network_busup_ift}-${var.tags.environment}"
}
#---------------------------------------------------------
# Data Vnet Storage Services - vnet-busup-ift-storage
#---------------------------------------------------------
data "azurerm_virtual_network" "vnet_storage_services" {
  name                = "${var.vnet_storage_services_name}-${var.tags.environment}"
  resource_group_name = data.azurerm_resource_group.resourceg_network_busup_ift.name
}
#----------------------------------------------------------------
# Data Subnet Storage Services - snet-ift-soi
#----------------------------------------------------------------
data "azurerm_subnet" "subnet_storage_services" {
  name                 = "${var.subnet_storage_services_name}-${var.tags.environment}"
  virtual_network_name = "${var.vnet_storage_services_name}-${var.tags.environment}"
  resource_group_name  = data.azurerm_resource_group.resourceg_network_busup_ift.name
}
#---------------------------------------------------------
# Data Vnet Databricks - vnet-busup-ift-databricks
#---------------------------------------------------------
data "azurerm_virtual_network" "vnet_databricks" {
  name                = "${var.vnet_databricks_name}-${var.tags.environment}"
  resource_group_name = data.azurerm_resource_group.resourceg_network_busup_ift.name
}
#----------------------------------------------------------------
# Data Subnet privada Databricks
#----------------------------------------------------------------
data "azurerm_subnet" "subnet_databricks_priv" {
  name                 = "${var.subnet_databricks_priv_name}${var.tags.environment}"
  virtual_network_name = "${var.vnet_databricks_name}-${var.tags.environment}"
  resource_group_name  = data.azurerm_resource_group.resourceg_network_busup_ift.name
}
#----------------------------------------------------------------
# Data Subnet publica Databricks
#----------------------------------------------------------------
data "azurerm_subnet" "subnet_databricks_pub" {
  name                 = "${var.subnet_databricks_pub_name}${var.tags.environment}"
  virtual_network_name = "${var.vnet_databricks_name}-${var.tags.environment}"
  resource_group_name  = data.azurerm_resource_group.resourceg_network_busup_ift.name
}
#---------------------------------------------------------
# Key Vault Creation
#---------------------------------------------------------
data "azurerm_key_vault" "key_vault" {
  name                = "${var.key_vault_obj.name}-${var.tags.environment}"
  resource_group_name = "${var.key_vault_obj.resource_group_name}-${var.tags.environment}"
}
#----------------------------------------------
# Api Management Backend Logic Creation *******
#----------------------------------------------
resource "azurerm_api_management_backend" "apim_soi_backend_logic" {
  provider            = azurerm.sc-shaser-prod
  name                = "${var.tags.name_app}-backend-${var.tags.environment}"
  resource_group_name = "${var.api_management_named_value_obj1.resource_group_name}-${var.tags.environment}"
  api_management_name = "${var.api_management_named_value_obj1.api_management_name}-${var.tags.environment}"
  protocol            = "http"
  resource_id         = "https://management.azure.com${azurerm_logic_app_workflow.logic_app_workflow.id}"
  url                 = "${azurerm_logic_app_workflow.logic_app_workflow.access_endpoint}/triggers"
}

#-------------------------------------------------
# Api Management apim_version_set_product Creation 
#-------------------------------------------------
resource "azurerm_api_management_api_version_set" "apim_customer_ssec_version_set_product" {
  provider            = azurerm.sc-shaser-prod
  name                = "customer-social-security-soi-version-set"
  resource_group_name = "${var.api_management_named_value_obj1.resource_group_name}-${var.tags.environment}"
  api_management_name = "${var.api_management_named_value_obj1.api_management_name}-${var.tags.environment}"
  display_name        = "customer-social-security-soi-version-set"
  versioning_scheme   = "Segment"
}
#-------------------------------------
# Api Management apim_product Creation
#-------------------------------------
resource "azurerm_api_management_api" "apim_customer_ssec_product" {
  provider            = azurerm.sc-shaser-prod
  name                = "customer-social-security-soi"
  resource_group_name = "${var.api_management_named_value_obj1.resource_group_name}-${var.tags.environment}"
  api_management_name = "${var.api_management_named_value_obj1.api_management_name}-${var.tags.environment}"
  revision            = "1"
  display_name        = "customer-social-security-soi"
  path                = "customer/social-security-soi"
  protocols = [
    "https",
  ]

  version               = "v1"
  version_set_id        = azurerm_api_management_api_version_set.apim_customer_ssec_version_set_product.id
  subscription_required = true
  subscription_key_parameter_names {
    header = "Ocp-Apim-Subscription-Key"
    query  = "subscription-key"
  }
  import {
    content_format = "openapi"
    content_value  = file("${path.module}/swagger/business_support_v1.5.3.yaml")
  }
}
#------------------------------------------------
# Api Management apim_api_policy_product Creation
#------------------------------------------------
resource "azurerm_api_management_api_policy" "apim_policy_product" {
  provider            = azurerm.sc-shaser-prod
  api_name            = azurerm_api_management_api.apim_customer_ssec_product.name
  resource_group_name = "${var.api_management_named_value_obj1.resource_group_name}-${var.tags.environment}"
  api_management_name = "${var.api_management_named_value_obj1.api_management_name}-${var.tags.environment}"

  xml_content = <<XML
<policies>
  <inbound>

    <choose>
      <when condition="@(context.Request.Headers.GetValueOrDefault("Authorization", "") == "")">
          <return-response>
              <set-status code="400" reason="@(context.Variables.GetValueOrDefault<string>("Message"))" />
              <set-header name="Content-Type" exists-action="override">
                  <value>application/json</value>
              </set-header>
              <set-body template="liquid">
              {
                  "MsgRsHdr": {
                      "Status": {
                      "StatusCode": 5,
                      "ServerStatusCode": "400",
                      "Severity": "Error",
                      "StatusDesc": "Datos Incompletos",
                      "AdditionalStatus": {
                          "StatusCode": 5,
                          "ServerStatusCode": "400",
                          "Severity": "Error",
                          "StatusDesc": "Authorization requerido"
                      }
                      }
                  }
              }
              </set-body>
          </return-response>
      </when>
    </choose>
    
    <include-fragment fragment-id="ift-pf-jwt-${var.tags.environment}" />

  </inbound>
  <on-error>
  </on-error>
</policies>
XML
}
#-----------------------------------------------------------------------
# Api Management api_management_api_operation_policy_social_get Creation
#-----------------------------------------------------------------------
resource "azurerm_api_management_api_operation_policy" "apim_operation_policy_social_get" {
  provider            = azurerm.sc-shaser-prod
  api_name            = azurerm_api_management_api.apim_customer_ssec_product.name
  resource_group_name = "${var.api_management_named_value_obj1.resource_group_name}-${var.tags.environment}"
  api_management_name = "${var.api_management_named_value_obj1.api_management_name}-${var.tags.environment}"
  operation_id        = "retrieve"

  xml_content = <<XML
  <policies>
    <inbound>
        <base />
        <choose>
            <when condition="@(context.Request.Headers.GetValueOrDefault("X-IdentSerialNum", "") == "")">
                <return-response>
                    <set-status code="400" reason="@(context.Variables.GetValueOrDefault<string>("Message"))" />
                    <set-header name="Content-Type" exists-action="override">
                        <value>application/json</value>
                    </set-header>
                    <set-body template="liquid">
                    {
                        "MsgRsHdr": {
                            "Status": {
                            "StatusCode": 5,
                            "ServerStatusCode": "400",
                            "Severity": "Error",
                            "StatusDesc": "Datos Incompletos",
                            "AdditionalStatus": {
                                "StatusCode": 5,
                                "ServerStatusCode": "400",
                                "Severity": "Error",
                                "StatusDesc": "Número de identificación origen requerido"
                            }
                            }
                        }
                    }
                    </set-body>
                </return-response>
            </when>
        </choose>

        <check-header name="X-GovIssueIdentType" failed-check-httpcode="400" failed-check-error-message="Tipo de documento inválido" ignore-case="true">
            <value>CC</value>
            <value>CE</value>
            <value>LC</value>
            <value>NI</value>
            <value>OT</value>
            <value>PA</value>
            <value>RC</value>
            <value>TI</value>
        </check-header>

        <set-header name="Content-Type" exists-action="override">
            <value>application/json</value>
        </set-header>
        
        <set-body template="liquid">
        {
            "govIssueIdentType":"{{context.Request.Headers["X-GovIssueIdentType"]}}",
            "identSerialNum":"{{context.Request.Headers["X-IdentSerialNum"]}}",
            "expDt":"{{context.Request.Headers["X-NextDt"]}}",
            "periods":"{{context.Request.Headers["X-Periods"]}}",
            "queryType":"{{context.Request.Url.Query["RequestType"]}}"
        }
        </set-body>

        <set-header name="X-GovIssueIdentType" exists-action="delete" />
        <set-header name="X-IdentSerialNum" exists-action="delete" />
        <set-header name="X-IPAddr" exists-action="delete" />
        <set-header name="X-NextDt" exists-action="delete" />
        <set-header name="X-CustLoginId" exists-action="delete" />
        <set-header name="X-Name" exists-action="delete" />

        <set-query-parameter name="RequestType" exists-action="delete" />

        <authentication-managed-identity resource="${var.application_id}" output-token-variable-name="msi-access-token" ignore-error="false" />
        <set-header name="Authorization" exists-action="override">
            <value>@("Bearer " + (string)context.Variables["msi-access-token"])</value>
        </set-header>

        <set-method id="apim-${var.tags.name_app}-backend-${var.tags.environment}">POST</set-method> 
        <rewrite-uri id="apim-${var.tags.name_app}-backend-${var.tags.environment}" template="/${var.tags.name_app}-trigger_http_request/paths/invoke/?api-version=2016-06-01&amp;sp=/triggers/${var.tags.name_app}-trigger_http_request/run" />
        <set-backend-service id="apim-${var.tags.name_app}-backend-${var.tags.environment}" backend-id="${var.tags.name_app}-backend-${var.tags.environment}" />
    </inbound>
    <backend>
        <base />
    </backend>
    <outbound>
        <base />
        <set-header name="X-RqUID" exists-action="override">
            <value>@{return Guid.NewGuid().ToString();}</value>
        </set-header>
        <set-header name="Content-Type" exists-action="override">
            <value>application/json</value>
        </set-header>
        <choose>
          <when condition="@(context.Response.StatusCode == 200)">
              <set-body template="liquid">
                {
                  {%- if body.queryType -%}
                  "QueryType": "{{body.queryType}}",
                  {%- endif -%}
                  {%- if body.queryDate -%}
                  "QueryDate": "{{body.queryDate}}",
                  {%- endif -%}
                  "FinancialData": [
                  {% for financialInfo in body.person %}
                  {
                    "PersonInfo": {
                      "PersonName": {
                        "LastName": "{{financialInfo.lastName}}",
                        "FirstName": "{{financialInfo.firstName}}",
                        "MiddleName": "{{financialInfo.middleName}}",
                        "SecondLastName": "{{financialInfo.secondLastName}}",
                        "ContactInfo": {
                          "PostAddr": {
                              "StateProv": "{{financialInfo.stateDesc}}",
                              "City": "{{financialInfo.cityDesc}}"
                          }
                        
                        }
                      },
                      "GovIssueIdent": {
                        "GovIssueIdentType": "{{financialInfo.typeDocument}}",
                        "IdentSerialNum": "{{financialInfo.numberDocument}}"
                      }
                    },
                    "OrgInfo": {
                      "Name": "{{financialInfo.contributor.fullName}}"
                    },
                    "OrgID": {
                        "OrgIdType": "{{financialInfo.contributor.typeDocument}}",
                        "OrgIdNum": "{{financialInfo.contributor.numberDocument}}"
                    },
                    "BusinessActivity": {
                      "BusinessType": "{{financialInfo.contributor.businessType}}",
                      "Desc": "{{financialInfo.contributor.businessActivity}}",
                      "Code": "{{financialInfo.contributor.codeClass}}",
                      "value": "{{financialInfo.contributor.class}}",
                      "CodeTypeEmployer": "{{financialInfo.contributor.codeType}}",
                      "DescTypeEmployer": "{{financialInfo.contributor.type}}"
                    },
                    "ContributionInfo": {
                      "EstablishDt": "{{financialInfo.contributor.establishDt}}",
                      "PaymentDt":  "{{financialInfo.contributor.paymentDt}}",
                      "CurAmt": {
                        "Amt": "{{financialInfo.contributor.salaryAmt}}",
                        "Type": "{{financialInfo.contributor.salaryType}}"
                      },
                      "CodeTypeContributor": "{{financialInfo.contributor.codeTypeContributor}}",
                      "DescTypeContributor": "{{financialInfo.contributor.descTypeContributor}}",
                      "DescTypeTemplate": "{{financialInfo.contributor.descTypeTemplate}}",
                      "CodeLifeEvents": "{{financialInfo.contributor.codeLifeEvents}}",
                      "DescLifeEvents": "{{financialInfo.contributor.descLifeEvents}}",
                      "BasePensionContribution": "{{financialInfo.contributor.basePensionContribution}}",
                      "PensionDays": "{{financialInfo.contributor.pensionDays}}",
                      "BaseHealthContribution": "{{financialInfo.contributor.baseHealthContribution}}",
                      "HealthDays": "{{financialInfo.contributor.healthDays}}",
                      "BaseSubsidyContribution": "{{financialInfo.contributor.baseSubsidyContribution}}",
                      "SubsidyContributionDays": "{{financialInfo.contributor.subsidyContributionDays}}",
                      "BaseRisksContribution": "{{financialInfo.contributor.baseRisksContribution}}",
                      "RisksContributionDays": "{{financialInfo.contributor.risksContributionDays}}"
                    }
                  }
                  {% if forloop.last == false %},{% endif %}
                  {% endfor %}
                  ]
                }
              </set-body>
            </when>
            <when condition="@(context.Response.StatusCode == 400)">
                <set-body template="liquid">
              {
                "MsgRsHdr": {
                  "Status": {
                    "StatusCode": 7,
                    "ServerStatusCode": "{{context.Response.StatusCode}}",
                    "Severity": "Error",
                    "StatusDesc": "Error en el servidor",
                    "AdditionalStatus": {
                      "StatusCode": 7,
                      "ServerStatusCode": "{{context.Response.StatusCode}}",
                      "Severity": "Error",
                      "StatusDesc": "Se ha presentado inconvenientes en el servicio"
                    }
                  }
                }
              }
              </set-body>
            </when>
      </choose>
    </outbound>
    <on-error>
        <base />
    </on-error>
  </policies>
XML
}
#-------------------------------------------------------
# Api Management api_management_product_product creation
#-------------------------------------------------------
resource "azurerm_api_management_product" "apim_soi_product_product" {
  provider              = azurerm.sc-shaser-prod
  product_id            = "${var.tags.name_app}-product-${var.tags.environment}"
  resource_group_name = "${var.api_management_named_value_obj1.resource_group_name}-${var.tags.environment}"
  api_management_name = "${var.api_management_named_value_obj1.api_management_name}-${var.tags.environment}"
  display_name          = "API - Consulta Informacion SOI"
  description           = "API REST - Consulta de seguridad social al Buro SOI"
  subscription_required = true
  approval_required     = true
  published             = true
  subscriptions_limit   = 2

  depends_on = [
    azurerm_api_management_api_operation_policy.apim_operation_policy_social_get
  ]
}
#-----------------------------------------------------------
# Api Management api_management_product_api_product creation
#-----------------------------------------------------------
resource "azurerm_api_management_product_api" "apim_soi_product_api_product" {
  provider            = azurerm.sc-shaser-prod
  api_name            = azurerm_api_management_api.apim_customer_ssec_product.name
  product_id          = azurerm_api_management_product.apim_soi_product_product.product_id
  resource_group_name = "${var.api_management_named_value_obj1.resource_group_name}-${var.tags.environment}"
  api_management_name = "${var.api_management_named_value_obj1.api_management_name}-${var.tags.environment}"

  depends_on = [
    azurerm_api_management_product.apim_soi_product_product
  ]
}
#---------------------------------------------------------------
# Api Management api_management_product_policy_product creation
#---------------------------------------------------------------
resource "azurerm_api_management_product_policy" "apim_soi_product_policy_product" {
  provider            = azurerm.sc-shaser-prod
  product_id          = azurerm_api_management_product.apim_soi_product_product.product_id
  resource_group_name = "${var.api_management_named_value_obj1.resource_group_name}-${var.tags.environment}"
  api_management_name = "${var.api_management_named_value_obj1.api_management_name}-${var.tags.environment}"
  xml_content         = file("${path.module}/policies/api_product_policy.xml")
}