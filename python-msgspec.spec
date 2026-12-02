%undefine _debugsource_packages

Name:		python-msgspec
Version:	0.22.0
Release:	2
Summary:	Fast serialization and validation (JSON, MessagePack, YAML, TOML)
License:	BSD-3-Clause
Group:		Development/Python
URL:		https://github.com/msgspec/msgspec
Source0:	https://files.pythonhosted.org/packages/source/m/msgspec/msgspec-%{version}.tar.gz
BuildSystem:	python
BuildRequires:	python
BuildRequires:	pkgconfig(python)
BuildRequires:	python%{pyver}dist(pip)
BuildRequires:	python%{pyver}dist(setuptools)
BuildRequires:	python%{pyver}dist(setuptools-scm)
BuildRequires:	python%{pyver}dist(wheel)

%build -p
export SETUPTOOLS_SCM_PRETEND_VERSION=%{version}

%description
High-performance serialization library with a C core. Used by
Unsloth Zoo for checkpoint / metadata handling.

%files
%doc README.md
%license LICENSE
%{python_sitearch}/msgspec
%{python_sitearch}/msgspec-*.*-info
