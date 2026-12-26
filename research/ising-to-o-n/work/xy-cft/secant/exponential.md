# 扣周长圆盘熵的指数矩

**原格定理，研究推导待复核。** 三维最近邻自由 XY 在 $\beta_\chi$。用[共同转角与格胞平移](../modular/mean.md)，记 $D_*(R)=S(D_R)-\pi R s_*$，$\ell=\log2$。以下用[每档几何费用 (11)](../selection/bootstrap.md#闭口与局部求和)，包括该处的方环输入 (8)。还用[反角阶梯的转矩](../selection/torque.md#用一条固定阶梯同时控制所有小角)和[同一批短边的变分](sector.md)。

## 结论

存在固定 $c,C>0$，使任意实 $T\ge0$ 及 $t\ge0$ 都有
$$
 \boxed{\begin{aligned}
   \int_0^T\exp\left(c\sup_{|u|\le1}|D_*(e^{s+u})|\right)ds
                                    &\le C(1+T),\\
             -C\log(2+t)\le D_*(e^t)&\le C .
 \end{aligned}}                                                     \tag{1}
$$
上确界的窗宽一可换为任意固定数，常数相应放大。特别，对 $I\subset[0,T]$ 可测，$0<m=|I|\le T$，
$$
   \frac1m\int_I \sup_{|u|\le1}|D_*(e^{s+u})|\,ds
                     \le C\left(1+\log\frac{1+T}m\right).           \tag{2}
$$
由[圆盘与直臂的导数](../modular/sweep.md#圆盘)及[条带上界 (1)](../selection/bootstrap.md#单个方向的条带)，$X\le C$，$D_*'(\log R)=\pi(Y-X)$，这里撇号表示对数半径导数。故 (1)、(2) 内的窗上确界还可加上该窗内的 $\int Y$，只须改变绝对常数。对固定 $0<b\le1/64$，还可加上该窗内 $(R+r)I_b(R,r)$ 的上确界，其中两份对数半径都在窗中。事实上[固定角公式 (5)](work.md#固定角的方形基准)上界 $M_{2b}(R,R)$，由开角单调，
$$
        2R I_b(R,R)\le 2[M_{2b}(R,R)-D_*(R)]/\pi .
$$
不同半径用[半径单调](../modular/pivot.md#单调性)调整到较小者。这里没有把固定角改成随格距趋零的结论。

## 同一批角矩的两种读法

写 $K_b(r)=K(\pi-b,r)$。对 $j\ge0,\ m\in\mathbb Z$ 置
$$
      b_j=\min(1/16,\pi 2^{-j}),\qquad
             f_j(m)=\int_{2^m}^{2^{m+1}}r K_{b_j}(r)\,dr.
$$
它对 $j$ 不增，且
$$
         0\le f_j(m)\le C\min(1,2^{m-j}).
$$
第一种上界用[半圆盘的逐档估计](../selection/bootstrap.md#用一只钝角模板估计半圆盘)及 (11)，第二种用[角的总积分](corner.md#局部式)。对每个整数 $q$ 定义
$$
             S_q=\sum_{j\ge0} f_j(q-j).
$$
固定 $q$ 时由第二种界直接收敛。

在 $q\ell\le t\le(q+1)\ell$，$q\ge0$，由[短边变分 (3)](sector.md#变分时只付两只截线角)，
$$
       |D_*(e^t)|\le C\left(1+\sum_{i\ge-i_0}2^{-i} S_{q+i}\right)   \tag{3}
$$
其中 $i_0$ 固定。确实，该处 $C_1(t)$ 由[方形基准 (11)](../selection/bootstrap.md#闭口与局部求和)和固定倍率的角矩差有界。在 (3) 所用的短边变分中，$L$ 已可以取常数。有限多个首档按[单边估计 (2)](balance.md#每次将边数加倍)即可。对其余各档，令 $d=e^t2^{-j}$，按 $r$ 的二进距离分段有
$$
           d\int_{c_2 d}^\infty K_{b_j}(r)\,dr
                        \le C\sum_{i\ge-i_0}2^{-i} f_j(q-j+i).
$$
这里 $c_2$ 是[同时扣除](sector.md#半边上的同时扣除)中的固定常数，故 $i_0$ 有共同选择。对 $j$ 求和再将多边形送到圆盘，得 (3)。

另一方面，对充分大的固定整数 $d_0$ 有
$$
    T_q:=\sum_{s\ge0} f_{2s+d_0}(q+s)
           \le\begin{cases}
                     C &q\ge0,\\
                     C\,2^q &q<0 .
               \end{cases}                                          \tag{4}
$$
负指标用角总积分。对 $q\ge0$，固定角 $\beta=1/16$，用[同一阶梯 (5)](../selection/torque.md#用一条固定阶梯同时控制所有小角)，阶梯长度取 $2^q$。取 $d_0$ 使 $b_{2s+d_0}\le\arctan(2^{-2s-1}\sin\beta)$。于是除去固定多个首项，
$$
       f_{2s+d_0}(q+s)
          \le\int_{2^{q+s}}^{2^{q+s+1}} r k_{\beta,2^q}(r)\,dr
                      +C2^{-s}.
$$
误差只用统一的局部角式。按 $s$ 求和时，所有区间不交，整段由同文的[阶梯尾部 (1)](../selection/torque.md#阶梯和尾部估计)上盖，得 (4)。

## 从一侧的区间移到另一侧

对每个 $m$ 定义非负权
$$
                  w_{m,n}=f_n(m)-f_{n+1}(m)\qquad(n\ge0).
$$
由于 $f_n(m)\to0$，$w_{m,n}$ 在 $S_q$ 中出现的条件正是 $m\le q\le m+n$。当 $n\ge2d_0+4$，它在 $T_q$ 中出现的条件为
$$
              m-\lfloor(n-d_0)/2\rfloor\le q\le m.
$$
两个区间只有 $m$ 是共同点，但长度可比。较小 $n$ 的权在每个 $S_q$ 中合计有常数上盖。

固定 $K\ge0$，$E\subset\{0,\ldots,K\}$，$p=\# E>0$。取单侧极大平均
$$
       Z(s)=\sup_{l\ge0}\frac{\#(E\cap[s,s+l])}{l+1},
                 \qquad s,l\in\mathbb Z .
$$
对大的 $n$，左区间内的每个 $s$ 均有 $\#(E\cap[m,m+n])\le C(n+1)Z(s)$。在左区间上取平均，然后用 (4)，得到
$$
  \sum_{q\in E} S_q
     \le Cp+C\sum_{s\le K}T_s Z(s)
     \le Cp+C\sum_{s=0}^K Z(s) .
$$
这里负指标对最后一式只多一个常数。

对 $0<\lambda\le1$，$\#\{s\in[0,K]:Z(s)>\lambda\}\le p/\lambda$。从第一个超限的 $s$ 开始，取一只使平均超过 $\lambda$ 的区间，再从该区间右边第一个超限的点继续。所得不交区间覆盖全部超限点，总长至多 $p/\lambda$。合并平凡界 $K+1$，积分得到
$$
       \sum_{q\in E} S_q
           \le Cp\left(1+\log\frac{K+1}p\right),\qquad
       \sum_{q=0}^K e^{c S_q}\le C(K+1) .                            \tag{5}
$$
第二式取 $E=\{q:S_q>\lambda\}$，先得到指数尾再积分，缩小 $c$ 即可。

## 回到实数尺度

将 (3) 的几何权按其和归一，用 Jensen。对 $q=0,\ldots,K$ 求和时，向前移 $i\ge0$ 后的 (5) 右端至多为 $C(K+1+i)$，乘 $2^{-i}$ 后可和。负的有限个指标用 $S_q\lesssim2^q$。于是
$$
              \sum_{q=0}^K
                  \exp\!\left(c\sup_{q\ell\le t\le(q+1)\ell}
                              |D_*(e^t)|\right)\le C(K+1).
$$
任意固定宽度只需覆盖固定多个相邻区间，小于单位半径用单点熵。逐项取对数给出 (1) 的下界，上界沿用[全尺度压强的圆盘结论](../cofinal/bound.md#对圆盘选择的影响)。Jensen 给 (2)。这个证明给出任意前缀中极低圆盘熵所占的比例，尚未排除任意迟、比例很小的下降段。
