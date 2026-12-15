Name:           sys-info
Version:        1.0.0
Release:        1%{?dist}
Summary:        Prints basic host and OS information
License:        MIT
BuildArch:      noarch
Source0:        %{name}-%{version}.tar.gz

%description
Installs a lightweight sys-info command in /usr/bin.

%prep
%setup -q

%install
install -D -m 0755 sys-info.sh %{buildroot}%{_bindir}/sys-info

%files
%{_bindir}/sys-info

%changelog
* Mon Dec 14 2026 Your Name <you@example.com> - 1.0.0-1
- Initial package
