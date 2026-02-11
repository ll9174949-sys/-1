#!/bin/bash
echo "استعادة التعديلات من: $BACKUP_DIR"
cp "$BACKUP_DIR/app.py.current" app.py 2>/dev/null
cp "$BACKUP_DIR/.replit.current" .replit 2>/dev/null
cp "$BACKUP_DIR/requirements.txt.current" requirements.txt 2>/dev/null
echo "✅ تمت الاستعادة"
