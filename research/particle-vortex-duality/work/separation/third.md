# 只给三个轴向频率时的全旋转离点极限

**条件定理，研究推导待复核。** 三维最近邻零场自由 XY，$0<b_R\le\beta_\chi$，$R\to\infty$。用[三个轴向动量](sextic.md)的 $k_b,x_R,D_s(R)$。只要求
$$
                       \sup_R R D_3(R)<\infty .                            \tag{1}
$$
定义紧化质量半轴上的正测度
$$
    \eta_R=(\lambda\mapsto M=\sqrt{\lambda/x_R})_*
              \left[R\left(\frac{x_R}{x_R+\lambda}\right)^3 d\sigma_b(\lambda)\right].
$$
沿任一 $\eta_R\Rightarrow\eta$ 的列，置 $d\rho(M)=(1+M^2)^3 d\eta(M)$ 于有限部分。则
$$
   \boxed{\quad
      R^4 K_{ij}(\lfloor RX\rfloor)
         \longrightarrow
          \int_{[0,\infty)}
             (\partial_i\partial_j-\delta_{ij}\Delta)
                       \frac{e^{-M|X|}}{4\pi|X|}\,d\rho(M)
                       \qquad (X\ne0).
      \quad}                                                               \tag{2}
$$
按键中点取整，离原点局部一致，含任意固定阶的重标差分。对角接触项未在此式中指定。比[两频率情形](../current/subtraction.md#收敛和一次减除)再少一阶质量矩的可积性，仍排除了离点核的全部各向异性。

若实际 $R m_{\rm ax}(b_R)\to\mu>0$，则 $\inf\operatorname{supp}\rho=2\mu$，并有[阈值质量矩阵 (1)](aperture.md)，不需要磁可见性或柱界。确实由[点态式 (1)](sextic.md)和 (1)，$R^4N(l)\le C(R/l)^9$ 于 $1\le l\le R$，足以用[真空流阈值](front.md)。同一条件也给[带荷角片紧性](compact.md)。只检验一枚体窗的三个倍率见[三尺度比较](three-scale.md)。

## 层和看见正质量的标量系数

按[离点选尺度](sextic.md#选择反设尺度)的紧性步骤，这里直接用 $L=R,\ a=1/R$，不作反设。每份实际角流聚点 $C=-\lim R^4K$ 满足[质量壳多项式](octave.md#每个质量的多项式)的全部条件，唯独切向层和未必为零。增长为 $O(|X|^{-9}+|X|^{-3})$。用该页的 $M,m=M^2,\sigma,W_M,g$ 和 $a,b,c,d,e,f$，后六项是多项式系数。

沿第一轴求第三分量的切向层和，原格的[层公式 (4)](../current/difference.md#一层只漏掉库仑项)给
$$
           \int_{\mathbb R^2}C_{33}(t,y)\,d^2y
                        =\frac12\int M e^{-tM}\,d\rho(M) .                  \tag{3}
$$
左端由三次远端界传入极限。右端在 $\eta_R$ 上的核为
$$
       R\tanh(E/2)e^{-\lfloor tR\rfloor E}(1+M^2)^3,\qquad
                 2\sinh(E/2)=\sqrt{x_R}\,M .
$$
它在紧化轴上一致趋于 $\frac12 M e^{-tM}(1+M^2)^3$，无穷端取零。对 $E\le1$ 用 $R E\asymp M$，$E>1$ 时大指数吸收一切固定幂。

到[两法向约束](octave.md#对称和两个法向的约束)为止，$e=0,a\le0,d\ge0,f=d/2$ 仍成立。这几项只用高动量的最高幂和 $z=0$ 的平面块。在第一图取第三分量的零动量近似恒等核，正性和 Fatou 给
$$
        (2\pi)^2\int_{M>0} (-a) M e^{-tM}\,d\sigma(M)
                          \le\frac12\int M e^{-tM}\,d\rho(M).
$$
乘 $t^6$ 在 $0<t<1$ 上积分，得
$$
                         \int_{M\ge1} (-a) M^{-6}\,d\sigma(M)<\infty.       \tag{4}
$$
所有固定质量紧段上的系数可积，见[球面积分后的系数界](octave.md#每个质量的多项式)。

## 九次增长的最高项

在 $M>0$ 上有
$$
             |b|/M^4+|c|/M^2\le C(d+(-a)/M^6).
$$
事实上按 $\zeta/M$ 作变量并把 $W$ 除以 $M^8$，这些就是单位质量曲面上的相应系数。坐标与面对角的半正定条件形成闭锥。若不等式失败，按左端归一再取极限，得到单位曲面上 $a=d=0$ 但 $b,c$ 不全为零。这违反[两法向的 (5)](octave.md#对称和两个法向的约束)。

另有 $\int d\,d\sigma<\infty$。在第一图的第三分量，实际位移 $r e_1$ 的逐质量读数非负。乘 $r^9$ 后令 $r\downarrow0$，固定质量的极限是 $c_1 d$，$c_1>0$。可由[同键面计算](octave.md#同键面的一个方向)把角改为零，八次项系数为正的常数乘 $H_8(0)-P_8(0)$。总量由九次增长界控制，Fatou 即得。

因此在同键面沿 $\pi/8$，$r^9 C_{33}$ 可以逐质量取 $r\downarrow0$。确实每个 $2l$ 阶导数乘 $r^9$ 后受 $C_l r^{8-2l}e^{-Mr/2}$ 控制，$1\le l\le4$。当 $M\ge1$ 时以 $M^{2l-8}$ 替代幂，乘系数后的可积性由 (4) 和 $d$ 可积给出。固定紧段直接用系数界。于是
$$
           \lim_{r\downarrow0} r^9 C_{33}
                 (r\cos(\pi/8),r\sin(\pi/8),0)
                      =-c_2\int d\,d\sigma,\qquad c_2>0 .
$$
按同键面逐点非负，必有 $d=0$ 几乎处处。此时 $c$ 的项是唯一可能的六次最高项。在 $y=z<0$ 的第一图和 $x=y>0$ 的面对角图上，$W_{33}$ 的该项最高部分为 $cxyz$，两个方向的 $xyz$ 异号，故 $c=0$。令 $z=0$，两个方向的 $xy$ 也异号，故 $b=0$。得到
$$
                      W_M(\zeta)=a(\zeta\zeta^{\mathsf T}-M^2 I).
$$
由[逐质量公式 (3)](octave.md#每个质量的多项式)，$-C$ 已有 (2) 的形式，暂用 $d\rho'=8\pi^2(-a)d\sigma$。对第三分量作平面积分，正时间的绝对可积和换序由 (4) 与局部可积性保证。代入 (3) 后按 Laplace 唯一性，$\rho'=\rho$ 于 $(0,\infty)$。

## 零质量

仍用[零轴相减](sextic.md#两根轴消去最后一项)的 $\varphi,\psi$。在频率侧，
$$
       R\int\varphi(p) k_b(p/R)\,dp
                \longrightarrow
        \int\left(\int\varphi(p)\frac{p^2}{p^2+M^2}\,dp\right)d\rho(M).
$$
确实令 $x(p/R)/x_R$ 换为 $p^2$，相对误差 $O(R^{-2})$，乘 $R$ 后因 $k_b$ 一致有界仍可略去。括号乘 $(1+M^2)^3$ 在紧化轴连续，因消矩在无穷点为零。另一方面，在空间侧把 $R$ 乘原格和传给 $-C_{00}$ 与 $\psi(X_1)-\psi(X_0)$ 的积分。对 $M>0$ 由 Yukawa 公式得到上式同一内核，换序在 $M\ge1$ 用原点十四阶消失和 (4)，小质量用统一三次远端界。对 $M=0$，由[球面对数积分 (8)](../current/difference.md#两根轴排除库仑项)所得内核恰为一。故同一极限在空间侧为 $\rho'$ 的积分。由正质量处已经相同可得零原子也相同，证 (2)。
