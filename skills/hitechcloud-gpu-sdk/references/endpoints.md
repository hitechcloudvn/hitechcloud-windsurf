# HiTechCloud Cloud GPU endpoints

Generated from the README of https://github.com/hitechcloudvn/hitechcloud-gpu-sdk (v0.1.0). Paths are relative to `https://api.hitechcloud.vn/api`.

| Group | Method | Path | Description |
|---|---|---|---|
| `services` | GET | `/service` | List services |
| `services` | GET | `/service/{id}` | Service details |
| `services` | GET | `/service/{id}/methods` | List service methods |
| `services` | POST | `/service/{id}/cancel` | Cancel Service **(real, billable or irreversible)** |
| `services` | GET | `/service/{id}/label` | Service label |
| `services` | POST | `/service/{id}/label` | Change service label |
| `services` | POST | `/service/{id}/renew` | Manual Service Renew **(real, billable or irreversible)** |
| `services` | GET | `/service/{id}/cycle` | List Billing Cycle |
| `services` | POST | `/service/{id}/cycle` | Change Billing Cycle |
| `cloudGpu` | PUT | `/service/{id}/vms/reboot` | Reboot VM |
| `cloudGpu` | PUT | `/service/{id}/vms/stop` | Stop VM |
| `cloudGpu` | PUT | `/service/{id}/vms/start` | Start VM |
| `cloudGpu` | GET | `/service/{id}/vms/firewall` | Get firewall rules |
| `cloudGpu` | POST | `/service/{id}/vms/firewall` | Add firewall rules |
| `cloudGpu` | DELETE | `/service/{id}/vms/firewall/{position}` | Remove firewall rules |
| `hiTechCloudAiFactory` | GET | `/service/{id}/templates` | List Templates |
| `hiTechCloudAiFactory` | POST | `/service/{id}/templates` | Save Template |
| `hiTechCloudAiFactory` | GET | `/service/{id}/hitechcloud/mode` | Get Provisioning Mode |
| `hiTechCloudAiFactory` | GET | `/service/{id}/hitechcloud/examples` | Get JSON Examples |
| `hiTechCloudAiFactory` | GET | `/service/{id}/hitechcloud/schema` | Get API Schema |
| `hiTechCloudAiFactory` | GET | `/service/{id}/instances` | List Instances |
| `hiTechCloudAiFactory` | POST | `/service/{id}/instances` | Create Instance |
| `hiTechCloudAiFactory` | GET | `/service/{id}/instances/types` | List Instance Types |
| `hiTechCloudAiFactory` | GET | `/service/{id}/instances/{instance_id}` | Get Instance |
| `hiTechCloudAiFactory` | POST | `/service/{id}/instances/{instance_id}/update` | Update Instance |
| `hiTechCloudAiFactory` | POST | `/service/{id}/instances/{instance_id}/restart` | Restart Instance |
| `hiTechCloudAiFactory` | POST | `/service/{id}/instances/{instance_id}/delete` | Delete Instance **(real, billable or irreversible)** |
| `hiTechCloudAiFactory` | GET | `/service/{id}/instance` | Get Service Instance |
| `hiTechCloudAiFactory` | POST | `/service/{id}/instance/sync` | Synchronize Service Resource |
| `hiTechCloudAiFactory` | POST | `/service/{id}/instance/restart` | Restart Service Instance |
| `hiTechCloudAiFactory` | POST | `/service/{id}/instance/update` | Update Service Instance |
| `hiTechCloudAiFactory` | GET | `/service/{id}/sshkeys` | List SSH Keys |
| `hiTechCloudAiFactory` | POST | `/service/{id}/sshkeys` | Add SSH Key |
| `hiTechCloudAiFactory` | GET | `/service/{id}/sshkeys/{key_id}` | Get SSH Key |
| `hiTechCloudAiFactory` | POST | `/service/{id}/sshkeys/{key_id}/delete` | Delete SSH Key **(real, billable or irreversible)** |
| `hiTechCloudAiFactory` | POST | `/service/{id}/sshkeys/{key_id}/setdefault` | Set Default SSH Key |
| `hiTechCloudAiFactory` | GET | `/service/{id}/volumes` | List Volumes |
| `hiTechCloudAiFactory` | POST | `/service/{id}/volumes` | Create Volume |
| `hiTechCloudAiFactory` | GET | `/service/{id}/volumes/types` | List Volume Types |
| `hiTechCloudAiFactory` | GET | `/service/{id}/volumes/{volume_id}` | Get Volume |
| `hiTechCloudAiFactory` | POST | `/service/{id}/volumes/{volume_id}/delete` | Delete Volume **(real, billable or irreversible)** |
| `hiTechCloudAiFactory` | GET | `/service/{id}/templates/featured` | List Featured Templates |
| `hiTechCloudAiFactory` | GET | `/service/{id}/templates/{template_id}` | Get Template |
| `hiTechCloudAiFactory` | POST | `/service/{id}/templates/{template_id}/update` | Update Template |
| `hiTechCloudAiFactory` | POST | `/service/{id}/templates/{template_id}/delete` | Delete Template **(real, billable or irreversible)** |
| `hiTechCloudAiFactory` | GET | `/service/{id}/clusters` | List Clusters |
| `hiTechCloudAiFactory` | POST | `/service/{id}/clusters` | Create Cluster |
| `hiTechCloudAiFactory` | GET | `/service/{id}/clusters/types` | List Cluster Types |
| `hiTechCloudAiFactory` | GET | `/service/{id}/cluster` | Get Service Cluster |
| `hiTechCloudAiFactory` | GET | `/service/{id}/clusters/{cluster_id}` | Get Cluster |
| `hiTechCloudAiFactory` | POST | `/service/{id}/clusters/{cluster_id}/delete` | Delete Cluster **(real, billable or irreversible)** |
| `shadeform` | GET | `/service/{id}/shadeform/status` | Instance Status |
| `shadeform` | POST | `/service/{id}/shadeform/power` | Power Action |

