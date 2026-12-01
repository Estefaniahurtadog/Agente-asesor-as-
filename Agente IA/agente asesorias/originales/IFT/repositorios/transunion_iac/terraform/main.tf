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
#--------------------------------------------------
#   Get Existing Resource Group APIM sc shaser prod
#--------------------------------------------------
data "azurerm_resource_group" "apim_rg" {
  provider = azurerm.sc-shaser-prod
  name     = "${var.api_management_named_value_obj1.resource_group_name}-${var.tags.environment}"
}
#----------------------------------
#   Get  Existing APIM shaser prod 
#----------------------------------
data "azurerm_api_management" "apim" {
  provider            = azurerm.sc-shaser-prod
  name                = "${var.api_management_named_value_obj1.api_management_name}-${var.tags.environment}"
  resource_group_name = data.azurerm_resource_group.apim_rg.name
}
#---------------------------------------------------------
# Data Resource group - network-busup-ift-rg
#---------------------------------------------------------
data "azurerm_resource_group" "resourceg_network_busup_ift" {
  name = "${var.resourceg_network_busup_ift}-${var.tags.environment}"
}
#---------------------------------------------------------
# Data Vnet IFT - vnet-busup-ift
#---------------------------------------------------------
data "azurerm_virtual_network" "vnet_busup_ift" {
  name                = "${var.vnet_busup_ift_name}-${var.tags.environment}"
  resource_group_name = data.azurerm_resource_group.resourceg_network_busup_ift.name
}
#----------------------------------------------------------------
# Data Subnet IFT - snet-busup-endpoint-ift
#----------------------------------------------------------------
data "azurerm_subnet" "subnet_busup_ift" {
  name                 = "${var.subnet_busup_ift_name}-${var.tags.environment}"
  virtual_network_name = "${var.vnet_busup_ift_name}-${var.tags.environment}"
  resource_group_name  = data.azurerm_resource_group.resourceg_network_busup_ift.name
}
#---------------------------------------------------------
# Data Vnet Storage Services - vnet-busup-ift-storage
#---------------------------------------------------------
data "azurerm_virtual_network" "vnet_storage_services" {
  name                = "${var.vnet_storage_services_name}-${var.tags.environment}"
  resource_group_name = data.azurerm_resource_group.resourceg_network_busup_ift.name
}
#----------------------------------------------------------------
#Data Subnet Storage Services - snet-ift-tra
#----------------------------------------------------------------
data "azurerm_subnet" "subnet_storage_services" {
  name                 = "${var.subnet_storage_services_name}-${var.tags.environment}"
  virtual_network_name = "${var.vnet_storage_services_name}-${var.tags.environment}"
  resource_group_name  = data.azurerm_resource_group.resourceg_network_busup_ift.name
}
#----------------------------------------------------------------
# Data Subnet Storage Services - snet-ift-synapse
#----------------------------------------------------------------
data "azurerm_subnet" "subnet_snpw" {
  name                 = "${var.subnet_snpw_name}-${var.tags.environment}"
  virtual_network_name = "${var.vnet_storage_services_name}-${var.tags.environment}"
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
resource "azurerm_api_management_backend" "apim_backend_logic_tu" {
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
resource "azurerm_api_management_api_version_set" "apim_version_set_product_tu" {
  provider            = azurerm.sc-shaser-prod
  name                = "customers-score-transunion-version-set"
  resource_group_name = "${var.api_management_named_value_obj1.resource_group_name}-${var.tags.environment}"
  api_management_name = "${var.api_management_named_value_obj1.api_management_name}-${var.tags.environment}"
  display_name        = "customers-score-transunion-version-set"
  versioning_scheme   = "Segment"
}
#-------------------------------------
# Api Management apim_product Creation
#-------------------------------------
resource "azurerm_api_management_api" "apim_product_tu" {
  provider            = azurerm.sc-shaser-prod
  name                = "customers-score-transunion"
  resource_group_name = "${var.api_management_named_value_obj1.resource_group_name}-${var.tags.environment}"
  api_management_name = "${var.api_management_named_value_obj1.api_management_name}-${var.tags.environment}"
  revision            = "1"
  display_name        = "customers-score-transunion"
  path                = "customers/score-transunion"
  protocols = [
    "https",
  ]
  version               = "v1"
  version_set_id        = azurerm_api_management_api_version_set.apim_version_set_product_tu.id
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
# Api Management apim_policy_product Creation
#------------------------------------------------
resource "azurerm_api_management_api_policy" "apim_policy_product_tu" {
  provider            = azurerm.sc-shaser-prod
  api_name            = azurerm_api_management_api.apim_product_tu.name
  resource_group_name = "${var.api_management_named_value_obj1.resource_group_name}-${var.tags.environment}"
  api_management_name = "${var.api_management_named_value_obj1.api_management_name}-${var.tags.environment}"

  xml_content = <<XML
<policies>
	<inbound>
		<!--<ip-filter action="allow">
    	 <address>52.21.44.182</address>
    	 <address>54.221.27.233</address>
		 <address>54.161.122.195</address>
		</ip-filter>-->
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

		<include-fragment fragment-id="${azapi_resource.apim_policy_fragment_jwt.name}" />

	</inbound>
	<on-error>
	</on-error>
</policies>
XML
}
#-----------------------------------------------------------------------
# Api Management apim_operation_policy_product_get Creation
#-----------------------------------------------------------------------
resource "azurerm_api_management_api_operation_policy" "apim_operation_policy_product_get_tu" {
  provider            = azurerm.sc-shaser-prod
  api_name            = azurerm_api_management_api.apim_product_tu.name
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
						<value>NT</value>
						<value>CE</value>
						<value>TI</value>
						<value>PS</value>
						<value>SE</value>
						<value>SEG</value>
						<value>ESN</value>
						<value>FID</value>
						<value>RC</value>
						<value>CD</value>
						<value>PAT</value>
				</check-header>
				<set-header name="Content-Type" exists-action="override">
						<value>application/json</value>
				</set-header>
				
				<set-body template="liquid">
				{
				"govIssueIdentType":"{{context.Request.Headers["X-GovIssueIdentType"]}}",
				"identSerialNum":"{{context.Request.Headers["X-IdentSerialNum"]}}",
				"expDt":"{{context.Request.Headers["X-NextDt"]}}",
				"queryType":"{{context.Request.Url.Query["RequestType"]}}",
            	"policyID":"{{context.Request.Url.Query["PolicyID"]}}",
            	"startDate":"{{context.Request.Url.Query["StartDate"]}}",
            	"endDate":"{{context.Request.Url.Query["EndDate"]}}"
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
				<include-fragment fragment-id="${azapi_resource.apim_policy_fragment_secure_headers.name}" />
				<choose>
					<when condition="@(context.Response.StatusCode == 200)">
					<set-body template="liquid">
					{%- if body.exception.code == 0 -%}
					{
					{%- if body.queryType -%}
					 "QueryType": "{{body.queryType}}",
					 {%- endif -%}
					 {%- if body.queryDate -%}
					 "QueryDate": "{{body.queryDate}}",
					 {%- endif -%}	
					 "PersonInfo": {
							"PersonName": {
							"FullName": "{{body.person.fullName | Replace: '"', '\"' }}"
								},
                      "RangeAge": "{{body.person.rangeAge}}",
							"GovIssueIdent": {
								"GovIssueIdentType": "{{body.person.govIssueIdent.govIssueIdentType}}",
								"IdentSerialNum": "{{body.person.govIssueIdent.identSerialNum}}",
                       			"StateProvCode": "{{body.person.govIssueIdent.stateProvCode}}",
								"CityCode": "{{body.person.govIssueIdent.cityCode}}",
								"CityDesc": "{{body.person.govIssueIdent.cityDesc}}",
								"ExpDate": "{{body.person.govIssueIdent.expDate}}",
								"IdStatus": "{{body.person.govIssueIdent.idStatus}}"
								}
					 },
                    "BusinessActivity": {
                      "BusinessType": "{{body.person.partysAcctRelRec.businessType}}",
                      "Desc": "{{body.person.partysAcctRelRec.businessActivity}}"
                    },
                    "OrgInfo":{
                      "LegalName": "{{body.person.partysAcctRelRec.fullName}}"
                    },
					"RequestInfo": {
                      "RequestDate": "{{body.person.partysAcctRelRec.requestDate}}",
                      "RequestTime": "{{body.person.partysAcctRelRec.requestTime}}",
                      "RequestStatus": "{{body.person.partysAcctRelRec.requestStatus}}"
                    },
                    "PolicyPeriods": [
					{%- for period in body.person.partysAcctRelRec.periods -%}
                    {
                      "PolicyDate": "{{period.periodDt}}",
                      "Variables": [
                      {%- for variable in period.variables -%}
                      {
                        "VarCode": "{{variable.variableId}}",
                        "VarDesc": "{{variable.variableName}}",
                        "VarValue": "{{variable.variableValue}}"
                      }{%- if forloop.last == false -%},{%- endif -%}
	   				   {%- endfor -%}
                      ]
                      }{%- if forloop.last == false -%},{%- endif -%}
					  {%- endfor -%}
				     ]
					}
					{% else %}
					{
						"exception": {
							"StatusCode":  {{body.exception.code}},
							"StatusDesc": "{{body.exception.desc}}"
						}
					}
					{%- endif -%}
					</set-body>
					</when>
					<when condition="@(context.Response.StatusCode == 400)">
					<set-body template="liquid">
					{
						"MsgRsHdr": {
							"Status": {
								"StatusCode":  {{body.exception.code}},
								"ServerStatusCode": "{{context.Response.StatusCode}}",
								"Severity": "Error",
								"StatusDesc": "{{body.exception.desc}}",
								"AdditionalStatus": {
									"StatusCode": {{body.exception.code}},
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
resource "azurerm_api_management_product" "apim_product_product_tu" {
  provider              = azurerm.sc-shaser-prod
  product_id            = "customers-score-transunion-product"
  resource_group_name   = "${var.api_management_named_value_obj1.resource_group_name}-${var.tags.environment}"
  api_management_name   = "${var.api_management_named_value_obj1.api_management_name}-${var.tags.environment}"
  display_name          = "API - customer score product TransUnion"
  description           = "API REST - Consulta informacion score clientes TransUnion"
  subscription_required = true
  approval_required     = true
  published             = true
  subscriptions_limit   = 2

  depends_on = [
    azurerm_api_management_api_operation_policy.apim_operation_policy_product_get_tu
  ]
}
#-----------------------------------------------------------
# Api Management apim_product_api_product creation
#-----------------------------------------------------------
resource "azurerm_api_management_product_api" "apim_product_api_product_tu" {
  provider            = azurerm.sc-shaser-prod
  api_name            = azurerm_api_management_api.apim_product_tu.name
  product_id          = azurerm_api_management_product.apim_product_product_tu.product_id
  resource_group_name = "${var.api_management_named_value_obj1.resource_group_name}-${var.tags.environment}"
  api_management_name = "${var.api_management_named_value_obj1.api_management_name}-${var.tags.environment}"

  depends_on = [
    azurerm_api_management_product.apim_product_product_tu
  ]
}
#---------------------------------------------------------------
# Api Management apim_product_policy_product creation
#---------------------------------------------------------------
resource "azurerm_api_management_product_policy" "apim_product_policy_product_tu" {
  provider            = azurerm.sc-shaser-prod
  product_id          = azurerm_api_management_product.apim_product_product_tu.product_id
  resource_group_name = "${var.api_management_named_value_obj1.resource_group_name}-${var.tags.environment}"
  api_management_name = "${var.api_management_named_value_obj1.api_management_name}-${var.tags.environment}"
  xml_content         = file("${path.module}/policies/api_product_product_policy.xml")
}
