# 正半径上的相对小量消去全部质量形式差

**条件定理，研究推导待复核。** 取三维自由 XY 在 $\beta_\chi$ 的[非零全格距磁极限 W](../normalization.md)。采用[正半径的闭形式](../modular/pencil.md)及[远置两枚楔算子](../modulus/spectator.md)。用 $\mathcal M$ 表磁楔代数，$p=P_v,\ H=P_u,\ k=P_y,\ R=\widehat R$，在 $p>0$ 上有
$$
      H=(k^2+\mathsf M^2)/(4p),\qquad
      Y=-i\partial_k,\qquad x=\log R\quad(R>0).
$$
$P$ 表 $S_t=e^{-itP}$ 中的重数伸缩生成元，在 $R>0$ 上为 $-i\partial_x$，在 $R=0$ 上只用伸缩群定义它。以下用 $C$ 表算子笔的常数项。

## 从一次变换到全局对易

给定酉 $Z$，保持真空、将 $\mathcal M$ 共轭到自身，且与 $p,k,R,S_t$ 强交换。在 $p,R>0$ 上设 $Z$ 只作用于 $\mathcal V$，并且 $Z,Z^*$ 都保持 $\mathcal D=\operatorname{Dom} C^{1/2}$ 及一次项 $B$ 的形式。只要求
$$
       C[Zw]\le(1+\epsilon)C[w]+K_\epsilon\|w\|^2
                         \quad(w\in\mathcal D,\ \epsilon>0).         \tag{1}
$$
则 $Z$ 保持 $\operatorname{Dom} H^{1/2}$ 向内，且 $H[Z\xi]\le H[\xi]$。若 $Z^*$ 也满足 (1)，则 $Z$ 与 $H,\mathsf M$ 强交换。这里的 $K_\epsilon$ 只需逐个有限，未要求 $Z$ 保持零半径的质量边界条件。

