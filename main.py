def main(host: str, port: int, ssl: bool):
    from app.app import app
    import uvicorn

    if ssl:
        from utils.ssl_generate import generate_certificate
        key_filename_path, cert_filename_path = generate_certificate()
        uvicorn.run(app, host=host, port=port, ssl_keyfile=key_filename_path, ssl_certfile=cert_filename_path)
    else:
        uvicorn.run(app, host=host, port=port)


if __name__ == '__main__':
    main(host="0.0.0.0", port=8000, ssl=False)
