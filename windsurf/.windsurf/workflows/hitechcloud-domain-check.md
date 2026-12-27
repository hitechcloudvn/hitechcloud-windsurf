---
description: Check whether domain names are available at HiTechCloud and show prices (read-only)
---

Check domain availability with the HiTechCloud MCP server (`hitechcloud`). Domains: the text the user typed after the workflow name

1. If no domain was given, ask for one. If the MCP tools are unavailable or unauthenticated, tell the
   user to open the MCP panel (Devin Desktop: Customize → MCPs; Windsurf: Cascade → MCP servers), select `hitechcloud` and choose **Authenticate**, then stop.
2. For each domain, use `registrar_check` (or the User API availability tool) and look up the TLD price
   from the domain price list.
3. Show a table: domain, available yes/no, registration price and period, renewal price if returned.
   For taken domains, offer a few close alternatives (other TLDs such as .vn, .com.vn, .com, .net) and
   check them too if the user wants.
4. This command never registers anything. If the user wants to register, summarise domain, period,
   price and contacts and wait for an explicit yes; registration costs money.