特别地，令 $B/2=b$ 采用[弱交换子引理](operator.md)得到的自伴算子，若该文 (2) 成立，则**全阶磁核共形**。确实 [M5–7 的漂移](../modulus/criterion.md#同一个楔自同构群)给 $Z_t$，在正半径上为 $e^{-itb}$，在零径上为标签的反向伸缩。因此所有 $Z_t$ 满足上述条件，$Z_t$ 与 $\mathsf M$ 强交换。此处未要求 $C$ 与 $b$ 已对易。由 [M7 的零端](../modulus/criterion.md#强交换与零端)和[一次压缩](../modulus/criterion.md#回到一枚磁分量)，$\ker R\subset\ker\mathsf M$，$b$ 的谱律在一次压缩上是同一偶概率。一次实边向量 $u(\tau)$ 属于 $\mathcal D$，由 $b:\mathcal D\to\mathcal V$ 的界可取一阶矩，故 $B[u(\tau)]=0$ 几乎处处。再用[高频下界](../modulus/approximation.md#保留两项平方)消去整锥缺损。本页没有从 W 证明 (1) 或弱交换子界。

## 在正半径留白处付一次伸缩导数

记 $m[\eta]=\|\mathsf M\eta\|^2$。先对 $\eta\in\operatorname{Dom}\mathsf M\cap\operatorname{Dom}P$，支在 $a\le R\le A$，$0<a<A<\infty$。令 $h=R^{-1}\eta$，则
$$
          m[\eta]=\int_{\mathbb R} A_\tau[\widehat h(\tau)]\,d\tau ,
          \qquad A_\tau[w]=\tau^2\|w\|^2+\tau B[w]+C[w].
$$
由 $|B[w]|\le2\|w\|\sqrt{C[w]}$，有 $C[w]\le 2A_\tau[w]+2\tau^2\|w\|^2$。将 (1) 用在每一频率，$Z$ 保持 $B$ 和 Hilbert 范数，故
$$
 \boxed{\quad
       m[Z\eta]\le (1+2\epsilon)m[\eta]
                 +2\epsilon\|P R^{-1}\eta\|^2
                 +K_\epsilon\|R^{-1}\eta\|^2 .
       \quad}                                                      \tag{2}
$$
左侧的域由[闭包和紧支撑](../modular/pencil.md#闭包和紧支撑)给出。这里保留 $P$，没有从质量能量有限推出该导数存在。

取光滑 $g:[0,\infty)\to[0,\pi/2]$，在 $[0,1]$ 取零，在 $[2,\infty)$ 取 $\pi/2$，令 $\chi_a=\sin g(R/a)$。对 $\zeta\in\operatorname{Dom}\mathsf M$ 有
$$
                 m[\chi_a\zeta]\le m[\zeta]+c a^{-2}\|\zeta\|^2 .   \tag{3}
$$
确实，与 $\psi_a=\cos g(R/a)$ 的能量相加，$\chi_a^2+\psi_a^2=1$ 使多出的一项恰是 $\Gamma_{\chi_a}+\Gamma_{\psi_a}$，两者由[局部相位 (2)](../modular/pencil.md#局部相位的精确系数)上盖。对 $\zeta$ 另属 $\operatorname{Dom}P$，有
$$
        \|P R^{-1}\chi_a\zeta\|
             \le c a^{-1}(\|P\zeta\|+\|\zeta\|).
$$
因为 $R^{-1}\chi_a$ 及其 $x$ 导数均由 $c/a$ 上盖，且在 $R=0$ 取零。先多乘 $\psi_A$，$A>2a$，(3) 再付 $c/A^2$，伸缩导数的上界只改常数。将 (2) 作用在双截断，再取 $A\to\infty$ 和下半连续性，得到
$$
        m[Z\chi_a\zeta]\le (1+2\epsilon)m[\zeta]
                  +c\epsilon a^{-2}\|P\zeta\|^2
                  +c_\epsilon a^{-2}\|\zeta\|^2 .                   \tag{4}
$$
以下也用到 $p,k$ 的直积分版本。

## 在距离 $d$ 的乘积上控制导数

选中心化、支在楔内有界区域的有界算子 $X$，先假设它关于时空平移、Lorentz 变换及伸缩在算子范数光滑。这些算子的真空向量在真空正交补稠密。具体地，在有界局部算子上对这些变换作恒等元附近的光滑紧支卷积，积分可在弱算子拓扑取，核对群参数的 $L^1$ 光滑性即给算子的范数光滑性。取起始局部区域的闭包在楔内，支撑足小时仍在同一楔内。卷积逼近在真空向量上收敛，结合楔循环性和局部穷竭即得。

写 $X_d=T_y(d)XT_y(-d)$，$\xi_d=XX_d\Omega$。固定 $0<\kappa<1$，以 $E=\mathbf1_{[\kappa,\kappa^{-1}]}(p)$ 截取频带。则
$$
                 \|P E\xi_d\|\le c_{X,\kappa}(1+d),\qquad d\ge1 .   \tag{5}
$$
为证此式，用[几何伸缩](../modulus/dilation.md#结论) $G_t:(u,v,y)\mapsto(e^{2t}u,v,e^t y)$ 的生成元 $J=L_Y-P$，其中 $L_Y=(Yk+kY)/2$。用[零向旋转](../coboundary/order.md#稳定截锥的变换) $N_s$ 的生成元 $N=2pY$。由
$$
       G_t T_y(d)G_{-t}=T_y(e^t d),\qquad
       U(N_s) T_y(d)U(N_s)^*=T_y(d)T_v(2sd)
$$
得 $\|J\xi_d\|+\|N k\xi_d\|+\|kN\xi_d\|\le c_X(1+d)$。确实，在 $XX_d$ 上对共轭作用求导，单独平移的导数不增加 $d$ 的次数。一次伸缩或一次零向旋转至多多付一份 $d$，余下内层导数只打在固定的光滑 $X$ 上。$E$ 与这三个生成元均强交换，在该段 $L_Y=(Nk+kN)/(4p)$，故得 (5)。

对 $\zeta=E\xi_d$ 用 (4)，按 $H=(k^2+\mathsf M^2)/(4p)$ 乘 $1/(4p)$ 后积分，$k^2$ 项只降。置 $a=\delta d$，$\delta>0$ 固定，得
$$
         H[Z\chi_a E\xi_d]\le(1+2\epsilon)H[\xi_d]
               + c_{X,\kappa}\epsilon\delta^{-2}
               + c_{X,\kappa,\epsilon}(\delta d)^{-2}.               \tag{6}
$$
这里 $H[V]=\|H^{1/2}V\|^2$。分离距离的一次导数费用正好由半径下界吸收。

## 取回能量

由[远置乘积的两原子分离](../modulus/spectator.md#两原子分离迫使半径放大)，
$$
       \lim_{\kappa\downarrow0}\lim_{\delta\downarrow0}
       \limsup_{d\to\infty}\|\xi_d-\chi_{\delta d} E\xi_d\|=0 .      \tag{7}
$$
用到的是该证明中的线性下界 $R\ge c d$ 在任意高的概率上成立，$c>0$ 可依赖所给误差。$p$ 的极限分布是两份正频率律的卷积，紧且无零原子。

由[横向聚簇 (3)](../modulus/spectator.md#横向分离的两个楔算子)，$H$ 在 $\xi_d$ 及 $Z\xi_d$ 的谱测度分别弱趋于其在 $X\Omega$ 及 $ZX\Omega$ 的谱测度的自卷积。这里 $Z$ 与横移交换且保持楔，故第二份也是固定楔算子 $ZXZ^*$ 的远置乘积。第一份的均值亦收敛，因为 $[H,T_y(d)]=0$，光滑性给 $\sup_d\|H\xi_d\|<\infty$。第二份先只取有界连续测试 $\min(H,L)$，$L<\infty$。用 (7) 把 $Z\xi_d$ 换成 $Z\chi_{\delta d}E\xi_d$，误差至多 $2L\|X\|^2\|\xi_d-\chi_{\delta d}E\xi_d\|$。对替换后的测试用 (6)。依次送 $d\to\infty,\ \epsilon\downarrow0,\ \delta\downarrow0,\ \kappa\downarrow0$，最后送 $L\to\infty$，得
$$
       2\|X\Omega\|^2 H[ZX\Omega]
                  \le 2\|X\Omega\|^2 H[X\Omega] .
$$

所选 $X\Omega$ 的线性空间是 $H^{1/2}$ 在真空正交补上的核心。事实上，对其中每个向量以支在小正时间的光滑紧支概率核平均 $e^{itH}$。正时间保持在楔内，所得仍为同类光滑局部算子的向量。对固定核，此平均从 Hilbert 空间有界映到 $H^{1/2}$ 图域。因而全空间任意向量的这种平均都在上述核心的图闭包内，取向量时限于真空正交补。对图域中的向量再令核逼近零时刻即得。故由闭性 $H[Z\xi]\le H[\xi]$ 对完整图域成立。$Z^*$ 也满足条件时取回等号，极化及 $p,k$ 的强交换给结论。
