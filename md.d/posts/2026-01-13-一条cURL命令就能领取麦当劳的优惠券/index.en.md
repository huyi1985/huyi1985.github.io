# Claim McDonald’s Coupons with a Single cURL Command

Just run this `cURL` command to claim some McDonald’s coupons! 🍟

```bash
$ curl https://mcp.mcd.cn/mcp-servers/mcd-mcp -s \
-H "Authorization:Bearer <MY-MCP-Token>" \
-H "Content-Type: application/json" -XPOST --data \
'{
  "jsonrpc": "2.0",
  "id": 2,
  "method": "tools/call",
  "params": {
    "name": "auto-bind-coupons"
  }
}'
```

Before you run it, though, you’ll need to log in to the McDonald’s MCP Platform (🔗https://open.mcd.cn/mcp/login), request an MCP token, and replace `<MY-MCP-Token>` in the command with the token you get.

![McDonald’s MCP service status dialog showing a partially masked token](img1.webp)

I gave it a spin and—**five coupons, just like that!**

![cURL output confirms five coupons claimed beside a McDonald’s wallet showing nugget and sandwich offers](img2.png)

Looking back at the Web around 2000, you could see **two distinct ways of using it**. On one side was the **human web**: it revolved around the browser, with HTML pages, hyperlinks, and forms designed to be easy to read and interact with. On the other side, as XML, JSON, and HTTP APIs gained traction and the demand for automation and system integration grew, the **programmatic web** began to take shape. The Web **was no longer just something humans browsed; software could now access and consume it directly**.

As LLMs get more capable, are HTTP APIs quietly splitting into two camps as well? In one, developers still read the docs and make the calls themselves. In the other, the APIs are meant for AI to call automatically through MCP.

Humans can make sense of the programmatic web, even if it takes a little effort. Likewise, MCP may be meant for AI, but developers can still call it directly with plain old tools.

🔚