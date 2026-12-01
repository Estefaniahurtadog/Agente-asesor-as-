# Tecnologías de IFT: inventario y evidencia

Para responder qué tecnologías utiliza IFT, contrastar el inventario del Excel con el código
y la infraestructura de los repositorios. El Excel registra tecnologías y artefactos
esperados; los repositorios evidencian implementación/configuración en el código disponible.
La presencia en un repositorio no demuestra por sí sola que esté desplegado actualmente.

| Tecnología o componente | Inventario del Excel | Evidencia en repositorios | Lectura |
|---|---|---|---|
| Azure Functions | `Mapa tecnologias` asigna Azure Functions a IFT (en la fuente dice `ITF`, errata confirmada). | Funciones TypeScript de cifrado, descifrado y procesamiento; Terraform define Function Apps. | Confirmado en ambas fuentes. |
| TypeScript / Node.js | TypeScript aparece asociado a IFT en `Mapa tecnologias`. | Las Functions están escritas en TypeScript; Terraform de Aportes configura Node.js 22. | TypeScript confirmado; runtime Node.js respaldado por la configuración revisada. |
| Python / Databricks | El Excel incluye artefactos de Databricks para IFT. | Hay notebooks Python y configuración Terraform de Databricks; el notebook de Aportes usa Paramiko/SFTP y Azure Blob Storage. | Confirmado en artefactos del repositorio y descrito en el inventario. |
| Azure Data Factory | El Excel lo documenta para flujos IFT y proveedores. | Hay Terraform y plantillas ARM/JSON de Data Factory en repositorios de Aportes, Experian, Mareigua, SOI y TransUnion. | Confirmado en ambas fuentes para varios flujos; validar cobertura por proveedor. |
| API Management y Logic Apps | El Excel lista contratos Swagger/OpenAPI y políticas de APIM, además de artefactos de Logic Apps. | Hay políticas XML/APIM, definiciones Terraform y plantillas ARM de Logic Apps en los repositorios disponibles. | Confirmado en ambas fuentes para los repositorios que las contienen. |
| Blob/Table/Queue Storage y Cosmos DB | El Excel enumera estos componentes para los flujos de IFT. | El código usa Blob/Table SDK; Terraform configura almacenamiento, Cosmos DB y componentes relacionados. | Confirmado en código/infraestructura disponible; no asumir que cada proveedor usa todos. |
| Key Vault, identidades y RBAC | El Excel documenta Key Vault y gestión de llaves PGP. | Las Functions consultan secretos PGP en Key Vault con identidad administrada; Terraform define identidades y roles. | Confirmado en ambas fuentes. |
| OpenPGP y SFTP | El Excel describe cifrado/descifrado PGP y transferencia de archivos. | El código usa la librería `openpgp`; el notebook SFTP de Aportes usa Paramiko. | Confirmado en ambas fuentes. |
| Terraform y Jenkins | El Excel registra infraestructura como código y despliegues Jenkins. | Hay archivos `.tf` y `Jenkinsfile` en los repositorios. | Confirmado en repositorios; Jenkins aparece también en el inventario. |
| .NET | Una fila de `Clasificación` lo asocia a IFT, pero parece desalineada/incompleta. | No se identificó evidencia .NET en los repositorios revisados. | No confirmado; no atribuirlo a IFT sin aclaración adicional. |

## Fuentes

- Inventario: `originales/Diseño de Solución/Diseño de Solución/info ia servicios (1).xlsx`,
  pestañas `Mapa tecnologias`, `artefactos tecnicos`, `Mapa de artefactos` y `Clasificación`.
- Implementación: `originales/IFT/repositorios/`, incluidos `aportes_enc_b`,
  `aportes_proc_b`, `aportes_iac`, `aportes_dbx_lz_bdo_azure` y repositorios de
  infraestructura de los demás proveedores.
- Alcance y discrepancias: [`Inventario_Repositorios_IFT.md`](./Inventario_Repositorios_IFT.md).

La fuente Excel conserva la errata `ITF`; para este inventario se normaliza a `IFT` según
confirmación del usuario. Los archivos `terraform.tfvars` se excluyen y no se usan como
evidencia consultable por poder contener parámetros sensibles.
