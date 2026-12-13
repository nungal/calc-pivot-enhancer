
"""Communication bridge between Python and LibreOffice."""

import uno


def connect_to_libreoffice():
    """Establish a connection to a running LibreOffice instance."""

    local_context = uno.getComponentContext()

    resolver = local_context.ServiceManager.createInstanceWithContext(
        "com.sun.star.bridge.UnoUrlResolver",
        local_context)

    context = resolver.resolve(
        "uno:socket,host=localhost,port=2002;"
        "urp;StarOffice.ComponentContext"
    )

    desktop = context.ServiceManager.createInstanceWithContext(
        "com.sun.star.frame.Desktop",
        context
    )

    return desktop


if __name__ == "__main__":
    try:
        desktop = connect_to_libreoffice()
        print("SUCCESS: Connected to LibreOffice!")
    except Exception as error:
        print(f"Connection failed: {error}")
        raise SystemExit(1)

