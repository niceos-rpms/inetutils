Name:           inetutils
Version:        2.6
Release:        2%{?dist}
Summary:        A collection of basic network utilities
Summary(ru):    Набор базовых сетевых утилит
License:        GPL-2.0-or-later
URL:            https://ftp.gnu.org/gnu/inetutils
Source0:        https://ftp.gnu.org/gnu/inetutils/inetutils-%{version}.tar.xz

Patch0:         fd702c02.patch
Patch1:         ccba9f74.patch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

%description
GNU inetutils is a collection of common network utilities, such as telnet, ftp,
ping, and others. These tools are used for a variety of basic network tasks,
including remote connections, file transfers, and network diagnostics.

%description -l ru
inetutils — набор сетевых утилит, включающий такие инструменты, как telnet, ftp,
ping и другие. Эти утилиты используются для выполнения различных сетевых задач,
таких как удалённое подключение, передача файлов и диагностика сетевых
соединений.

%prep
%autosetup -p1

%build
sed -i 's/def HAVE_TERMCAP_TGETENT/ 1/' telnet/telnet.c
%configure --prefix=/usr         \
           --bindir=/usr/bin     \
           --localstatedir=/var  \
           --disable-logger      \
           --disable-whois       \
           --disable-rcp         \
           --disable-rexec       \
           --disable-rlogin      \
           --disable-rsh         \
           --disable-servers

%make_build

%install
%make_install

install -d %{buildroot}%{_sbindir}
mv -v %{buildroot}/usr/{,s}bin/ifconfig

%check
%make_build check

%files
%defattr(-,root,root)
%exclude %{_infodir}/dir
%{_infodir}/*
%{_mandir}/man1/*
%{_bindir}/dnsdomainname
%{_bindir}/ftp
%{_bindir}/hostname
%{_bindir}/ping
%{_bindir}/ping6
%{_bindir}/talk
%{_bindir}/telnet
%{_bindir}/tftp
%{_bindir}/traceroute
%{_sbindir}/ifconfig

%changelog
* Wed Feb 25 2026 NiceOS Team <niceos@ncsgp.ru> - 2.6-2
- CVE-2026-24061
* Wed Jan 07 2026 NiceOS Team <niceos@ncsgp.ru> - 2.6-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
