# 自洽场下三个横核的次序和质量损失

**研究推导，待复核。** 用[单层增压](single.md)的最优场。保留全体自旋后的概率中，原来未加场的另一个轴给出第三张核。换成固定场时它与带场平面的横核没有以下差别。场按表选择时，这个差别有定号的导数公式。对核的逐项平均次序和乘回最优磁化后的次序，得到了相反的结果。暂不从这些次序断言三平面判据已成立。

## 有限图和正则化

有限简单图，$N\ge3$，单位球面零场铁磁律 $\mu$，$\sup_i\sum_jJ_{ij}\le B$。以 $X,Y,Z$ 表三根正交实轴上的坐标。置 $a_i=X_i^2+Y_i^2$，$r_i=\sqrt{a_i}$。普通律给定整张 $a$ 后，第一圆周与其余 $N-2$ 根轴独立。给第一圆周加非负场 $h\cdot X$，写
$$
  m_i=\langle X_i\rangle_h,\quad C_{ij}=\operatorname{Cov}_h(X_i,X_j),
  \quad K_{ij}(h)=\langle Y_iY_j\rangle_h,\quad K^0=K(0),\quad
  G_{ij}=E_\mu[Z_i Z_j\mid a].
$$
这些核均逐项非负。$C$ 用圆周 Ginibre，$G$ 用条件于绝对分量的符号图。普通的 $K(h)$ 随每个同向场分量不增，见[圆周横核](../disorder/average.md#角模型的局部导数)。固定 $h$ 时 $m$ 随每个 $a_i$ 不减，由圆周 Ginibre，且
$$
                      \partial_{a_i}^{\rm 固定场}m_i\ge m_i/(2a_i)
$$
由本点显式模长因子。$K(h)h=m$，沿整个 $h$ 方向求导给 $C h\le m$，按分量比较。

取 $0<s\le1$，$0<\epsilon\le1$。令
$$
     F_\epsilon(a)=\max_h\left\{\log\langle e^{h\cdot X}\rangle_0
                        -\|h-\epsilon\mathbf1\|^2/(2s)\right\}.
$$
最大点唯一，且由 $h=\epsilon\mathbf1+s m$ 给出。确实改用绝对值只增大角配分，并在有负场时严格降低惩罚。求导后任一最大点均满足上述方程。若 $h,h'$ 是两个正解，令 $q=\max_i h_i/h'_i$。当 $q>1$，
$$
             m(h)\le m(qh')=qK(qh')h'\le q m(h'),
$$
故 $h_i< q h'_i$ 对所有点成立，矛盾。交换两者得唯一性。

由 $s C h\le h-\epsilon\mathbf1$，$s C$ 在权 $h$ 的最大范数下严格压缩。因此在开方盒内 $m$ 为 $a$ 的光滑函数，总导数满足
$$
      \partial_i m=(I-s C)^{-1}\partial_{a_i}^{\rm 固定场} m
             \ge\partial_{a_i}^{\rm 固定场} m\ge0,\qquad
                      \partial_i=\partial/\partial a_i .               \tag{1}
