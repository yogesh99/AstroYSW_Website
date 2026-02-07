"""Application package initializer.

Keep this file lightweight to avoid side effects when importing the
`app` package (uvicorn imports the package before the module). The
FastAPI instance should be created in `app.main` only.
"""

__all__ = [
	"routers",
	"services",
	"models",
	"db",
	"schemas",
	"core",
	"workers",
]