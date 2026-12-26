# 二荷融合减少单路势的代价

**研究推导，待复核。** 在[给定访问支撑的势估计](potential.md)中，可把远处每一项的二点权再乘一个趋于零的量。以下只用原格固定点的二荷融合消失，未要求融合有幂速率。再结合[整盒重抽](../arm/box.md)，得到允许线附近有一条越来越粗的路径支撑的结论。

## 带重数的一访

取三维 $\beta_\chi$ 自由 XY 的有限子图，边强至多为原图，允许非负纵场 $h$。用 $G_\infty$ 表全格零场单分量二点，$a_s^2=G_\infty(0,se_1)$。记 $k_z$ 为横向开路上顶点 $z$ 的出现次数。存在有界非增函数 $\omega(r)\to0$，使所有 $a,b,z$ 都满足
$$
   \boxed{\quad
   \int k_z\,d\mu_{ab,h}
      \le C\omega(\min\{|a-z|,|b-z|\})\,
                  G_\infty(a,z)G_\infty(z,b) .
   \quad}                                                           \tag{1}
$$
距离用最大范数。事实上横向路测度放大到同图零场只增。由[固定支撑的重数界 (2)](potential.md#保留边支撑的两次删除)，在给定无向访问边集后，已访问点的平均次数至多是常数。故只需估一次命中的质量。由[球面一访公式](../../large-charge/universalwire.md#记号与结论)，在 $N=2$、单分量二点单位下等于
$$
           \tfrac12\langle e^{\,\mathrm i(2\theta_z-\theta_a-\theta_b)}
                                                          \rangle_0 .
$$
右端可用 Ginibre 增边到全格。按[二荷融合消失](../../xy-threshold/zero.md#定理)及单色 Wick 即得 (1)，包括重合位置。

## 体窗的一条测试路

再假定[非零全格距极限](../normalization.md)，$f$ 为边长 $s$ 的体窗均匀概率。存在有界非增函数 $\psi(r)\to0$，使
$$
  \int k_z\,d\mu_{fx,h}
      \le C a_s^2 G_\infty(z,x)\psi(\min\{s,|x-z|\}),\qquad
  \int k_z\,d\mu_{ff,h}
      \le C a_s^4\psi(s) .                                          \tag{2}
$$
取 $2\Delta<q<3$。半径 $\sqrt s$ 内对 $f$ 的一行二点和至多为 $C a_s^2 s^{-(3-q)/2}$，整行至多为 $C a_s^2$，由[二点幂上界](../arm/power.md#每个小窗上的输入)即得。将 (1) 的体窗端按离 $z$ 是否超过 $\sqrt s$ 分类即可，例如 $\psi(r)=C(\omega(\sqrt r)+(1+r)^{-(3-q)/2})$ 可用。

以下保留待接合路 $\gamma$ 的无向边集和普通点支撑 $S$，记 $p$ 为路后振幅。对一张线 $\ell$，各层至多一点、各点权至多 $1/s$。假定 $K_h(f,x)\ge b a_s^2$ 于其支撑。用[另一条测试路的 Jensen 式](potential.md#用另一路作测试)和 (2) 即得
$$
 \begin{aligned}
 \mathbb E\left[\sum_x\ell_x
       \left(\log\frac{K_h(f,x)}{K_{p,h}(f,x)}\right)_+
                                     \,\middle|\,E\right]
      &\le C_b\sum_{x\in\operatorname{supp}\ell,\ z\in S}
          \ell_x\,G_\infty(x,z)\psi(\min\{s,|x-z|\}),\\
     G(f,f)-G_p(f,f)&\le C a_s^4\psi(s)|S| .                        \tag{3}
 \end{aligned}
$$
第一式允许线不在支撑上。第二式逐 $p$ 成立，是[探针命中上界](../arm/path.md#一个独立探针的命中与范围)。两式中的 $G,K_h$ 是未抽 $\gamma$ 时的普通图二点。若路径另有 Ising 端标，测试路计算前删去额外端标，保留纵场。

## 近旁平移

取 $S$ 内跨越连续 $s$ 层的点列 $x_j$，每层一枚，取 $2\le r\le s$。在垂直时间轴的平面内将整列平移一次，位移均匀于半径 $r$ 的格点方片。按 $1/s$ 给各点权。对固定的 $z$，平移平均给
$$
 \mathbb E_{\rm shift}
  \sum_x\ell_x G_\infty(x,z)\psi(\min\{s,|x-z|\})
                   \le \frac{C}{s}\,r a_r^2\,\eta(r),
               \qquad \eta(r)\to0 .                               \tag{4}
$$
事实上时间差大于 $r$ 的各层由 $1<q_-<2\Delta$ 的二点幂上界求和，代价至多 $C r a_r^2\psi(r)/s$。时间差至多 $r$ 的层各有 $O(r^2)$ 个候选位置，每个点只出现一次，权至多 $1/(s r^2)$。将距 $z$ 超过 $r$ 的点直接按 $C a_r^2\psi(r)$ 估计，其余点按上一节的体窗分离估计，得到 (4)。可以取 $\eta(r)=C(\psi(\sqrt r)+r^{-(3-q)/2})$。

故若整张路径满足
$$
                         |S|\,r a_r^2\eta(r)\le C_* s ,              \tag{5}
$$
可只看 $E$ 选择位移，使 (3) 第一式右端为常数。再要求所用位移的候选位置有 $K_h(f,x)\ge b a_s^2$。以至少 $1/2$ 的条件概率有 $K_{p,h}(f,\ell)\ge c a_s^2$，由 Markov 和 Jensen 得到。这里只按平移平均取一次有利位移，不能在 (3) 中把已看过 FK 表的任意选择当作确定线。

例如取 $r=\lfloor\exp(c_0\sqrt{\log s})\rfloor$，$c_0$ 充分小。设线点所需的完整盒、纵场和路径满足[整盒重抽](../arm/box.md#结论)的原图条件，采用普通 XY 路径。若 $(G_\infty-G)(f,f)\le\epsilon a_s^2$ 且体窗上 $m_i(h)\le\epsilon a_s$，$\epsilon$ 可依赖 $C_*,b$，则下列支撑都足以保证给定 $E$ 后原簇以一致正概率具有至少 $c a_s$ 的体窗质量，
$$
              |S|\le \frac{C_* s}{r a_r^2\,\max(\eta(r),r^{-1})}.       \tag{6}
$$
确实 (6) 蕴含 $|S|\le s^{1+o(1)}=o(a_s^{-2})$，故 (3) 第二式的损失为 $o(a_s^2)$。对所选线用[余图接合](../arm/attach.md#量化的余图条件)及整盒重抽即可。这里 $1/(r a_r^2)=r^{2\Delta-1+o(1)}$ 已趋于无穷。结论仍要求路径在同一体窗尺度下足够稀疏，没有控制一般的稠密支撑。

## 幂距离与稀疏支撑

取 $\eta_0>0$ 充分小，使[删去低响应点的重抽](../arm/prune.md#幂距离)在 $D=\lfloor s^{\eta_0}\rfloor$ 的误差趋于零。再任取
$$
                0<\epsilon_0<(2\Delta-1)\eta_0,\qquad
                0<\eta_0<1 .
$$
设在距体窗 $f$ 至多 $C s$ 的范围，路径跨越连续 $s$ 层，且
$$
                              |S|\le s^{1+\epsilon_0}.              \tag{7}
$$
这里计入**整条路径**的支撑。要求该窗及距所选路径点至多 $D$ 的全部候选位置，各自有半径 $l$ 的普通完整无场邻域，且 $W_l\le\epsilon a_s$，$W_l$ 是外正钉扎中心磁化，$\epsilon$ 充分小。要求候选位置还满足所引重抽的局部完整条件。取普通 XY 横向开路，则对所有符合上述条件的边支撑 $E$，
$$
        \Pr\left\{\sum_{i\in A} f_i r_i\ge c a_s\mid E\right\}
                        \ge c                                                     \tag{8}
$$
一致于充分大的 $s$。$A$ 是含原路径的横向 FK 簇，$r_i$ 是原图横向绝对值。这里允许原纵场在这些邻域之外任意大。

先说明从局部完整性获得未抽路时的响应。对需要的任意两点 $i,j$，
$$
     G_\infty(i,j)-G(i,j)\le W_l^2/2,\quad
     m_i(h)\le W_l,\quad K_h(i,j)\ge G_\infty(i,j)-W_l^2 .
$$
第一式在全格自由耗尽图中把两座完整邻域的并集以外全部正钉扎。正钉扎产生的两点磁化至多 $W_l$，故由[正场核夹逼](../arm/vacuum.md#记号与抽路)，钉扎后的横向核至少为 $G_\infty(i,j)-W_l^2/2$，这里已取耗尽极限。另一方面这个核至多是两邻域并集内的自由零场核，再增边即至多为 $G(i,j)$。第二式在原图中先把一座邻域外正钉扎即可。第三式再用同一核夹逼。于是所有候选点都有 $K_h(f,x)\ge b a_s^2$。

现在 (7) 给 $|S|=o(a_s^{-2})$，取 $r=D$ 时 (5) 左端为 $o(s)$。所以 (3) 给出体窗方差条件，平移所得的线以至少 $1/2$ 概率有余图响应下界。由[体窗与线](../arm/attach.md#量化的余图条件)在余图取得有固定正概率的大簇，最后用[幂距离重抽](../arm/prune.md#幂距离)即得 (8)。这一步不需要二荷消失的速率，甚至把 (3) 内的 $\psi$ 换成常数也足够。

在[大曲率纪录的窗链](../amplitude/chain.md#假设与窗口)中，取 $s=\lfloor R T^{-\zeta}\rfloor$、$\theta/\Delta<\zeta<1$，距端和侧边都至少 $cR$ 的位置可用 $l\asymp R$，此时 $W_l=o(a_s)$。式 (7) 是额外的几何输入，尚未证明一般贯穿满足它。若支撑伸出很远，(3) 第一式可逐点保留衰减，第二式用[带权平方和](potential.md#有界势的线)即可，因而 (7) 并非必要。
