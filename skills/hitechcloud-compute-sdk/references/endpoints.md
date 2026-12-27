# HiTechCloud Compute endpoints

Generated from the README of https://github.com/hitechcloudvn/hitechcloud-compute-sdk (v0.1.0). Paths are relative to `https://api.hitechcloud.vn/api`.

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
| `cloudVirtualMachine` | GET | `/service/{id}/upgrade` | Upgrade Options |
| `cloudVirtualMachine` | POST | `/service/{id}/upgrade` | Upgrade Request |
| `cloudVirtualMachine` | GET | `/service/{id}/vms` | List VMs |
| `cloudVirtualMachine` | POST | `/service/{id}/vms` | Create VM |
| `cloudVirtualMachine` | GET | `/service/{id}/vms/{vmid}` | Get VM Details |
| `cloudVirtualMachine` | DELETE | `/service/{id}/vms/{vmid}` | Destroy VM **(real, billable or irreversible)** |
| `cloudVirtualMachine` | PUT | `/service/{id}/vms/{vmid}` | Resize VM |
| `cloudVirtualMachine` | POST | `/service/{id}/vms/{vmid}/stop` | Stop VM |
| `cloudVirtualMachine` | POST | `/service/{id}/vms/{vmid}/start` | Start VM |
| `cloudVirtualMachine` | POST | `/service/{id}/vms/{vmid}/reboot` | Reboot VM |
| `cloudVirtualMachine` | POST | `/service/{id}/vms/{vmid}/rebuild` | Rebuild VM **(real, billable or irreversible)** |
| `cloudVirtualMachine` | GET | `/service/{id}/resources` | Resources |
| `cloudVirtualMachine` | GET | `/service/{id}/vms/{vmid}/usage/cpu` | VM Cpu Usage graph |
| `cloudVirtualMachine` | GET | `/service/{id}/vms/{vmid}/usage/net` | VM Bandwidth Usage graph |
| `cloudVirtualMachine` | GET | `/service/{id}/vms/{vmid}/usage/memory` | VM Memory Usage graph |
| `cloudVirtualMachine` | GET | `/service/{id}/vms/{vmid}/images` | List ISO images |
| `cloudVirtualMachine` | POST | `/service/{id}/vms/{vmid}/images` | Mount ISO image |
| `cloudVirtualMachine` | GET | `/service/{id}/templates/{vmid}` | List VM rebuild templates |
| `cloudVirtualMachine` | POST | `/service/{id}/vms/{vmid}/boot` | Boot Order **(real, billable or irreversible)** |
| `cloudVirtualMachine` | POST | `/service/{id}/vms/{vmid}/tuntap` | Enable PXE |
| `virtualizorServices` | POST | `/service/{id}/vms/{vmid}/suspend` | Suspend VM |
| `virtualizorServices` | POST | `/service/{id}/vms/{vmid}/unsuspend` | Unsuspend VM |
| `virtualizorServices` | POST | `/service/{id}/vms/{vmid}/resetpwd` | Reset VM password **(real, billable or irreversible)** |
| `virtualizorServices` | GET | `/service/{id}/vms/{vmid}/rebuild` | List Rebuild templates |
| `virtualizorServices` | POST | `/service/{id}/vms/{vmid}/addsshkey` | Change SSHKEY **(real, billable or irreversible)** |
| `cloudService` | POST | `/service/{id}/vms/{vmid}/shutdown` | Shutdown VM |
| `cloudService` | POST | `/service/{id}/vms/{vmid}/reset` | Reset VM **(real, billable or irreversible)** |
| `cloudService` | GET | `/service/{id}/vms/{vmid}/ips` | List IPs |
| `cloudService` | GET | `/service/{id}/vms/{vmid}/ippool` | List IP Pools |
| `cloudService` | POST | `/service/{id}/vms/{vmid}/ippool/{pool}` | Allocate IPs |
| `cloudService` | GET | `/service/{id}/networks` | List available networks |
| `cloudService` | GET | `/service/{id}/vms/{vmid}/interfaces` | List VM Network Interfaces |
| `cloudService` | POST | `/service/{id}/vms/{vmid}/interfaces` | Add Network Interface |
| `cloudService` | GET | `/service/{id}/vms/{vmid}/interfaces/{iface}` | Get Network Interfaces |
| `cloudService` | PUT | `/service/{id}/vms/{vmid}/interfaces/{iface}` | Update Network Interface |
| `cloudService` | DELETE | `/service/{id}/vms/{vmid}/interfaces/{iface}` | Remove Network Interface |
| `fibaCloud` | GET | `/service/{id}/fibacloud/status` | Machine Status |
| `fibaCloud` | POST | `/service/{id}/fibacloud/power` | Power Action |
| `fibaCloud` | GET | `/service/{id}/fibacloud/templates` | OS Templates |
| `vCloudStackPublicCloud` | POST | `/service/{id}/vms/{vmid}/rescue` | Rescue VM |
| `vCloudStackPublicCloud` | POST | `/service/{id}/vms/{vmid}/unrescue` | Unrescue VM |
| `vCloudStackPublicCloud` | GET | `/service/{id}/vms/{vmid}/console` | Console VM |
| `vCloudStackPublicCloud` | GET | `/service/{id}/vms/{vmid}/usage` | Get VM usage |
| `locationV2` | GET | `/location_v2/countries` | Countries List |
| `locationV2` | GET | `/location_v2/{code}/state` | Get State |
| `locationV2` | GET | `/location_v2/state/{id}/city` | Get City |
| `locationV2` | GET | `/location_v2/state/city/{name}` | Get City by State Name |
| `openClawManagement` | GET | `/service/{id}/openclawmanagement/status` | Service Status |
| `openClawManagement` | POST | `/service/{id}/openclawmanagement/restart` | Restart Service |
| `hiTechCloudProxmox` | GET | `/service/{id}/htcpve/status` | Machine status |
| `hiTechCloudProxmox` | POST | `/service/{id}/htcpve/power` | Power action |
| `hiTechCloudProxmox` | GET | `/service/{id}/htcpve/vms` | List machines |
| `hiTechCloudProxmox` | GET | `/service/{id}/htcpve/ips` | List addresses |
| `hiTechCloudProxmox` | POST | `/service/{id}/htcpve/rdns` | Set reverse DNS |
| `hiTechCloudProxmox` | GET | `/service/{id}/htcpve/backups` | List backups |
| `hiTechCloudProxmox` | POST | `/service/{id}/htcpve/backups` | Create backup |
| `hiTechCloudProxmox` | GET | `/service/{id}/htcpve/snapshots` | List snapshots |
| `hiTechCloudProxmox` | POST | `/service/{id}/htcpve/snapshots` | Create snapshot |
| `hiTechCloudProxmox` | GET | `/service/{id}/htcpve/usage` | Bandwidth usage |
| `hiTechCloudVirtualizor` | GET | `/service/{id}/htcvz/status` | Machine Status |
| `hiTechCloudVirtualizor` | POST | `/service/{id}/htcvz/power` | Power Action |
| `hiTechCloudVirtualizor` | GET | `/service/{id}/htcvz/bandwidth` | Bandwidth Usage |

