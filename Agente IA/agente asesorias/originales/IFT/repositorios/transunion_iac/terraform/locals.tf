locals {
  #app serviceplan monitor metrics
  metric_service_plan = {
    "CpuPercentage" = {
      "aggregation" = "Average",
      "threshold"   = 90,
      "description" = "Criticidad Baja - IFT Tra app serviceplan -  El promedio de (CpuPercentage) utilizado superó el 90% de capacidad"
    },
    "MemoryPercentage" = {
      "aggregation" = "Average",
      "threshold"   = 90,
      "description" = "Criticidad Baja - IFT Tra app serviceplan -  El promedio de MemoryPercentage utilizado superó el 90% de capacidad"
    },
  }

  #cosmosdb operator monitor metrics
  metric_cosmosdb_op = {
    "SqlContainerDelete" = {
      "aggregation" = "Count",
      "threshold"   = 1,
      "description" = "Criticidad Critica IFT Tra CosmosDb - se detectó un cambio en las configuraciones de SqlContainerDelete"
    },
    "SqlDatabaseDelete" = {
      "aggregation" = "Count",
      "threshold"   = 1,
      "description" = "Criticidad Critica IFT Tra CosmosDb - se detectó un cambio en las configuraciones de SqlDatabaseDelete"
    },
    "ServerSideLatency" = {
      "aggregation" = "Average",
      "threshold"   = 1500,
      "description" = "Criticidad Baja IFT Tra CosmosDb - se detectó un cambio en las configuraciones de SqlDatabaseDelete"
    },
  }

  #DataFactory monitor metrics
  metric_datafactory = {
    "ActivityFailedRuns" = {
      "aggregation" = "Count",
      "threshold"   = 3,
      "description" = "Criticidad Media - IFT Tra Datafactory - Error de ejecucion ActivityFailedRuns"
    },
    "PipelineFailedRuns" = {
      "aggregation" = "Count",
      "threshold"   = 3,
      "description" = "Criticidad Media - IFT Tra Datafactory - Error de ejecucion PipelineFailedRuns"
    },
    "TriggerFailedRuns" = {
      "aggregation" = "Count",
      "threshold"   = 3,
      "description" = "Criticidad Media - IFT Tra Datafactory - Error de ejecucion TriggerFailedRuns"
    },
  }
  metric_datafactory_provider = {
    "ActivityFailedRuns" = {
      "aggregation" = "Count",
      "threshold"   = 3,
      "description" = "Criticidad Media - IFT Tra Datafactory Provider - Error de ejecucion ActivityFailedRuns"
    },
    "PipelineFailedRuns" = {
      "aggregation" = "Count",
      "threshold"   = 3,
      "description" = "Criticidad Media - IFT Tra Datafactory Provider - Error de ejecucion PipelineFailedRuns"
    },
    "TriggerFailedRuns" = {
      "aggregation" = "Count",
      "threshold"   = 3,
      "description" = "Criticidad Media - IFT Tra Datafactory Provider - Error de ejecucion TriggerFailedRuns"
    },
  }

  #function app monitor metrics
  metric_function_app_encryp = {
    "Http4xx" = {
      "aggregation" = "Count",
      "threshold"   = 10,
      "description" = "Criticidad Media - IFT Tra function app - La function de encryp devolvió error Http4xx"
    },
    "Http5xx" = {
      "aggregation" = "Count",
      "threshold"   = 10,
      "description" = "Criticidad Media - IFT Tra function app - La function de encryp devolvió error Http5xx"
    },
  }

  metric_function_app_persist = {
    "Http4xx" = {
      "aggregation" = "Count",
      "threshold"   = 12,
      "description" = "Criticidad Media -IFT Tra function app - La function de persist devolvió error Http4xx"
    },
    "Http5xx" = {
      "aggregation" = "Count",
      "threshold"   = 10,
      "description" = "Criticidad Media -IFT Tra function app - La function de persist devolvió error Http5xx"
    },
  }

  metric_function_app_process = {
    "Http404" = {
      "aggregation" = "Count",
      "threshold"   = 5,
      "description" = "Criticidad Media -IFT Tra function app - La function de process devolvió error Http404"
    },
    "Http5xx" = {
      "aggregation" = "Count",
      "threshold"   = 5,
      "description" = "Criticidad Media - IFT Tra function app - La function de process devolvió error Http5xx"
    },
  }

  #logicapp monitor metrics
  metric_logicapp = {
    "ActionLatency" = {
      "aggregation" = "Average",
      "threshold"   = 10,
      "description" = "Criticidad Media - IFT Tra Logicapp - Logicapp presentó alerta ActionLatency"
    },
    "ActionsFailed" = {
      "aggregation" = "Count",
      "threshold"   = 30,
      "description" = "Criticidad Media - IFT Tra Logicapp - Logicapp presentó alerta ActionsFailed"
    },
    "RunsFailed" = {
      "aggregation" = "Count",
      "threshold"   = 30,
      "description" = "Criticidad Media - IFT Tra Logicapp - Logicapp presentó alerta RunsFailed"
    },
  }

  #   metric_logicapp_callstart = {
  #     "ActionLatency" = {
  #       "aggregation" = "Average",
  #       "threshold"   = 1
  #     },
  #     "ActionsFailed" = {
  #       "aggregation" = "Count",
  #       "threshold"   = 1
  #     },
  #     "RunsFailed" = {
  #       "aggregation" = "Count",
  #       "threshold"   = 1
  #     },
  #   }

  metric_logicapp_get_cifin = {
    "ActionLatency" = {
      "aggregation" = "Average",
      "threshold"   = 10
    },
    "ActionsFailed" = {
      "aggregation" = "Count",
      "threshold"   = 10
    },
    "RunsFailed" = {
      "aggregation" = "Count",
      "threshold"   = 10
    },
  }

  #storage account monitor metrics
  metric_st_tables = {
    "UsedCapacity" = {
      "aggregation" = "Average",
      "threshold"   = 9000000,
      "description" = "Criticidad Baja - IFT Tra Storage Account tables presentó alerta UsedCapacity"
    },
    "SuccessE2ELatency" = {
      "aggregation" = "Average",
      "threshold"   = 1500,
      "description" = "Criticidad Baja - IFT Tra Storage Account tables presentó alerta aggregation"
    },
  }

  metric_st_files = {
    "UsedCapacity" = {
      "aggregation" = "Average",
      "threshold"   = 20000000000,
      "description" = "Criticidad Baja - IFT Tra Storage Account files presentó alerta UsedCapacity"
    },
    "SuccessE2ELatency" = {
      "aggregation" = "Average",
      "threshold"   = 1500,
      "description" = "Criticidad Baja - IFT Tra Storage Account files presentó alerta aggregation"
    },
  }

  metric_st_encrypting = {
    "UsedCapacity" = {
      "aggregation" = "Average",
      "threshold"   = 20000000000,
      "description" = "Criticidad Baja - IFT Tra Storage Account encryp presentó alerta UsedCapacity"
    },
    "SuccessE2ELatency" = {
      "aggregation" = "Average",
      "threshold"   = 1500,
      "description" = "Criticidad Baja - IFT Tra Storage Account encryp presentó alerta aggregation"
    },
  }

  metric_st_process = {
    "UsedCapacity" = {
      "aggregation" = "Average",
      "threshold"   = 10000000000,
      "description" = "Criticidad Baja - IFT Tra Storage Account process presentó alerta UsedCapacity"
    },
    "SuccessE2ELatency" = {
      "aggregation" = "Average",
      "threshold"   = 1500,
      "description" = "Criticidad Baja - IFT Tra Storage Account process presentó alerta aggregation"
    },
  }

  metric_st_persist = {
    "UsedCapacity" = {
      "aggregation" = "Average",
      "threshold"   = 10000000000,
      "description" = "Criticidad Baja - IFT Tra Storage Account persist presentó alerta UsedCapacity"
    },
    "SuccessE2ELatency" = {
      "aggregation" = "Average",
      "threshold"   = 1000,
      "description" = "Criticidad Baja - IFT Tra Storage Account tabpersistles presentó alerta aggregation"
    },
  }

  #virtual network monitor metrics
  metric_vnet_storage = {
    "IfUnderDDoSAttack" = {
      "aggregation" = "Maximum",
      "threshold"   = 1,
      "description" = "Criticidad Critica - IFT Tra vnet storage presentó alerta IfUnderDDoSAttack"
    },
    "DDoSTriggerSYNPackets" = {
      "aggregation" = "Maximum",
      "threshold"   = 1,
      "description" = "Criticidad Critica - IFT Tra vnet storage presentó alerta DDoSTriggerSYNPackets"
    },
  }

  metric_vnet_busup = {
    "IfUnderDDoSAttack" = {
      "aggregation" = "Maximum",
      "threshold"   = 1,
      "description" = "Criticidad Critica - IFT Tra vnet busup presentó alerta IfUnderDDoSAttack"
    },
    "DDoSTriggerSYNPackets" = {
      "aggregation" = "Maximum",
      "threshold"   = 1,
      "description" = "Criticidad Critica - IFT Tra vnet busup presentó alerta DDoSTriggerSYNPackets"
    },
  }

  metric_vnet_vdgw = {
    "IfUnderDDoSAttack" = {
      "aggregation" = "Maximum",
      "threshold"   = 1,
      "description" = "Criticidad Critica - IFT Tra vnet vdgw presentó alerta IfUnderDDoSAttack"
    },
    "DDoSTriggerSYNPackets" = {
      "aggregation" = "Maximum",
      "threshold"   = 1,
      "description" = "Criticidad Critica - IFT Tra vnet vdgw presentó alerta DDoSTriggerSYNPackets"
    },
  }
  
  #---------------------------Monitoring-RCR-------------------------------------#
  #logicapp Async monitor metrics
  metric_logicapp_async = {
    "ActionLatency" = {
      "aggregation" = "Average",
      "threshold"   = 10,
      "description" = "Criticidad Media - Reporte Centrales de Riesgo- IFT Tra rcr-Logicapp-Async - Logicapp presentó alerta ActionLatency,Favor informar alerta a los siguientes correos: ti-gos23-multiplataforma@bancoccidente.onmicrosoft.com,FQUINTERO@bancodeoccidente.com.co,Tecnologia-OperadoresConsolaGestionIT@bancoccidente.mail.onmicrosoft.com,cloud_team@bancodeoccidente.com.co"
    },
    "ActionsFailed" = {
      "aggregation" = "Count",
      "threshold"   = 10,
      "description" = "Criticidad Media - Reporte Centrales de Riesgo - IFT Tra rcr-Logicapp-Async - Logicapp presentó alerta ActionsFailed,Favor informar alerta a los siguientes correos: ti-gos23-multiplataforma@bancoccidente.onmicrosoft.com,FQUINTERO@bancodeoccidente.com.co,Tecnologia-OperadoresConsolaGestionIT@bancoccidente.mail.onmicrosoft.com,cloud_team@bancodeoccidente.com.co "
    },
    "RunsFailed" = {
      "aggregation" = "Count",
      "threshold"   = 7,
      "description" = "Criticidad Media - Reporte Centrales de Riesgo -  IFT Tra rcr-Logicapp-Async - Logicapp presentó alerta RunsFailed,Favor informar alerta a los siguientes correos: ti-gos23-multiplataforma@bancoccidente.onmicrosoft.com,FQUINTERO@bancodeoccidente.com.co,Tecnologia-OperadoresConsolaGestionIT@bancoccidente.mail.onmicrosoft.com,cloud_team@bancodeoccidente.com.co"
    },
  }
  
  metric_st_cifin = {
    "UsedCapacity" = {
      "aggregation" = "Average",
      "threshold"   = 10000000000
    },
    "SuccessE2ELatency" = {
      "aggregation" = "Average",
      "threshold"   = 1000
    },
  }

  ifttrastinfofinanc = {
    "UsedCapacity" = {
      "aggregation" = "Average",
      "threshold"   = 10000000000
      "description" = "Criticidad Baja - Reporte Centrales de Riesgo -  IFT Tra Storage Account ifttrastinfofinanc presentó alerta UsedCapacity,Favor informar alerta a los siguientes correos: ti-gos23-multiplataforma@bancoccidente.onmicrosoft.com,FQUINTERO@bancodeoccidente.com.co,Tecnologia-OperadoresConsolaGestionIT@bancoccidente.mail.onmicrosoft.com,cloud_team@bancodeoccidente.com.co"
    },
    "SuccessE2ELatency" = {
      "aggregation" = "Average",
      "threshold"   = 1000
      "description" = "Criticidad Baja - Reporte Centrales de Riesgo -  IFT Tra Storage Account ifttrastinfofinanc presentó alerta aggregation,Favor informar alerta a los siguientes correos: ti-gos23-multiplataforma@bancoccidente.onmicrosoft.com,FQUINTERO@bancodeoccidente.com.co,Tecnologia-OperadoresConsolaGestionIT@bancoccidente.mail.onmicrosoft.com,cloud_team@bancodeoccidente.com.co"
    },
  }

  metric_service_plan_cifin = {
    "CpuPercentage" = {
      "aggregation" = "Average",
      "threshold"   = 90,
      "description" = "Criticidad Baja - Reporte Centrales de Riesgo -  IFT Tra app serviceplan -  El promedio de CpuPercentage utilizado superó el 90% de capacidad,Favor informar alerta a los siguientes correos: ti-gos23-multiplataforma@bancoccidente.onmicrosoft.com,FQUINTERO@bancodeoccidente.com.co,Tecnologia-OperadoresConsolaGestionIT@bancoccidente.mail.onmicrosoft.com,cloud_team@bancodeoccidente.com.co"
    },
    "MemoryPercentage" = {
      "aggregation" = "Average",
      "threshold"   = 90,
      "description" = "Criticidad Baja - Reporte Centrales de Riesgo -  IFT Tra app serviceplan -  El promedio de MemoryPercentage utilizado superó el 90% de capacidad, ,Favor informar alerta a los siguientes correos: ti-gos23-multiplataforma@bancoccidente.onmicrosoft.com,FQUINTERO@bancodeoccidente.com.co,Tecnologia-OperadoresConsolaGestionIT@bancoccidente.mail.onmicrosoft.com,cloud_team@bancodeoccidente.com.co"
    },
  }

  metric_function_app_cifin = {
    "Http404" = {
      "aggregation" = "Count",
      "threshold"   = 3
    },
    "Http5xx" = {
      "aggregation" = "Count",
      "threshold"   = 3
    },
  }

  metric_synapse = {
    "BuiltinSqlPoolRequestsEnded" = {
      "aggregation" = "Maximum",
      "threshold"   = 2,
      "description" = " Reporte Centrales de Riesgo - Recuento de solicitudes exitosas, fallidas o canceladas"
    },
    "IntegrationActivityRunsEnded" = {
      "aggregation" = "Count",
      "threshold"   = 2,
      "description" = " Reporte Centrales de Riesgo - Recuento de actividades de integración que tuvieron éxito, fallaron o se cancelaron"
    },
  }

  metric_private_link_synapse_cifin = {
    "VirtualNetworkWithRegistrationCapacityUtilization" = {
      "aggregation" = "Maximum",
      "threshold"   = 80,
      "description" = "Criticidad Media - Reporte Centrales de Riesgo - IFT Tra rcr-private-link-synapse - presentó alerta Capacity Utilization,Favor informar alerta a los siguientes correos: ti-gos23-multiplataforma@bancoccidente.onmicrosoft.com,FQUINTERO@bancodeoccidente.com.co,Tecnologia-OperadoresConsolaGestionIT@bancoccidente.mail.onmicrosoft.com,cloud_team@bancodeoccidente.com.co"
    },
  }

}
