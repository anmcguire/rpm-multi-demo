Name:           hello-world
Version:        1.0.0
Release:        1%{?dist}
Summary:        A simple Hello World script
License:        MIT
BuildArch:      noarch
Source0:        %{name}-%{version}.tar.gz

%description
Installs a simple hello-world command in /usr/bin.

%prep
%setup -q

%install
install -D -m 0755 hello.sh %{buildroot}%{_bindir}/hello-world

%files
%{_bindir}/hello-world

%changelog
* Mon Dec 14 2026 Your Name <you@example.com> - 1.0.0-1
- Initial package
