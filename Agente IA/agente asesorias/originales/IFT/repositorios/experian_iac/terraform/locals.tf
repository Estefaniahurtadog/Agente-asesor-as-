locals {
#app serviceplan monitor metrics
  metric_service_plan = {
    "CpuPercentage" = {
      "aggregation" = "Average",
      "threshold"   = 90,
      "description" = "Criticidad Baja - IFT Experian app serviceplan -  El promedio de (CpuPercentage) utilizado superó el 90% de capacidad"
    },
    "MemoryPercentage" = {
      "aggregation" = "Average",
      "threshold"   = 90,
      "description" = "Criticidad Baja - IFT Experian app serviceplan -  El promedio de MemoryPercentage utilizado superó el 90% de capacidad"
    },
  }

#cosmosdb operator monitor metrics
  metric_cosmosdb_op = {
    "SqlContainerDelete" = {
      "aggregation" = "Count",
      "threshold"   = 1,
      "description" = "Criticidad Critica IFT Experian CosmosDb - se detectó un cambio en las configuraciones de SqlContainerDelete"
    },
    "SqlDatabaseDelete" = {
      "aggregation" = "Count",
      "threshold"   = 1,
      "description" = "Criticidad Critica IFT Experian CosmosDb - se detectó un cambio en las configuraciones de SqlDatabaseDelete"
    },
    "ServerSideLatency" = {
      "aggregation" = "Average",
      "threshold"   = 1500,
      "description" = "Criticidad Baja IFT Experian CosmosDb - se detectó un cambio en las configuraciones de SqlDatabaseDelete"
    },
  }

#DataFactory monitor metrics
  metric_datafactory = {
    "ActivityFailedRuns" = {
      "aggregation" = "Count",
      "threshold"   = 3,
      "description" = "Criticidad Media - IFT Experian Datafactory - Error de ejecucion ActivityFailedRuns"
    },
    "PipelineFailedRuns" = {
      "aggregation" = "Count",
      "threshold"   = 3,
      "description" = "Criticidad Media - IFT Experian Datafactory - Error de ejecucion PipelineFailedRuns"
    },
    "TriggerFailedRuns" = {
      "aggregation" = "Count",
      "threshold"   = 3,
      "description" = "Criticidad Media - IFT Experian Datafactory - Error de ejecucion TriggerFailedRuns"
    },
}  
  metric_datafactory_provider = {
    "ActivityFailedRuns" = {
      "aggregation" = "Count",
      "threshold"   = 3,
      "description" = "Criticidad Media - IFT Experian Datafactory Provider - Error de ejecucion ActivityFailedRuns"
    },
    "PipelineFailedRuns" = {
      "aggregation" = "Count",
      "threshold"   = 3,
      "description" = "Criticidad Media - IFT Experian Datafactory Provider - Error de ejecucion PipelineFailedRuns"
    },
    "TriggerFailedRuns" = {
      "aggregation" = "Count",
      "threshold"   = 3,
      "description" = "Criticidad Media - IFT Experian Datafactory Provider - Error de ejecucion TriggerFailedRuns"
    },
}    

#function app monitor metrics
  metric_function_app_encryp = {
    "Http4xx" = {
      "aggregation" = "Count",
      "threshold"   = 3,
      "description" = "Criticidad Media - IFT Experian function app - La function de encryp devolvió error Http4xx"
    },
    "Http5xx" = {
      "aggregation" = "Count",
      "threshold"   = 3,
      "description" = "Criticidad Media - IFT Experian function app - La function de encryp devolvió error Http5xx"
    },
  }

  metric_function_app_process = {
    "Http404" = {
      "aggregation" = "Count",
      "threshold"   = 1,
      "description" = "Criticidad Media -IFT Experian function app - La function de process devolvió error Http404"
    },
    "Http5xx" = {
      "aggregation" = "Count",
      "threshold"   = 1,
      "description" = "Criticidad Media - IFT Experian function app - La function de process devolvió error Http5xx"
    },
  }

#storage account monitor metrics
  metric_st_tables = {
    "UsedCapacity" = {
      "aggregation" = "Average",
      "threshold"   = 2000000,
      "description" = "Criticidad Baja - IFT Experian Storage Account tables presentó alerta UsedCapacity"
    },
    "SuccessE2ELatency" = {
      "aggregation" = "Average",
      "threshold"   = 1500,
      "description" = "Criticidad Baja - IFT Experian Storage Account tables presentó alerta aggregation"
    },
  }

  metric_st_files = {
    "UsedCapacity" = {
      "aggregation" = "Average",
      "threshold"   = 20000000000,
      "description" = "Criticidad Baja - IFT Experian Storage Account files presentó alerta UsedCapacity"
    },
    "SuccessE2ELatency" = {
      "aggregation" = "Average",
      "threshold"   = 1500,
      "description" = "Criticidad Baja - IFT Experian Storage Account files presentó alerta aggregation"
    },
  }

  metric_st_encrypting = {
    "UsedCapacity" = {
      "aggregation" = "Average",
      "threshold"   = 20000000000,
      "description" = "Criticidad Baja - IFT Experian Storage Account encryp presentó alerta UsedCapacity"
    },
    "SuccessE2ELatency" = {
      "aggregation" = "Average",
      "threshold"   = 1500,
      "description" = "Criticidad Baja - IFT Experian Storage Account encryp presentó alerta aggregation"
    },
  }

  metric_st_process = {
    "UsedCapacity" = {
      "aggregation" = "Average",
      "threshold"   = 10000000000,
      "description" = "Criticidad Baja - IFT Experian Storage Account process presentó alerta UsedCapacity"
    },
    "SuccessE2ELatency" = {
      "aggregation" = "Average",
      "threshold"   = 1500,
      "description" = "Criticidad Baja - IFT Experian Storage Account process presentó alerta aggregation"
    },
  }

}