$$
固定有限图和固定 $\epsilon$ 时可用有界导数直至边界。事实上角配分及其各个场导数按各个 $r_i$ 作级数时只有偶次，分母有正下界，压缩常数至多 $1-\epsilon/(\epsilon+s)$。同理可对 $\epsilon$ 求导，$h$ 随 $\epsilon$ 不减，送 $\epsilon\downarrow0$ 即得到[原单层最优问题](single.md#有限图)的一个非负最大点。它支配所有非负最大点，仍用上述最大比值的论证，把较大者的方程中 $\epsilon$ 换成零即可。

## 对应的真实概率

以 $E$ 表下式的归一化期望，
$$
      d\nu_\epsilon=\frac{\exp\{h(a)\cdot X-
                    \|h(a)-\epsilon\mathbf1\|^2/(2s)\}}
                         {\mu e^{F_\epsilon(a)}}d\mu .
$$
给定 $a$ 后其余 $N-2$ 根轴仍有原条件律，第一圆周正是上述场 $h$ 的图。边缘相对普通 $a$ 表的密度正比于 $e^{F_\epsilon}$。下文 $K=K(h(a))$。对任意点 $j,k$ 有
$$
 \boxed{\begin{aligned}
   E(K^0_{jk}-G_{jk})
       &=2E\sum_i K^0_{ji}G_{ki}\partial_i F_\epsilon\ \ge0,\\
   E(G_{jk}-K_{jk})
       &=2s E\sum_{i,l}G_{ki}(-\partial_{h_l}K_{ji})\partial_i m_l
                       \ \ge0 .
 \end{aligned}}                                                      \tag{2}
$$
其中 $\partial_{h_l} K$ 是固定表时的场导数。核次序在期望后按条目成立，不是半正定序。

第一式所需的包络导数为
$$
  2a_i\partial_i F_\epsilon
    =h_i m_i+\sum_{l\sim i}J_{il}
        \big(\langle X_iX_l+Y_iY_l\rangle_h-
             \langle X_iX_l+Y_iY_l\rangle_0\big)\ge h_i m_i ,
                                                                    \tag{3}
$$
右端的符号来自圆周 Ginibre。以 $e^{F_\epsilon}d\mu$ 归一化，不加场地补角。在全体自旋上转动 $Y,Z$，取 $\dot Y_i=Z_i,\dot Z_i=-Y_i$。对 $Y_j Z_k$ 分部，密度项是 $2\sum_i Y_i Z_i\partial_i F_\epsilon$，给出第一式。若改在 $\nu_\epsilon$ 中作同一次分部，密度项是
$$
                    2s\sum_{i,l}Y_i Z_i(X_l-m_l)\partial_i m_l .
$$
此时给定表后 $Y_jY_i$ 和 $X_l$ 出现协方差，正是第二式中带相反号的场导数。从而自选场的导数在第一式里完全消去，在第二式里只留下横核对场的响应。

尤其取 $j=k$ 相加，有
$$
 \begin{aligned}
     &2 E \sum_{i,j} K^0_{ji}G_{ji}\partial_i F_\epsilon
       +2s E\sum_{i,j,l}G_{ji}(-\partial_{h_l}K_{ji})\partial_i m_l\\
     &\hspace{32mm}=\tfrac12 E\sum_j (X_j^2-Y_j^2).
 \end{aligned}                                                       \tag{4}
$$
第一项也等于 $\frac{N}{2(N-2)}E\sum_j(a_j-2/N)$，此处 $G_{jj}=(1-a_j)/(N-2)$。

## 按最优磁化加权后有统一损失

再作一次转动，这次取 $\dot X_i=Z_i,\dot Z_i=-X_i$。置
$$
                    D_i=\sum_l C_{il}\partial_i m_l .
$$
对任意整张 $a$ 的光滑测试 $f$，对 $Z_k f(a)$ 分部给
$$
       E m_k f=E f\,[G(h+2sD)]_k
                         +2E\sum_i G_{ki}m_i\partial_i f .            \tag{5}
$$
确实现在 $\dot a_i=2X_iZ_i$，命中密度时多出 $\sum_i h_i Z_i$。余项在第一圆周上要取 $X_i(X_l-m_l)$ 的均值。按 (1) 和本点条件方差，
$$
      2D_i\ge C_{ii}m_i/a_i\ge c_B m_i .
$$
当给定所有其它角时，本点角密度与 Haar 的比至少 $e^{-2(B+2)}$，所以可取 $c_B=e^{-2(B+2)}/2$。于是对非负且逐坐标不减的 $f$，
$$
        E m_k f\ge (1+c_B)s E f\,(Gm)_k .                             \tag{6}
$$
允许 $f=m_j$。在固定图上令 $\epsilon\downarrow0$；导数不再需要取极限。此时 $h=s m$，$K m=m/s$。把 $E$ 改记为未正则化的最优律期望，(2) 的核次序仍成立，且有
$$
   \boxed{\qquad
        E K_{jk}\le E G_{jk}\le E K^0_{jk},\qquad
        (1+c_B) E m^{\mathsf T}Gm
                \le E m^{\mathsf T}K m=s^{-1}E\|m\|^2 .
           \qquad}                                                   \tag{7}
$$

还可把 (6) 用于任一固定的非负逐坐标不减的连续 $f$，先以 Bernstein 多项式逼近。取 $f=1$，以 $K m=m/s$ 及 (7) 的第一项得到
$$
    \sum_i\operatorname{Cov}\big(m_i,[(K-G)\mathbf1]_i\big)
                   \ge \frac{c_B}{(1+c_B)s} E\sum_i m_i .
$$
这里对称性指矩阵的两个位置指标互换，没有使用空间平移不变性。故只在未加权平均上比较三张核，会漏掉至少这个量级的相关项。

## 一个带交叠核的中间条件

回到[真实圆周半径](single.md#真实圆周半径的体增压)的三维偶周期图，$m_*=0$，$N=6,7$。取 $a_0=0.193$ 和
$$
          A_s=\limsup V^{-1}E\|m\|^2,\qquad
          B_i=\sum_j K^0_{ij}G_{ij}.
$$
由 (3)、(4) 的定号，先在有限图令 $\epsilon\downarrow0$，再用[二次谐波幂](../centerstep/join.md)的熵变分，得
$$
         \limsup V^{-1} E\sum_i m_i^2\, B_i/a_i
                   \le C s^{a_0-1} A_s^{a_0}.                        \tag{8}
$$
这里取 $\epsilon=0$ 时完整律的每点熵至多 $s E\|m\|^2/(2V)$。而 $m_i^2/a_i\le1$，故有限图极限不涉及小模长损失。

例如若对某个 $b>33/68$，$b<1/2$，及 $\eta>(1-a_0)(1+b)$，在小 $s$ 有
$$
            \limsup V^{-1}E\sum_{i:B_i/a_i<s^{-\eta}}m_i^2
                          \le A_s/2+C s^b ,
$$
则 (8) 给 $A_s\le C' s^b$，由 $\log\mu e^{F_0}\le s E\|m\|^2/2$ 及[单层传递 (8)](single.md#真实圆周半径的体增压)可推出三平面定心。这里 $F_0$ 表本页 $\epsilon=0$，仍有参数 $s$。这个附加条件尚缺，要求的 $\eta$ 大于一。$B_i$ 中 $K^0$ 和 $G$ 都按普通条件角计算，(7) 只给加权的上界，不能直接给这里需要的下界。
