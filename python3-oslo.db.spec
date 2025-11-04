#
# Conditional build:
%bcond_without	doc	# Sphinx documentation
%bcond_without	tests	# unit tests

Summary:	Oslo Database library
Summary(pl.UTF-8):	Biblioteka Oslo Database
Name:		python3-oslo.db
Version:	17.4.0
Release:	1
License:	Apache v2.0
Group:		Libraries/Python
#Source0Download: https://pypi.org/simple/oslo.db/
Source0:	https://files.pythonhosted.org/packages/source/o/oslo.db/oslo_db-%{version}.tar.gz
# Source0-md5:	5c32076002da1b1cda1bb36529342655
URL:		https://pypi.org/project/oslo.db/
BuildRequires:	python3-modules >= 1:3.9
BuildRequires:	python3-pbr >= 6.1.1
BuildRequires:	python3-setuptools
%if %{with tests}
BuildRequires:	python3-aiosqlite
BuildRequires:	python3-alembic >= 0.9.6
BuildRequires:	python3-debtcollector >= 1.2.0
BuildRequires:	python3-fixtures >= 3.0.0
BuildRequires:	python3-oslo.config >= 5.2.0
BuildRequires:	python3-oslo.context >= 2.19.2
BuildRequires:	python3-oslo.i18n >= 3.15.3
BuildRequires:	python3-oslo.utils >= 3.33.0
BuildRequires:	python3-oslotest >= 3.2.0
BuildRequires:	python3-sqlalchemy >= 1.4.0
BuildRequires:	python3-stestr >= 2.0.0
BuildRequires:	python3-stevedore >= 1.20.0
BuildRequires:	python3-testresources >= 2.0.0
BuildRequires:	python3-testscenarios >= 0.4
BuildRequires:	python3-testtools >= 2.2.0
%endif
BuildRequires:	rpm-pythonprov
BuildRequires:	rpmbuild(macros) >= 1.714
%if %{with doc}
BuildRequires:	python3-alembic >= 0.9.6
BuildRequires:	python3-openstackdocstheme >= 2.2.0
BuildRequires:	python3-oslo.config >= 5.2.0
BuildRequires:	python3-oslo.i18n >= 3.15.3
BuildRequires:	python3-oslo.utils >= 3.33.0
BuildRequires:	python3-reno >= 3.1.0
BuildRequires:	python3-sqlalchemy >= 1.4.0
BuildRequires:	python3-sphinxcontrib-apidoc >= 0.2.0
BuildRequires:	python3-stevedore >= 1.20.0
BuildRequires:	sphinx-pdg-3 >= 2.0.0
%endif
Requires:	python3-modules >= 1:3.9
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
The oslo db (database) handling library, provides database
connectivity to different database backends and various other helper
utils.

%description -l pl.UTF-8
Biblioteka oslo db to biblioteka do obsługi baz danych, zapewniająca
łączność z różnymi backendami baz danych oraz różne inne narzędzia
pomocnicze.

%package apidocs
Summary:	API documentation for Python oslo.db module
Summary(pl.UTF-8):	Dokumentacja API modułu Pythona oslo.db
Group:		Documentation

%description apidocs
API documentation for Python oslo.db module.

%description apidocs -l pl.UTF-8
Dokumentacja API modułu Pythona oslo.db.

%prep
%setup -q -n oslo_db-%{version}

%build
%py3_build

%if %{with tests}
stestr-3 run
%endif

%if %{with doc}
PYTHONPATH=$(pwd) \
sphinx-build-3 doc/source doc/build/html
%endif

%install
rm -rf $RPM_BUILD_ROOT

%py3_install

%{__rm} -r $RPM_BUILD_ROOT%{py3_sitescriptdir}/oslo_db/tests

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc AUTHORS ChangeLog README.rst
%{py3_sitescriptdir}/oslo_db
%{py3_sitescriptdir}/oslo.db-%{version}-py*.egg-info

%if %{with doc}
%files apidocs
%defattr(644,root,root,755)
%doc doc/build/html/{_static,contributor,install,reference,user,*.html,*.js}
%endif
