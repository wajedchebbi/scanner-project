from guess_service import guess_service
from reverse_dns import reverse_dns

def print_report(results):
    for ip, entries in results.items():
        name = reverse_dns(ip)
        print(f"\nHost: {ip} ({name if name else 'no DNS'})")
        print("-" * 40)
        for e in entries:
            service = guess_service(e['port'], e['banner'])
            banner = (e['banner'] or "")[:50]
            print(f"{e['port']:>5} | {service} | {banner}")