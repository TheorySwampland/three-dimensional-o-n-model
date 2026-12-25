# 在固定剂量处，任意开区内的小圈重抽代价都发散

**研究推导，待复核。** 取三维最近邻球面铁磁模型、固定有限整数 $N\ge3$、[偶周期磁化率端点](../../continuity/endpoint.md)、W 及可积二荷的纯牛顿纪录。设 $G(x)=1/|x|$、$\alpha=1/\sqrt2$、$\kappa=N/2$。这里改进[初始强度的删圈检验 (2)](../cascade/thinning.md#原强度处已经发散)，并给出只重抽一根实轴磁窗的有界测试。两种读数均使用强度 $\kappa$ 的同一份原模型，删去一枚圈后重新平衡。以下 $\lim_R$ 先送偶周期热力学极限，再送格距。没有内极限时用相继的上、下极限。

## 一次占用的长圈

采用[小圈方差](../cascade/tiny.md)的记号。写
$$
   \tau=\frac1{m_R}\sum_i T_i\delta_{i/R},\qquad m_R=R^3 b_R,\qquad
   d\mu_R(T)=\kappa\,\frac{B(\mathbf1-T)}{B(\mathbf1)}\,d\mathcal L(T),
            \qquad d\mu_*(\tau)=\kappa\, d\mathcal L_*(\tau).
$$
$\mathcal L_*$ 是势核 $\alpha G$ 的布朗无根圈，含规定的时间单位。$T$ 是某一枚圈在各点用去的实际平方半径。仍保留其步列在空间中的像，直径 $d(T)$ 用除以 $R$ 的空间单位，有限周期上可用环面距离。固定非负非零光滑紧支窗 $v$，写 $\ell=\tau(v)$。有
$$
    \boxed{\qquad
       \lim_{\delta\downarrow0}\limsup_R
           \int_{\ell\le\delta,\ d(T)\ge d}\ell\,d\mu_R=0
                             \qquad (d>0).
           \qquad}                                                 \tag{1}
$$
这时只取一次占用权，不能直接除掉两访测度中的第二枚标记。

确实，先将一次标记放在一枚非负光滑小窗 $u$ 上，并取与之正距的闭直角盒 $K$。按[根闭迹硬命中 (1)](../plateau/hit.md#命中盒子的常数)，有
$$
  \limsup_R\int \tau(u)\mathbf1_{\{\text{真步列碰到 }K_R\}}\,d\mu_R
       \le \kappa\alpha\int u(y)h_K(y)\,dy
       =\int \tau(u)\mathbf1_{\{\tau(K^\circ)>0\}}\,d\mu_* .
$$
末式从根切开参考圈，取自由与盒外杀死桥的差。首次触盒后立即进入内部是普通布朗正则性，在角点也可用内锥。左边仅保留 $\tau(u)>\delta$ 且 $\tau(K^\circ)>0$ 的部分，按[指定圈](../saturation/loop/palm.md#指定真空表)用两次 $u$ 权取下极限，至少为参考积分的同一部分。可从 $K^\circ$ 内用正光滑窗穷竭，权 $\mathbf1_{\{\tau(u)>\delta\}}/\tau(u)$ 在该处有界且下半连续。于是令 $\delta\downarrow0$，左边以 $\tau(u)\le\delta$ 截取的命中贡献趋零。

将 $v$ 用光滑分割拆成有限份 $0\le u\le v$，各份支撑直径小于 $d/20$。从一份支撑内出发的直径至少 $d$ 的圈须碰到有限个与该支撑正距的实心盒之一，用一圈有正厚度的盒覆盖距离 $d/4$ 的壳即可。且 $\ell\le\delta$ 蕴含 $\tau(u)\le\delta$，合并即得 (1)。

## 有界磁读数

取非负非零光滑紧支磁窗 $f$，其支撑可与 $v$ 相距任意远。令
$$
    F(q)=\left\langle\cos X_R(f)\right\rangle_q,\qquad
    \Delta_T F=F(\mathbf1-T)-F(\mathbf1),
$$
$X_R(f)$ 是实际半径 $\sqrt q$ 上一根实轴的普通磁读数，含 $\sqrt2$。记
$$
        A=\frac\alpha2 e^{-G(f,f)/2}\int v(x)(Gf)(x)^2\,dx>0 .
$$
对每一固定 $d>0$，有
$$
    \boxed{\begin{aligned}
       \lim_{\delta\downarrow0}\lim_R
             \int_{0<\ell\le\delta,\ d(T)<d}
                               \ell\,\Delta_T F\,d\mu_R&=A,\\
       \liminf_R \int_{0<\ell\le\delta,\ d(T)<d}
                          [\Delta_T F]_+^p\,d\mu_R&=+\infty
                          \qquad(1\le p\le2,\ \delta>0).
    \end{aligned}}                                                 \tag{2}
$$
特别可以只在任意预先指定的开区中删圈，且重抽的是该区之外的磁读数。第一行用相继上、下极限即有相同的值。

在未截断的积分中，按[全轴删圈的生成元 (6)](../traceaxis/active.md#时间衰减)，
$$
   \int\ell\,\Delta_T\langle X_R(f)^{2k}\rangle\,d\mu_R
       =-(2k-1)!!\int\sum_{j=1}^k \tau_j(v)\,d\Pi_{k,f}.
$$
$\Pi_{k,f}$ 是 $k$ 条已配对的 $f,f$ 普通桥的未归一测度，$\tau_j$ 用同一时间单位。该式右侧恰等于
$$
      -\left\langle X_R(f)^{2k} D_{XY,R}(v)\right\rangle,\qquad
      D_{XY,R}(v)=\frac1{m_R}\sum_i v(i/R)
                         \left[(s_i^X)^2-(s_i^Y)^2\right].
$$
事实上按[分块卷积](../traceaxis/color.md#一份公共的底层测度)，把这些桥全归还 $X$，真实平方差只增加这些桥的时间，余图的平方差均值由对称性为零。常数项也成立，故在固定有限图按幂级数求和，
$$
            \int\ell\,\Delta_T F\,d\mu_R
                   =-\langle D_{XY,R}(v)\cos X_R(f)\rangle
                          \longrightarrow A.                        \tag{3}
$$
极限用[物理平方的投影](../thickness/square.md#总平方半径为一时)，无迹差在本页单位下是 $\alpha(P_X-P_Y)$，$P_X={:}X^2{:}/2$。对高斯特征函数二次微分即可。

对每个固定 $\delta>0$，在 (3) 左边只保留 $\ell>\delta$，则极限恰为零。事实上用两次 $v$ 标记，再乘有界因子 $\mathbf1_{\{\ell>\delta\}}/\ell$，[指定圈后末图的磁律](../saturation/loop/palm.md#指定真空表)是原高斯律。该结论对有界连续的余图磁测试成立，由各阶矩收敛与高斯矩确定性即知。权的正门槛没有参考原子，由[参考谱 (1)](../cascade/spectrum.md#参考谱与单圈量)。再由 $|\Delta_T F|\le2$ 及 (1)，得 (2) 第一行。

对 $1<p\le2$，令 $q=p/(p-1)\ge2$。按两访极限和上述参考谱，
$$
  \limsup_R\int_{0<\ell\le\delta}\ell^q\,d\mu_R
       \lesssim_v \delta^{q-3/2}\qquad(0<\delta\le1).
$$
因此把 (2) 第一行限制到任意更小门槛 $\epsilon\le\delta$，用 Hölder 即得第二行。$p=1$ 直接提出 $\epsilon$。对 $p=2$，用门槛 $\epsilon$ 得到的下界至少为 $c_{v,f}/\sqrt\epsilon$，然后让 $\epsilon$ 任意小。这里没有把两访问的弱收敛用到 $q<2$ 的负幂权。

## 原强度上的小圈均值

对任意固定 $c>0$ 再取[分色删圈鞅](../cascade/thinning.md#有限图的鞅)中的 $F(q)=g_{\kappa,c}(q)$，仍用同一个 $\ell=\tau(v)$。则
$$
     \boxed{\qquad
       \lim_R D_{\kappa,c}(\mathbf1)
           =\lim_R\int |\Delta_T F|^2\,d\mu_R=+\infty .
             \qquad}                                               \tag{4}
$$
这一式不送 $c\to\infty$。证明用 $h(x)=x(1-e^{-cx})$、$J(q)=\mathbb E_{\kappa,q}^{\circ}\sum_\gamma h(\ell_\gamma)$，故 $\Delta_T F=-\ell-\Delta_T J$。在原图删去一枚指定圈后余下的表就是扣量后的真空表，因此
$$
      \int\ell\,\Delta_T J\,d\mu_R
          =-\int\ell\,h(\ell)\,d\mu_R.
$$
这是总量 $\sum_\gamma\ell_\gamma$ 确定时的协方差恒等式，扣掉了同一圈贡献。对 $\ell>\delta$ 固定截取上述左侧，极限为零，因为 $h(x)/x^2$ 有界连续地延拓到零，两枚不同指定圈的两访律趋于乘积。于是
$$
      \lim_{\delta\downarrow0}\lim_R
          \int_{0<\ell\le\delta}\ell\,\Delta_T F\,d\mu_R
                    =\int\ell\,h(\ell)\,d\mu_*>0.
$$
右端用一次额外时间矩保证一致可积。再用与 (2) 第二行相同的估计，即得 (4)，而且只保留 $\ell\le\delta$ 及正部也发散。此处 $F$ 依图而无统一有界性，故未在 (4) 声称还可用 (1) 限制圈的直径。

两个结论说明，在 W 下，给任意小开区内的短圈做小量重抽，都必须保留相当强的非局部回应。本文没有给出排除该回应所需的上界。