Call any other path with the generic `request` method of each client.

## Products

Filter your services by product with `servicesByProduct(key)` (TypeScript), `services_by_product(key)` (Python) or `ServicesByProduct(ctx, key)` (Go); the helpers call `GET /service` and keep the services whose `category_url` belongs to the product.

| Key | Product | Portal categories |
|---|---|---|
| `gpu-instance` | [GPU Instance](https://hitechcloud.vn/gpu-instance) | `gpu-cloud`, `nvidia-l40s`, `nvidia-l40`, `nvidia-a10g`, `nvidia-a30`, `nvidia-a40`, `nvidia-a16`, `-nvidia-a4000`, `nvidia-rtx-4000-ada`, `nvidia-a5000`, `nvidia-a6000`, `nvidia-rtx-6000-ada`, `nvidia-rtx-pro-6000`, `nvidia-l4`, `rtx-5090`, `nvidia-rtx-4090`, `nvidia-v100`, `nvidia-a100-pcie` |
| `nvidia-b300` | [NVIDIA B300 SXM6](https://hitechcloud.vn/nvidia-b300-sxm6) | `nvidia--b300-sxm6` |
| `nvidia-dgx-b200` | [NVIDIA DGX B200](https://hitechcloud.vn/nvidia-dgx-b200) | `nvidia-dgx-b200` |
| `nvidia-dgx-h100` | [NVIDIA DGX H100](https://hitechcloud.vn/nvidia-dgx-h100) | `nvidia-dgx-h100`, `nvidia-dgx-h200`, `nvidia-dgx-a100` |
| `gpu-clusters` | [GPU Clusters](https://hitechcloud.vn/gpu-clusters) | `gpu-cloud` |
| `model-as-a-service` | [Model as a Service (MaaS)](https://hitechcloud.vn/model-as-a-service-maas) | `model-as-a-service--vmaas-` |
| `ai-platform` | [AI Platform](https://hitechcloud.vn/ai-platform) | `ai-platform`, `notebook-instance` |
