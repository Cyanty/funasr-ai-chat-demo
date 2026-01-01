import os

from typing import Tuple
from OpenSSL import crypto, SSL
from utils.logger_util import logger


def generate_certificate(
		organization="PrivacyFilter",
		common_name="localhost:8000",
		country="NL",
		duration=(365 * 24 * 60 * 60),
		key_filename="key.pem",
		cert_filename="cert.pem",
		force=False) -> Tuple[str, str]:
	key_filename_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), key_filename)
	cert_filename_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), cert_filename)
	if not force:
		if os.path.exists(key_filename_path) or os.path.exists(cert_filename_path):
			logger.info("SSL certificate already exists. Use --force to overwrite.")
			return key_filename_path, cert_filename_path

	k = crypto.PKey()
	k.generate_key(crypto.TYPE_RSA, 4096)

	cert = crypto.X509()
	cert.get_subject().C = country
	cert.get_subject().O = organization
	cert.get_subject().CN = common_name
	cert.gmtime_adj_notBefore(0)
	cert.gmtime_adj_notAfter(duration)
	cert.set_issuer(cert.get_subject())
	cert.set_pubkey(k)
	cert.sign(k, 'sha512')

	with open(key_filename_path, "wt") as keyfile:
		keyfile.write(crypto.dump_privatekey(crypto.FILETYPE_PEM, k).decode("utf-8"))
	with open(cert_filename_path, "wt") as certfile:
		certfile.write(crypto.dump_certificate(crypto.FILETYPE_PEM, cert).decode("utf-8"))

	return key_filename_path, cert_filename_path


if __name__ == '__main__':
	a, b = generate_certificate()
	print(a, b)
