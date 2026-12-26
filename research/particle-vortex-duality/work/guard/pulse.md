# 向上补场只需看路段附近的一行点积

**研究推导，待复核。** 沿用[低损失路段](slot.md)的 H、W 与 $\theta,b,\alpha=1-2b+\theta$。将[第一版幂次选择](save.md)中可取的指数放宽至
$$
         \boxed{\qquad
           \frac{1}{1+\alpha/2}<\nu<1
            \quad\Longrightarrow\quad
           s\,m_T(H_s)\ge c_\nu(\log(2+s))^{-\nu}.
              \qquad}                                                \tag{1}
$$
同样在 $J=R/s\asymp(\log(2+s))^\nu$ 时得到中间场直接贯穿质量趋零。关键两处变化是只须多数候选盒保有响应，且比较候选盒时可以使用带场的**点积**。这样可以逐段向上补场，不必在撤场后为两枚点的磁化付出长缓冲带。

## 正场位移

沿用[指定正交场两端](dose.md#每段内的条件截断质量)的 $u,v,w$，$H=u+v+w$。$\mu$ 是沿第一色方向的全部场 $H$ 中由 $u$ 到 $v$ 的真实横色路，$T=K_H(u,v)$ 是其质量，$p$ 是给定路后的振幅。记
$$
 C_{p,H}(x,y)=E_{p,H}[p_xp_y\cos(\theta_x-\theta_y)].
$$
这里 $Z_p(H)$ 将各边、场都按振幅缩小，$C_{1,H}$ 用原图。以 $D_i$ 表半径在 $[3R,5R]$ 内、间隔 $10s$ 的各层的厚度 $4s$ 环带，即离该层最大范数半径至多 $2s$。带数 $k\asymp J$。对有序或无序点对均可，以下按有序点对计，定义
$$
 B_i(p)=\sup_{\substack{E\subset D_i\\|E|\le C_0s^3}}
           H_s^2\sum_{x,y\in E}
                 [C_{1,H}(x,y)-C_{p,H}(x,y)] .
$$
则有
$$
                           \sum_i\int B_i(p)\,d\mu\le C_{C_0}.      \tag{2}
$$

取 $w_i=w\mathbf1_{D_i}$。对 $0\le a\le w_i$ 置
$$
    L(a,p)=\log\frac{Z_1(H+a)Z_p(H)}{Z_1(H)Z_p(H+a)}.
$$
由 Ginibre 逐点单调，$0\le L(a,p)\le L(w_i,p)$。逐路比较及[两标签曲率单调](../../../ising-to-o-n/work/lee/phase/rayleigh.md#标签相位与重定向)给
$$
 \begin{aligned}
  \int [1-e^{-L(w_i,p)}]\,d\mu
       &=K_H(u,v)-K_{H+w_i}(u,v)\\
       &\le K_{H+w_i}(u,w_i)\le K_H(u,w_i).
 \end{aligned}                                                       \tag{3}
$$
这里增加的是与 $v+w$ 同组的标签 $w_i$，原来的 $u$ 至 $w$ 项只降。末项对 $i$ 求和有统一界，因为两组位置分开。

再取 $a=H_s\mathbf1_E$。此时 $Z_1(H+a)/Z_1(H)\le e^{C(C_0)}$。事实上 $D_i$ 上在场 $H+w_i$ 下的纵磁化至多 $C a_s$，将距读数约 $s$ 的外沿钉正，再加内场上界 $2H_s$，如[自然剂量磁化界](../../../ising-to-o-n/work/xy-cft/smoothing/bias.md)。于是
$$
 \begin{aligned}
   \frac{H_s^2}4\sum_{x,y\in E}
             [C_{1,H}(x,y)-C_{p,H}(x,y)]
      &\le \frac{Z_1(H+a)}{Z_1(H)}-\frac{Z_p(H+a)}{Z_p(H)}\\
      &\le e^{C(C_0)}[1-e^{-L(w_i,p)}].
 \end{aligned}
$$
首步逐项展开两份指数，复磁字均由 Ginibre 比较，只留二次项的反号两腿。此法与[撤场后的任意小表](../../../ising-to-o-n/work/xy-cft/smoothing/tip.md#厚环内的任意小表)用同一正系数，改变了展开基准。取上确界再用 (3)，证得 (2)。

## 只留一半候选

每层沿路首次达到处记 $z_i$。在 $z_i+Q_s$ 内使用[候选的几何](slot.md#候选与两种局部图)，本节相对 $z_i$ 计坐标。取 $t=\lfloor\epsilon s\rfloor$，每个候选对应一座边长 $c_0r$ 量级的 $Q_j$，$r=\lfloor t/(100n)\rfloor$。记 $\pi_j$ 为 $Q_j$ 上的均匀概率，$f$ 仍为远侧半径 $t$ 的小体盒均匀概率除以 $a_t$。各 $Q_j$ 互离。因此
$$
     \frac1n\sum_{j=1}^n(C_{1,H}-C_{p,H})(f,\pi_j)
                   \le C_{\epsilon,c_0} n^2 a_t B_i(p).             \tag{4}
$$
确实 $\frac1n\sum_j\pi_j$ 逐点至多 $C_{\epsilon,c_0} n^2/s^3$，所有点均在 $z_i+Q_s$。取 $C_0$ 覆盖该盒，按 $H_s=(s^3a_s)^{-1}$ 得 (4)。

逐点 $C_{1,H}\ge 2G_1$，$C_{p,H}\le2G_p+m_{p,H}m_{p,H}^{\mathsf T}$，后者见[带场纵横核](../../../ising-to-o-n/work/xy-cft/arm/vacuum.md#记号与抽路)。又 $G_\infty-G_1$ 在本盒至多为 $C a_s^2$，$m_{p,H}\le C a_s$。候选图上 $p^j\ge p$，用的是只保留 $w$ 的场。故逐候选有
$$
       K_{p^j,w}(f,\pi_j)
          \ge c a_t - C a_s^2/a_t
                      - \tfrac12(C_{1,H}-C_{p,H})(f,\pi_j).
$$
先固定 $c_0$，再把 $\epsilon$ 取充分小。若 $n^2 B_i(p)$ 小于固定正数，则由 (4) 至少一半候选保留 $c'a_t$ 的下界。这正是[低损失证明 (3)](slot.md#候选与两种局部图)所需的全部输入。其后从这部分候选中求和，(4) 的命中数仍可按原来全部候选上界，故在本记号有
$$
     n^2 B_i(p)\le c
        \quad\Longrightarrow\quad
        P_i\ge c\min\{n^{-b},n^\alpha/\log(2+s)\}.                  \tag{5}
$$
$P_i$ 是 $z_i+Q_s$ 的余图接触体积，使用 $w$，允许末边补开。

## 选择指数

若 $T$ 沿一列有正下界，用 (2) 和[沿路接触的总量](save.md#在同一条路上选一段)可在同一路同一层同时取
$$
                   B_i(p)\le C/J,\qquad
                   P_i\le (C/J)\sqrt{\log(2+J)} .
$$
取 $\xi<1/2$ 使 $1+\xi\alpha>1/\nu$，$n=\lfloor J^\xi\rfloor$，即与 (5) 矛盾。其余按[同号比及分块](../../../ising-to-o-n/work/xy-cft/smoothing/mass.md#正交端的同号比)得到 (1)。本页依然要 $J$ 随格距增长。
