# US Federal Grants (Grants.gov) & FDA Recall Compliance Radar

> **Zero-dependency Python 3.10+ CLI** pulling live US Federal Grant opportunities (`Grants.gov`) and live US FDA Food, Pharmaceutical Drug & Medical Device enforcement recalls (`openFDA`) — **zero `pip install`, zero API keys**.

## Live Free Web Terminal (No Login)
Try it right in your browser: **[https://stylefuse.top/grants/](https://stylefuse.top/grants/)**

## Quick Start
```bash
# Search open posted US federal grants
python3 govcon_fda_lite.py grants --keyword "artificial intelligence" --rows 10

# Monitor live US FDA Class I/II/III food, drug or medical device recalls
python3 govcon_fda_lite.py fda --category food --limit 10
```

## Production Options
- **Pay-Per-Call Agent API (x402 v2 Base USDC — `$0.005/call`, zero signup)**:
  - Federal Grants: `GET https://stylefuse.top/x402/v1/gov/us-federal-grants?keyword=energy`
  - FDA Recalls: `GET https://stylefuse.top/x402/v1/compliance/fda-recalls?category=drug`
  - Remote MCP Server: `POST https://stylefuse.top/x402/mcp` (`us_federal_grants_radar`, `fda_recall_compliance_radar`)
- **Full Commercial Python Suite (`$29` one-time — PayPal/Card or instant automated Base USDC unlock)**: [QuantEdge Labs Store](https://stylefuse.top/store/) — includes Grants.gov RFP monitor, openFDA Class I/II/III recall watcher, Clean Web/x402 extractor & commercial license.
