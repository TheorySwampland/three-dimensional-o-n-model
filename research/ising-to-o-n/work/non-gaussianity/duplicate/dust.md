# 回归磁核下符号簇的临界质量指数

**研究推导，待复核。** 三维最近邻零场单位球面，固定有限整数 $N\ge3$，[偶周期磁化率阈值及该温度的周期极限](../continuation/report/README.md#模型与假设)。假定 W 和可积二荷纪录，使用[回归列 (1)](../onset/recurrent.md#在两端有同一增长幂的纪录极限)上磁核的短距结论
$$
          G(r e_1)=r^{-a+o(1)}\quad (r\downarrow0),
                  \qquad 1\le a<3/2 .
$$
这里 $a=3-\beta$。下文只用这一端的增长幂。取任意固定非负非零光滑紧支窗 $f$，用第一实轴的全图 FK 簇 $C$，置
$$
            F_C=\frac1{R^3\sqrt{g_R}}\sum_{i\in C}
                      \sqrt2 |s_i^1| f(i/R).
$$
上极限总是先送偶周期体积，再送格距。则对 $0<\delta\le1$ 和每个 $\gamma<2(3-a)/(6-a)$，
$$
       \boxed{\qquad
         \limsup_R\mathbb E\sum_{F_C\le\delta}F_C^2
                              \lesssim_\gamma\delta^\gamma .
             \qquad}                                                  \tag{1}
$$
不要求[余张量](../frequency/residual.md#等式)消失。按质量递减排序，取[簇表示 (2)](../continuation/report/clusters.md#任一固定体窗内的簇测度)的任一共同极限 $(F_j)_j$。于是有
$$
        \inf\{q>0:\ \sum_j F_j^q<\infty\}
                    =\frac6{6-a}\qquad\text{几乎必然} .               \tag{2}
$$
这里不指定等号处的行为。对于 $6/(6-a)<q\le2$，上式之和有有限期望。除这个极限结论外，(1) 也控制每个固定门槛下的格点小簇。这里没有将上极限换成对所有格距的上确界。

## 同格重现

沿用[重现磁窗 (3)](../continuation/report/recover.md#在每个小格中只取一个坐标)的证明和记号，取 $k=1$。给定第一色绝对值，用边长 $r$ 的格中心上的光滑概率密度 $\phi_i$ 及
$$
           c=G(\phi_i,\phi_i)=r^{-a+o(1)},\quad w_i=\int_{B_i}f,
           \qquad A=\sum_i\frac{w_iD_R(\phi_i)}{\alpha c}(\phi_i)_R .
$$
这里 $B_i$ 为小格，$D_R$ 对应矩阵为 $\operatorname{diag}(1,-1/(N-1),\ldots,-1/(N-1))$，仅读绝对值。$C_0$ 为物理磁方差，$C_{\rm abs}$ 为给定第一色绝对值后的磁方差。$A$ 代入 $C_0$ 时只使用随机系数，在另一份独立图上计算磁方差。对任意 $\xi>0$，
$$
   \limsup_R\mathbb E[C_{\rm abs}(f_R-A)+C_0(A)]
                          \lesssim_\xi r^{3-a-\xi}.                   \tag{3}
$$

逐项说明幂次。对每个充分小的 $\zeta>0$，有 $G(t)\lesssim_\zeta t^{-a-\zeta}$ 于有界区，且 $c\gtrsim_\zeta r^{-a+\zeta}$。先固定 $r$，由磁和张量的联合矩收敛在极限中计算。$D(\phi_i)X(\phi_i)$ 的线性投影是 $\alpha c X(p_i)$，$p_i=\phi_i(G\phi_i)/c$。$p_i$ 支在本格，积分为一且 $p_i\lesssim r^{-3}$，可由母密度在一小球上有正下界及核的径向单调得到。按重现稿的两次消常数，$X(f)-\sum w_i X(p_i)$ 的方差至多 $C_\zeta r^{3-a-\zeta}$。

对扣掉线性投影的余项，以及把 $X$ 换成独立磁场所成的乘积，未除 $c$ 的同格二阶矩都至多 $C c\, r^{-2a-2\zeta}$。确实 $D$ 为磁正规序二次项与独立余项之和，二阶矩由 $G^2$ 核上界，二次高斯项的四阶范数由二阶范数上控，独立余项只需二阶矩。因此近格总费用以 Cauchy 上控为
$$
           C r^3 r^{-2a-2\zeta}/c
                         \lesssim_\zeta r^{3-a-3\zeta}.
$$
相距 $t>4r$ 时，未除 $c$ 的协方差由 $C G(t/2)^3$ 上控，理由是三次 Wick 收缩或余张量二点乘一份磁核。用 $G(t/2)/c\lesssim r/t$，远格费用至多
$$
        C r^2\int_{4r}^{C_f}G(t/2)\,dt
                          \lesssim_\zeta r^{3-a-\zeta}.
$$
取 $3\zeta<\xi$ 得 (3)。相对于原重现估计，关键是同格分母也使用短距增长幂。

## 簇号偏置及两个端点

写 $b=(3-a-\xi)/2>0$。对 $P=\sum_{F_C\le\delta}F_C^2$，在 $P\le n$ 时按 $1+\delta^{-1}F_C\sigma_C$ 独立偏置这些小簇的符号 $\sigma_C$，在 $P>n$ 时不动。密度 $L$ 保留绝对值、开边及 $A$，二阶矩至多 $\exp(n/\delta^2)$，相对熵至多 $\delta^{-2}\mathbb E[P\mathbf1_{P\le n}]$。按[独立偏置](../continuation/report/clusters.md#独立偏置代替实场)，用 (3) 及[有限维费用 (3)](../continuation/report/window.md#有限维观察的费用)，
$$
  p_n=\limsup_R\mathbb E[P\mathbf1_{P\le n}]
             \lesssim_\xi r^b(\sqrt{p_n}+\delta r^{-3/2}).
$$
确实 $\delta\mathbb E L X(f_R)=\mathbb E[P\mathbf1_{P\le n}]$，以 $A$ 代 $f_R$ 的误差用偏置的一次精确式和 Cauchy，只付第一项；对 $A$ 的有限维观察以 $O_f(r^{-3})$ 个确定性基计算。$P$ 二阶矩由磁四阶矩一致上控，故可送 $n\to\infty$。选 $r\asymp\delta^{2/(3+2b)}$，得到 $4b/(3+2b)$ 次幂，任意缩小 $\xi$ 即得 (1)。

(1) 对每个固定质量分档可经开集下极限传至极限序列。大于一用平方和，以下按二进分档求和，得 $6/(6-a)<q\le2$ 的期望结论。反向取 $1<q<6/(6-a)$，若 $\sum_jF_j^q<\infty$ 在正概率事件成立，按[质量幂和 (4)](../continuation/report/clusters.md#质量幂和的两端)，对 $f$ 有正下界的一个盒中边长 $r$ 的小格 $B$，
$$
                  \sum_B |X(f\mathbf1_B)|^q
                        \longrightarrow0
$$
在该事件上依概率成立。这里用的是给定簇后独立翻号，单簇磁质量无原子。实际物理高斯律下每格标准差至少 $c_\zeta r^{3-a/2+\zeta}$，故任意小的固定 $\lambda>0$ 下，除 $O(\lambda)$ 的概率外，至少一半格子的绝对值超过 $\lambda c_\zeta r^{3-a/2+\zeta}$。取 $\zeta$ 充分小使 $q(3-a/2+\zeta)<3$，则和式依概率趋无穷。由此得 (2)。

## 同图旧桥

先固定任意有限批非负光滑紧支体窗对，以[指定配对测度](../arrival/linear.md#结论)抽普通桥，扣去全批真实时间，在余图上重新抽零场实色符号簇。若每枚体窗非零，则将这一测度按总质量归一后，余图的 $F_C$ 仍满足 (1)，实际半径记入绝对值。此处不需要在给定旧桥后逐图满足 (1)。

事实上各条旧桥都指定为第二色，第一色的实际真自旋坐标和开边仅读该色，故忘记路径后，其余图边缘由原图第一色的相同边缘乘一个在所有固定次有界的密度上控。验证时可给定第一色坐标，第二色端腿展开在剩余方向上，所有指定配对非负，其和为第二色各端的磁乘积条件期望。给定第一色坐标后加入开边用相同的核即可。另一种验证是给定全部绝对值后，取第二色重数展开只保留指定配对，用[实际时间份额](../reconnect/join.md#给定路径后仍有一份余图开边)扣去路径，各配对保持其余轴不变。第二色各端的物理磁乘积有所有固定阶矩界。归一分母按 W 趋于各对正磁二点之积。由 Hölder、原图平方和的所有固定阶矩界及 (1)，任意严格小于上限的幂都能保留。