Call any other path with the generic `request` method of each client.

## Products

Filter your services by product with `servicesByProduct(key)` (TypeScript), `services_by_product(key)` (Python) or `ServicesByProduct(ctx, key)` (Go); the helpers call `GET /service` and keep the services whose `category_url` belongs to the product.

| Key | Product | Portal categories |
|---|---|---|
| `cloud-server-2026` | [Cloud Server 2026](https://hitechcloud.vn/cloud-server-2026) | `cloud-server-2026` |
| `cloud-server-amd-epyc` | [Cloud Server AMD EPYC](https://hitechcloud.vn/cloud-server-amd-epyc) | `cloud-sever-amd-epyc` |
| `cloud-vds` | [Cloud VDS](https://hitechcloud.vn/cloud-vds) | `cloud-vds` |
| `cloud-server-openclaw` | [Cloud Server OpenClaw](https://hitechcloud.vn/cloud-server-openclaw) | `cloud-openclaw-` |
| `cloud-hermes-agent` | [Cloud Hermes Agent](https://hitechcloud.vn/cloud-hermes-agent) | `hermes-agent` |
| `dedicated-private-cloud` | [Dedicated Private Cloud](https://hitechcloud.vn/dedicated-private-cloud) | `dedicated-private-cloud`, `hi-tech-virtual-private-cloud--vdpc-` |
| `vmware-virtualisation` | [VMware Virtualisation](https://hitechcloud.vn/vmware-virtualisation) | `vmware-virtualisation` |
| `auto-scaling` | [Auto Scaling](https://hitechcloud.vn/hitechcloud-auto-scaling) | `auto-scaling` |
| `cloud-instances` | [Cloud Instances](https://hitechcloud.vn/cloud-instances) | `cloud-virtual-machine`, `enterprise-cloud` |
| `vcloudstack` | [vCloudstack](https://hitechcloud.vn/hitechcloud-vcloudstack) | `cloud-virtual-machine` |
| `smart-x-dedicated` | [Smart X-dedicated Server](https://hitechcloud.vn/cloud-server-2026) | `smart-x-dedicated-server` |
