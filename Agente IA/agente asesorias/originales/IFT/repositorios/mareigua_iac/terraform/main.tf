#-------------------------------
# Client Config Data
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
# Data Subnet Storage Services - snet-ift-mar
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
# Key Vault Secret Creation
#---------------------------------------------------------
data "azurerm_key_vault" "key_vault" {
  name                = "${var.key_vault_obj.name}-${var.tags.environment}"
  resource_group_name = "${var.key_vault_obj.resource_group_name}-${var.tags.environment}"
}

#----------------------------------------------
# Api Management Backend Logic Creation *******
#----------------------------------------------
resource "azurerm_api_management_backend" "apim_backend_logic_mar" {
  provider            = azurerm.sc-shaser-prod
  name                = "${var.tags.name_app}-backend-${var.tags.environment}"
  resource_group_name = "${var.api_management_named_value_obj1.resource_group_name}-${var.tags.environment}"
  api_management_name = "${var.api_management_named_value_obj1.api_management_name}-${var.tags.environment}"
  protocol            = "http"
  resource_id         = "https://management.azure.com${azurerm_logic_app_workflow.logic_app_workflow.id}"
  url                 = "${azurerm_logic_app_workflow.logic_app_workflow.access_endpoint}/triggers"

  depends_on = [
    azurerm_logic_app_workflow.logic_app_workflow
  ]
}

