#!/bin/bash
set -e

echo "Running seed script..."
python -m quant_mcp.storage.seed
echo "Seed complete."
