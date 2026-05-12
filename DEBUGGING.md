# Infrastructure Troubleshooting Log: Research Assistant CLI

This document tracks the resolution of network and security hurdles encountered during the deployment of local LLM orchestration (Ollama/Gemma 4) on Windows systems.

## 1. Network Resolution Errors
**Error:** `lookup registry.ollama.ai: no such host`
- **Logic:** Failure in the local DNS handshake preventing the terminal from resolving the Ollama registry IP.
- **Solution:** Manually updated DNS server assignments to Google Public DNS (`8.8.8.8` / `8.8.4.4`) and executed `ipconfig /flushdns`.

## 2. Security & SSL Handshake Failures
**Error:** `x509: certificate signed by unknown authority`
- **Logic:** Local network filters or firewalls intercepting traffic and presenting unrecognized SSL certificates.
- **Solution:** Bypassed strict verification by setting the temporary environment variable:
  `$env:OLLAMA_SSL_SKIP_VERIFY="true"`

## 3. Persistent Process Locks (Zombie Processes)
**Error:** `Fail to create file handle: The process cannot access the file`
- **Logic:** A "Ghost" process holding a lock on the `cursor.exe` or `ollama.exe` binary.
- **Solution:** Forcefully terminated the process tree via PowerShell:
  `Stop-Process -Id <PID> -Force` or `taskkill /F /IM "cursor.exe" /T`

## 4. Cache Corruption & File System Errors
**Error:** `The system cannot find the file specified (partial-0)`
- **Logic:** Interrupted downloads resulting in corrupted SHA-256 blobs that Ollama cannot automatically resume or delete.
- **Solution:** Performed a "Deep Clean" by manually purging the `~\.ollama\models\blobs` directory and restarting the Ollama service.
