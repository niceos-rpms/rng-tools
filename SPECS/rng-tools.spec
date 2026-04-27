%global debug_package %{nil}

Name:           rng-tools
Version:        5
Release:        1%{?dist}
Summary:        Random number generator tools
Summary(ru):    Инструменты для работы с генераторами случайных чисел

License:        GPL-2.0-or-later
URL:            https://sourceforge.net/projects/gkernel/
Source0:        https://downloads.sourceforge.net/project/gkernel/rng-tools/5/rng-tools-5.tar.gz
Source1:        rngd.service

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      x86_64

BuildRequires:  systemd

Requires:       systemd

%description
rng-tools is a set of utilities related to random number generation in the Linux
kernel. It provides rngd (a daemon that can feed entropy from hardware RNG
devices) and rngtest (a tool to test the quality of randomness).

%description -l ru
rng-tools — набор утилит для работы со случайными числами в ядре Linux. Пакет
включает rngd (демон для передачи энтропии от аппаратных генераторов случайных
чисел) и rngtest (утилиту для проверки качества случайных данных).

%prep
%autosetup

%build
%configure
%make_build

%install
%make_install

mkdir -p %{buildroot}%{_libdir}/systemd/system
install -p -m 0644 %{SOURCE1} %{buildroot}%{_libdir}/systemd/system/

%check
%make_build check

%post
/sbin/ldconfig
%systemd_post rngd.service

%preun
%systemd_preun rngd.service

%postun
/sbin/ldconfig
%systemd_postun_with_restart rngd.service

%files
%{_libdir}/systemd/*
%{_bindir}/rngtest
%{_sbindir}/rngd
%{_mandir}/*

%changelog
* Sun Jan 11 2026 NiceOS Team <niceos@ncsgp.ru> - 5-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
