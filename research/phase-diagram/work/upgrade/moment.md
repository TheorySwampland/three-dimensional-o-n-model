# 活动星的次数矩化为两步点积

研究推导，待复核。这里不需要零场无序或磁化率发散。取 $N=3,4$，$P_i=r_i e^{\mathrm i\theta_i}$ 为活动圆周，$a_i=r_i^2$，$Q_i$ 为剩余实轴或圆周。有限简单图的作用为
$$
   \sum_{ij}\left(J_{ij}P_i\cdot P_j+K_{ij}Q_i\cdot Q_j\right)
                 +h\sum_i X_i,\qquad X_i=r_i\cos\theta_i .
$$
非负对称边强矩阵 $J,K$ 对角为零，两者行和至多 $B$，$0\le h\le B$。允许各自的边集不同。$E_h,E_0$ 表示高场和零场，$\Delta=E_h-E_0$。置
$$
    T_{ij}=P_i\cdot P_j,\quad H_{ij}=\Delta T_{ij},\quad
            D_i=\Delta a_i,\quad m_i=E_h X_i .
$$
特别 $H_{ii}=D_i$。以下各量非负，常数只读 $B$。

## 一步和两步

有
$$
 \boxed{\qquad L_i^2\ \le C D_i
            \left[D_i+L_i+\sum_{j,k}J_{ij}J_{ik}H_{jk}
                             + h\sum_j J_{ij}m_j\right],
 \qquad L_i=\sum_j J_{ij} H_{ij} .\qquad}                            \tag{1}
$$
只出现两步两端之间的**普通一荷点积**，没有二荷或高阶响应。对单个 $i$ 即可用，不需要对全体 $i$ 或对温度平均。证明是将[局部截断](../loading/shell.md#一条原边的响应)中的误差改为**同一读数**的活动星第一次数矩，用角分部积分消掉所有双荷中心。

## 单点固定后

用 $\nu$ 表示 $a_i=z$ 的无作用先验，密度为 $b(1-z)^{b-1}$，$b=(N-2)/2$。写 $Z_s(z),E_{s,z}$ 为给定 $z$ 后场 $s=h,0$ 的配分和期望，$\xi_s$ 为 $z$ 的边缘，$\Delta_z=E_{h,z}-E_{0,z}$。删去 $i$ 的全部作用后配分为 $Z_s^-$，故 $Z_s(z)/Z_s^-$ 与一一致可比，$\xi_s$ 的密度相对于 $\nu$ 亦然。

称 $F$ 为活动读数，若它是逐点非负非降半径函数的乘积，乘上 $C_p=\cos(p\cdot\theta)$，$p$ 是整数表。也允许非负有限和。由[两圆周双副本](../anisotropy/replica.md#逐点展开)或[单符号版本](../loading/sign.md#一个符号怎样入球)，对模至多一的活动读数有
$$
       \Delta_z F\ge0,\qquad E_{0,z}F\text{ 随 }z\text{ 非降},
       \qquad
       c \int\Delta_z F\,d\nu\le\Delta F
                 \le C\int\Delta_z F\,d\nu+C D_i .                  \tag{2}
$$
非降性亦由把 $i$ 处的半径因子并入边强直接得到。确实 $f=d\xi_h/d\xi_0$ 非降，因为对 $\log f$ 求导得到
$$
  (\log f)'=\frac{1}{2z}\left(\sum_jJ_{ij}\Delta_zT_{ij}
                            +h E_{h,z} X_i\right)
        -\frac{1}{2(1-z)}\sum_j K_{ij}\Delta_z(Q_i\cdot Q_j)
       \ \ge\ \frac{1}{2z}\sum_jJ_{ij}\Delta_zT_{ij}.
$$
按非降函数的阈值分解，$\|\xi_h-\xi_0\|_{\rm TV}\le C D_i$。每一阈值两侧的条件均值差一致有正底即可，见[两端的单点先验](../loading/sign.md#两端的单点先验)。这给出 (2)，同时因为 $f$ 有正底，得到
$$
       \int(1-z)L(z)\,d\nu(z)\le C D_i,\qquad
                   L(z)=\sum_jJ_{ij}\Delta_zT_{ij} .              \tag{3}
$$

## 第一次数矩

将两份中 $i$ 处全部活动边、以及高场图中 $i$ 的场各乘 $t$，记为附加下标 $t$，不改读数中的系数。令 $U=\sum_jJ_{ij}T_{ij}$，则
$$
    W(z,t)=\frac{Z_{h,t}(z) Z_{0,t}(z)}{Z_h^- Z_0^-}
                   (E_{h,t,z}-E_{0,t,z})U
        =\sum_{n,\ell\ge0} w_{n,\ell}\,t^n z^{(n+1)/2}(1-z)^{\ell/2},
                   \quad w_{n,\ell}\ge0 .                           \tag{4}
$$
这是[两场的逐项正性](../loading/minimum.md#两场之间的局部差)，高场单独的场在双角中仍由同一个角积分的平方支付。固定的读数 $U$ 在 $i$ 多给一枚半径，故是 $n+1$。无需限制被动边的次数 $\ell$。对每项的 $z$ 积分再乘 $1-z$ 所保留的比例为
$$
                \frac{2b+\ell}{n+3+2b+\ell}\ \ge\ \frac{c}{1+n}.
$$
对所有项用 Cauchy，再用 (3)，有
$$
       \left(\int L\,d\nu\right)^2
          \le C D_i\int[W(z,1)+\partial_t W(z,1)]\,d\nu .          \tag{5}
$$

令 $S=\sum_j J_{ij}P_j$，视为二维向量，$U=P_i\cdot S$。直接微分并除去 $W$ 的配分前因子，$\partial_t W(z,1)$ 给出
$$
  \Delta_z(U^2)+h E_{h,z}(X_i U)
                       -h E_{h,z}X_i\, E_{0,z} U .
$$
末项非正。沿 $\theta_i$ 对 $\partial_{\theta_i} U$ 分部积分，两图相减，得
$$
    \Delta_z U=\Delta_z(z|S|^2-U^2)
                   + h E_{h,z}(z S_X-X_i U) .
$$
这里 $\partial_{\theta_i} U\cdot\partial_{\theta_i}X_i=z S_X-X_i U$，$S_X=\sum J_{ij}X_j$。两式相加恰得
$$
 \frac{W(z,1)+\partial_t W(z,1)}
      {Z_h(z) Z_0(z)/(Z_h^- Z_0^-)}
      = z\sum_{j,k}J_{ij}J_{ik}\Delta_z T_{jk}
          +hz\sum_jJ_{ij}E_{h,z}X_j
                   -h E_{h,z}X_i\, E_{0,z}U .                      \tag{6}
$$
右端去掉末项后全非负。按 (2) 和单点密度界估计 (5) 右端，再由 $L_i\le C\int L\,d\nu+C D_i$ 得 (1)。实际上 (1) 中括号内的 $L_i$ 可以去掉。这里只用正紧区间的上端，不要求一条普通活动边有正下界。

## 三维最近邻

偶周期上取齐次 $\gamma,K$ 在正紧区间，记 $A=\Delta T_{0,e_1}$，$D=D_0$，$M=m_0$，$A_2$ 为两步距离上的 $H_{jk}$ 最大值。于是
$$
                    A^2\le C D(D+A_2+hM).                          \tag{7}
$$
周期边长足够时只须看轴向两步和面对角。要得到固定区间的传递，证明 $A_2\le C(A+h M)$ 即足够，见[有尾键的积分](tail.md)。还没有从 (7) 本身得到这条上界。
