# 在磁柱配准处，磁速度至多为横向的近二次加带正幂的速度

**研究推导，待复核。** 固定三维临界自由 XY 的任一不动磁聚点 $P$。用[实际整步](integrate.md)及[同一原格表的固定柱变分](letter.md)。取固定 $0<\epsilon<1/4$，另取任意固定 $K_0>3$。以下允许非磁三次正底，磁重数任意。记 $s_t=e^{-t^\beta}$，$0<\beta<\xi/2$，$w=H_\nu(t)+s_t$。$p_j$ 是同一条等比轴时刻 $t+j\ell$ 的实际字母律，$\ell=\log b$，$q=q_P$。

## 结论

取 $1<\rho<2$ 充分接近一，$d=d(p_0,q)$ 为[半宽四次折扣的混合距离](../precision/input.md#共同上盖)。令 $f_i$ 为在 $P$ 检测磁三次层的 $r_P$ 个实柱。设 $t\to\infty$，实际磁律趋于 $P$，且
$$
             \max_i|(p_0-q)f_i|\le C
                               \big(|P_{\rm m}v(t)|+w\Delta+w^2\big).
                                                                    \tag{1}
$$
$\Delta=\|(1-\Pi)\mathbf Z_t\|_{\eta_a}$ 是取定的完整偏移表的非中性距离，包括[两向坐标所需的扩充](scalar.md)。设 $R_0$ 为下述有限组正反真空坐标 $|r_O^\pm(t)|$ 的最大值。存在固定 $\tau>0$，使
$$
 \boxed{\begin{aligned}
      |P_{\rm m}v(t)|&\le C\left(R_0^{2-\epsilon}
                               +w(\Delta+w)^\tau+(\Delta+w)^{K_0}\right),\\
                d&\le C(\Delta+w)^{1+\tau},\\
                w&\le C(\Delta+s_t).
 \end{aligned}}                                                       \tag{2}
$$
特别在磁秩一，若 $q f_1$ 位于 $p_0 f_1$ 和 $p_1 f_1$ 之间，就有 (1)。这是[柱的一步式 (1)](letter.md#冻结公式)的直接后果，并不要求真实方向同号穿越很多步。在磁秩零，(1) 为空条件。

列明参数次序。先取[有限柱检测的附加幂](product.md#结论)中的 $\eta>0$ 满足 $2/(1+\eta)>2-\epsilon/4$。对 $1<\rho<1+\eta/4$ 共同预选所需的外传递幂及正反坐标。确实[单次比较](product.md#只作一次整盒比较)中的 $x,y$ 可以只看 $\eta$ 及固定折扣取小，$10$ 次余项的门槛同样共同。再合入[真边缘的非磁列](small.md)只需固定小精度的高带，后者与本页的目标 $2-\epsilon$ 无关。所有带及操作固定后选取充分大的表倍率和字母倍率。于是[去掉负幂 (1)](integrate.md#结论)的正数 $\theta$ 已固定，可将 $\rho-1$ 取得小于 $\theta/4$ 并满足该页的另一个要求。以后取 $1<\gamma<\rho$ 任意接近 $\rho$，不改变规则或高带。真实速度的包络指数最后取小。

## 共同对数窗

取 $Y=|P_{\rm m}v(t)|$，置
$$
           z=d+\Delta+w,\qquad \mathscr L=\log(e/z).
$$
则 $z\to0$。实际报告趋于 $q$ 用[同一条原格轴的终端](../analytic/cover.md#沿真实原格选步)，偏移表趋于基点由[表的截断](network.md#带算子范数的表空间)及固定时间偏移。对任意固定的访问内邻域，有
$$
           M(t)/\log(e/w)\longrightarrow\infty .
$$
[最近出界积分](../precision/depth.md#到最近一次出界的积分)逐项适用，只把其中的磁表及速度换成[全物理表方程 (1)](flow.md#结论)及同一真实 $v$。所用矩阵在 $P$ 为零，$a\asymp|v|+\sigma$，磁矩的实际导数仍由 $a$ 上盖。故任意固定倍 $\mathscr L$ 时段留在共同邻域，并且全段一致趋于 $P$。所有 $e^{-cM}$ 可小于 $w$ 的任意预定幂。

对 $|u|\le C_1\mathscr L$，任意给定的 $C_1$，有
$$
 \begin{aligned}
       a(t+u)&\le C w z^{-o(1)},\\
       \Lambda(t+u)+a(t+u)&\le C z^{1-o(1)},\\
       |P_{\rm m}v(t+u)|&\le C z^{-o(1)}(Y+wz),\\
        \max_{O,\pm}|r_O^\pm(t+u)|
                            &\le C R_0 + w z^{-o(1)} .
 \end{aligned}                                                       \tag{3}
$$
首行如[有效段 (3)](../precision/depth.md#实际速度的有效段)，因完整速度矩阵范数为 $o(1)$。第二行对[整份偏移表](offset.md#偏移后的全纯映射)积分，输入表的参数先预留严格间距，使 $\mathbf Z_s'$ 在 $\eta_a$ 中有 $Ca(s)$ 上盖。第三行由块外矩阵 $O(\Delta(t+u))$ 和速度方程积分，第四行用[两向坐标 (1)](scalar.md#结论)。这些式子的 $o(1)$ 可依赖 $C_1$，任意固定次 $\mathscr L$ 因子仍可吸收。

在第三行的 $Y+wz$ 中保留两项。对任意固定小 $\zeta>0$，置
$$
       E_\zeta=z^{-\zeta}\left\{
                (wY^{\rho-1})^{1/\rho}
                  + (w z^\theta)^{1/\rho}
                  + w z^{(\rho-1)/\rho}\right\},
                   \qquad \rho-1<\theta/4 .                        \tag{4}
$$
由[整盒步 (1)](integrate.md#结论)及概率根距离的三角不等式，(3) 给
$$
               \sup_{|j|\le C_1\mathscr L}d(p_j,q)
                                      \le C(d+E_\zeta).
$$
给定任意大的整数 $N$，以下取 $D=d+E_\zeta+z^N$，则 $\log(e/D)\le C_N\mathscr L$，不需要比较 $\log(1/w)$ 与 $\log(1/d)$。可用所有所需对数时间余量。

## 两份不同的检测

按[实际势及每份平移差的共同矩](../analytic/commute.md)、[固定参照的实际列](../trial/orbit.md)，可在用 $D$ 作共同上盖的窗口上应用[整盒一次配对 (1)](../equator/reverse.md#结论)。这一步使用全部固定矩但不涉及非磁标量的高幂传递。相邻两步的一次项相同，故
$$
        Y\le C\left(D^\gamma+wz\right)                              \tag{5}
$$
由[固定柱式 (2)](letter.md#冻结公式)得到。

另有
$$
        d\le C\left(Y+wz+E_\zeta+z^N+
                    (R_0+w z^{-\zeta})^{2/(\rho+\eta)}\right).    \tag{6}
$$
确实 $d\le E_\zeta+z^N$ 时直接成立。否则 $D\le2d$，可用[两向坐标的有限柱检测 (2)](product.md#结论)，并将 (1)、(3) 代入。该步只用半峰，未要求预先知道某个早时刻的速度值与 $d$ 可比。

## 吸收

记 $\alpha=2/(\rho+\eta)>1$。先选 $\gamma$ 足够接近 $\rho$，使
$$
      \alpha\gamma>2-\epsilon,\qquad
      \frac{\theta\gamma}{\rho}>
                            2(K_0+2)(1-\gamma/\rho).
$$
再取 $N>2K_0$，$\zeta$ 足够小。把 (6) 代入 (5)。$Y^\gamma$ 直接吸收。对 (4) 第一项用 Young 不等式，有
$$
       z^{-\zeta\gamma}
               (wY^{\rho-1})^{\gamma/\rho}
        \le \delta Y+
          C_\delta
           z^{-\zeta\gamma\rho/(\rho-\gamma(\rho-1))}
                        w^{\gamma/(\rho-\gamma(\rho-1))}
                     \le \delta Y+C'_\delta w z^{\tau_0}.
$$
末个幂次因 $\gamma>1$ 而严格高于一，$w\le z$，故 $\tau_0>0$ 可取。第二项在 $w\ge z^{K_0+2}$ 时直接用上述 $\gamma$ 选择得到 $C w z^{\tau_0}$，更小的 $w$ 时由 $\gamma/\rho$ 充分近一得到 $C z^{K_0}$。第三项及 $(w z^{-\zeta})^{\alpha\gamma}$ 亦至多 $C w z^{\tau_0}$。取 $\delta$ 足够小，遂有
$$
                  Y\le C\left(R_0^{2-\epsilon}
                                      + w z^{\tau_0}+z^{K_0}\right).
$$
$R_0\le C(\Delta+e^{-cM})\le C z$。故 $Y=O(z^{1+\tau_1})$，$\tau_1>0$。这里 $\tau_1$ 可对一整段充分小的 $\zeta$ 共同取定。再代入 (4)，第一项至多 $C z^{1+\tau_1(\rho-1)/\rho-\zeta}$，其余两项也有严格超一次幂。取更小的 $\zeta$，(6) 给 $d\le C z^{1+\tau}$。于是 $z\le2(\Delta+w)$，得到 (2) 前两式。

最后，若 $H_\nu(t)\ge s_t$，则 $w\lesssim |v(t)|$。用[横向速度 (1)](offset.md#结论)控制 $P_{\rm x}v$，已得的 $Y\le C(\Delta+w)^{1+\tau_1}$ 可吸收，故 $w\le C\Delta$。其余时刻直接用 $w\le2s_t$。上述估计还没有排除 $w$ 比 $\Delta$ 每个预定幂都小的穿越。