#-------------------------------------------------
# Api Management apim_version_set_product Creation 
#-------------------------------------------------
resource "azurerm_api_management_api_version_set" "apim_version_set_product_mar" {
  provider            = azurerm.sc-shaser-prod
  name                = "${var.tags.name_app}-version-set-product-${var.tags.environment}"
  resource_group_name = "${var.api_management_named_value_obj1.resource_group_name}-${var.tags.environment}"
  api_management_name = "${var.api_management_named_value_obj1.api_management_name}-${var.tags.environment}"
  display_name        = "${var.tags.cost}-version-set-product-${var.tags.environment}"
  versioning_scheme   = "Segment"
}
#-------------------------------------
# Api Management apim_product Creation
#-------------------------------------
resource "azurerm_api_management_api" "apim_product_mar" {
  provider            = azurerm.sc-shaser-prod
  name                = "${var.tags.name_app}-api-product-${var.tags.environment}"
  resource_group_name = "${var.api_management_named_value_obj1.resource_group_name}-${var.tags.environment}"
  api_management_name = "${var.api_management_named_value_obj1.api_management_name}-${var.tags.environment}"
  revision            = "1"
  display_name        = "${var.tags.name_app}-api-product-${var.tags.environment}"
  path                = "credit-risk-models/mareigua"
  protocols = [
    "https",
  ]
  version               = "v1"
  version_set_id        = azurerm_api_management_api_version_set.apim_version_set_product_mar.id
  subscription_required = true
  subscription_key_parameter_names {
    header = "Ocp-Apim-Subscription-Key"
    query  = "subscription-key"
  }
  import {
    content_format = "openapi"
    content_value  = file("${path.module}/swagger/business_support_v1.5.2.yaml")
  }
}
#------------------------------------------------
# Api Management apim_policy_product Creation
#------------------------------------------------
resource "azurerm_api_management_api_policy" "apim_policy_product_mar" {
  provider            = azurerm.sc-shaser-prod
  api_name            = azurerm_api_management_api.apim_product_mar.name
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

    <include-fragment fragment-id="ift-pf-jwt-prod" />

  </inbound>
  <on-error>
  </on-error>
</policies>
XML
}
#-----------------------------------------------------------------------
# Api Management apim_operation_policy_product_get Creation
#-----------------------------------------------------------------------
resource "azurerm_api_management_api_operation_policy" "apim_operation_policy_product_get_mar" {
  provider            = azurerm.sc-shaser-prod
  api_name            = azurerm_api_management_api.apim_product_mar.name
  resource_group_name = "${var.api_management_named_value_obj1.resource_group_name}-${var.tags.environment}"
  api_management_name = "${var.api_management_named_value_obj1.api_management_name}-${var.tags.environment}"
  operation_id        = "financial-data-get"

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
                    "PersonInfo": {
                      "PersonName": {
                        "LastName": "{{body.person.lastName}}",
                        "FirstName": "{{body.person.firstName}}",
                        "MiddleName": "{{body.person.middleName}}",
                        "SecondLastName": "{{body.person.secondLastName}}"
                      },
                      "Gender": "{{body.person.gender}}",
                      "RangeAge": "{{body.person.rangeAge}}",
                      "SocialSecurityInfo": {
                        "EPSName": "{{body.person.EPSName}}",
                        "AFPName": "{{body.person.AFPName}}"
                      },
                      "GovIssueIdent": {
                        "GovIssueIdentType": "{{body.person.typeDocument}}",
                        "IdentSerialNum": "{{body.person.numberDocument}}"
                      }
                      },
                      "ContributionInfo": [
                        {% for contribution in body.person.contributions %}
                          {
                            "PersonName": {
                              "FullName": "{{contribution.fullName}}"
                            },
                            "GovIssueIdent": {
                              "GovIssueIdentType": "{{contribution.typeDocument}}",
                              "IdentSerialNum": "{{contribution.numberDocument}}"
                            },
                            "ContributionData": {
                              {% if contribution.typeContribution %}
                              "Code": "{{contribution.typeContribution}}"
                              {% endif %}
                            },
                            {% if contribution.socialProteccion %}
                            "SocialProteccion": "{{contribution.socialProteccion}}",
                            {% endif %}
                            "IntegralSalary": "{{contribution.integralSalary}}",
                            "NewEntryFlag": "{{contribution.newEntryFlag}}",
                            "RetirementEntryFlag": "{{contribution.retirementEntryFlag}}",
                            "TemporarySalaryVariationFlag": "{{contribution.temporarySalaryVariationFlag}}",
                            "PermanentSalaryVariationFlag": "{{contribution.permanentSalaryVariationFlag}}",
                            "UnpaidLeaveFlag": "{{contribution.unpaidLeaveFlag}}",
                            "RiskLevel": "{{contribution.riskLevel}}",
                            "DaySinceExpiration": "{{contribution.daySinceExpiration}}",
                            {% if contribution.min %}
                            "Min": "{{contribution.min}}",
                            {% endif %}
                            {% if contribution.max %}
                            "Max": "{{contribution.max}}",
                            {% endif %}
                            "ContributionPeriods": [
                              {% for contributionPeriod in contribution.contributionPeriods %}
                                {
                                  {% if contributionPeriod.expYear %}
                                  "ExpYear": "{{contributionPeriod.expYear}}",
                                  {% endif %}
                                  {% if contributionPeriod.expMonth %}
                                  "ExpMonth": "{{contributionPeriod.expMonth}}",
                                  {% endif %}
                                  "CurAmt": {
                                    {% if contributionPeriod.curAmt %}
                                    "Amt": "{{contributionPeriod.curAmt}}"
                                    {% endif %}
                                  },
                                  "PaymentInd": "{{contributionPeriod.paymentInd}}"
                                }{% if forloop.last == false %},{% endif %}
                              {% endfor %}
                            ],
                            "AverageCurAmt": {
                              {% if contribution.averageCurAmt %}
                              "Amt": "{{contribution.averageCurAmt}}"
                              {% endif %}
                            },
                            "MediamCurAmt": {
                              {% if contribution.mediamCurAmt %}
                              "Amt": "{{contribution.mediamCurAmt}}"
                              {% endif %}
                            }
                          }{% if forloop.last == false %},{% endif %}
                        {% endfor %}
                      ],
                      "GeneralSummaryInfo": {
                        "AverageCurAmt": {
                          {% if body.person.generalSummary.averageCurAmt %}
                          "Amt": "{{body.person.generalSummary.averageCurAmt}}"
                          {% endif %}
                        },
                        "MediamCurAmt": {
                          {% if body.person.generalSummary.mediamCurAmt %}
                          "Amt": "{{body.person.generalSummary.mediamCurAmt}}"
                          {% endif %}
                        },
                        "StandardDeviation": "{{body.person.generalSummary.standardDeviation}}",
                        "Min": "{{body.person.generalSummary.min}}",
                        "Max": "{{body.person.generalSummary.max}}",
                        "Slope": "{{body.person.generalSummary.slope}}",
                        "Tendency": "{{body.person.generalSummary.tendency}}",
                        "MonthCount": "{{body.person.generalSummary.monthCount}}",
                        "ContributorsCount": "{{body.person.generalSummary.contributorsCount}}",
                        "OverallPercentile": "{{body.person.generalSummary.overallPercentile}}",
                        "AverageVariable": "{{body.person.generalSummary.averageVariable}}"
                      },
                      "ScoreInfo": {
                        "UndeploymentScore": "{{body.person.score.undeploymentScore}}",
                        "Min": "{{body.person.score.min}}",
                        "Average": "{{body.person.score.average}}",
                        "Max": "{{body.person.score.max}}"
                      }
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
# Api Management apim_product_product creation
#-------------------------------------------------------
resource "azurerm_api_management_product" "apim_product_product_mar" {
  provider              = azurerm.sc-shaser-prod
  product_id            = "${var.tags.name_app}-product-${var.tags.environment}"
  resource_group_name   = "${var.api_management_named_value_obj1.resource_group_name}-${var.tags.environment}"
  api_management_name   = "${var.api_management_named_value_obj1.api_management_name}-${var.tags.environment}"
  display_name          = "API - Consulta Information Mareigua"
  description           = "API REST - Consulta Información Buru Mareigua"
  subscription_required = true
  approval_required     = true
  published             = true
  subscriptions_limit   = 2
  
}
#-----------------------------------------------------------
# Api Management apim_product_api_product creation
#-----------------------------------------------------------
resource "azurerm_api_management_product_api" "apim_product_api_product_mar" {
  provider            = azurerm.sc-shaser-prod
  api_name            = azurerm_api_management_api.apim_product_mar.name
  product_id          = azurerm_api_management_product.apim_product_product_mar.product_id
  resource_group_name = "${var.api_management_named_value_obj1.resource_group_name}-${var.tags.environment}"
  api_management_name = "${var.api_management_named_value_obj1.api_management_name}-${var.tags.environment}"

  depends_on = [
    azurerm_api_management_product.apim_product_product_mar
  ]
}
#---------------------------------------------------------------
# Api Management apim_product_policy_product creation
#---------------------------------------------------------------
resource "azurerm_api_management_product_policy" "apim_product_policy_product_mar" {
  provider            = azurerm.sc-shaser-prod
  product_id          = azurerm_api_management_product.apim_product_product_mar.product_id
  resource_group_name = "${var.api_management_named_value_obj1.resource_group_name}-${var.tags.environment}"
  api_management_name = "${var.api_management_named_value_obj1.api_management_name}-${var.tags.environment}"
  xml_content         = file("${path.module}/policies/api_product_product_policy.xml")
}

#------------------------------------------------
# Resource Group Inquieres - Private Link EndPoint
#------------------------------------------------
data "azurerm_resource_group" "resource_group_vnet" {
  name = "${var.subnet_vnet_ift_obj.resource_group_name}-${var.tags.environment}"
}
#--------------------------------------------------
# virtual Network Inquieres - Private Link EndPoint
#--------------------------------------------------
data "azurerm_virtual_network" "virtual_network_vnet" {
  name                = "${var.subnet_vnet_ift_obj.virtual_network_name}-${var.tags.environment}"
  resource_group_name = data.azurerm_resource_group.resource_group_vnet.name
}
#--------------------------------------------------
# Subnet Inquieres - Private Link EndPoint
#--------------------------------------------------
data "azurerm_subnet" "subnet_vnet" {
  name                 = "${var.subnet_vnet_ift_obj.subnet_name}-${var.tags.environment}"
  virtual_network_name = data.azurerm_virtual_network.virtual_network_vnet.name
  resource_group_name  = data.azurerm_resource_group.resource_group_vnet.name
}
#--------------------------------------------
# Private Link EndPoint to Azure Blob Storage
#--------------------------------------------
resource "azurerm_private_endpoint" "endpoint" {
  name                = "${var.tags.name_app}-endpoint-st-files-${var.tags.environment}"
  location            = data.azurerm_resource_group.resource_group_vnet.location
  resource_group_name = data.azurerm_resource_group.resource_group_vnet.name
  subnet_id           = data.azurerm_subnet.subnet_vnet.id

  private_service_connection {
    name                           = "${var.tags.name_app}-privateserviceconnection-st-files-${var.tags.environment}"
    private_connection_resource_id = module.storage_account_file.storage_account_id
    subresource_names              = ["blob"]
    is_manual_connection           = false
  }
  tags = {
    environment          = var.tags.environment
    app                  = var.tags.name_app
    organizational_units = var.tags.organizational_units
    business_area        = var.tags.business_area
    business_domain      = var.tags.business_domain
    service_domains      = var.tags.service_domain
    cost                 = var.tags.cost
    name_service         = "private_endpoint"
  }
}