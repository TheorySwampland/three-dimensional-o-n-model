# 原表角图的齐次小场与标准柱

研究推导，待复核。取[四分量无序带 (A)](interior.md#结论)的好参数。仍以零场真实表律 $\lambda$ 抽表；端场加在条件角图上，**不改表律**。设
$$
      a_j=\sqrt{g_j},\qquad h_j=1/(j^3a_j),\qquad
            \bar m(h)=\lambda m_0(a,h)
$$
这里 $j$ 表格距，$m_x(a,h)$ 是[逐表场](../loading/field.md#结论)的含半径第一色磁化。$\bar m(h)$ 先只用固定自由耗尽极限。对任意 $r$ 取 $\Omega=Q_{4r}\setminus Q_r$，内、外端固定第一轴正向，端点半径均取一。角图作用在 $\Omega$，内外场分别为 $v,u$，每条跨界边给 $\beta$ 倍的物理场。记
$$
              T_r^\circ(a)=K_{u+v}(u,v),\qquad
              T(R)=1+\max_{r\le R}\lambda T_r^\circ .
$$
$K$ 为含半径的横向单色核。$\mathcal T_r(a)$ 是[标准柱](../../../ising-to-o-n/work/os/vector/twist.md#把三维环带压到一个标准柱体)在给定表的条件角图中用实际半径、两端固定半径仍为一的同向转角曲率。

## 结论

若
$$
                       \bar m(h_j)\lesssim a_j                     \tag{M}
$$
于全部二进格长成立，则
$$
   \boxed{\quad
       \sup_R T(R)<\infty,\qquad
        T_r^\circ(a)+\mathcal T_r(a)\lesssim1
                          \quad\text{除去任意幂小的表概率}.
         \quad}                                                     \tag{1}
$$
后式同时成立于任一给定多项式区域内的全部平移，常数可依赖例外幂及区域幂。相应的[原表硬端读数](dock.md#结论)满足
$$
        \theta_R\lesssim a_R,\qquad
                   \sup_{x\in Q_{R^C}}B_R(x)\le R^{o(1)}a_R
$$
于同类事件。这里没有从零场相对幂直接断言 (M)。

更准确地，若 $T(R)$ 沿新纪录趋于无穷，取二进 $j\asymp R/T(R)^{1/3}$，则必有
$$
           \bar m(h_j)\gtrsim a_j\, T(R)^{\epsilon}
                                             \quad(\epsilon>0).
                                                                    \tag{2}
$$
因此只需在该类列上给出比每个正幂都小的倍率损失。典型表的结果不直接适用于硬端重新倾斜过的真实表。

## 在内窗另加齐次场

固定表后，按[内外分解 (6)](../../../ising-to-o-n/work/xy-cft/column/projection.md#用有限场改善单臂)，对任意正 $h$，
$$
                  \theta_{5r}\le\bar m(h)+\lambda T_r^\circ/(h |Q_r|).
$$
确实在 $Q_{4r}$ 的外齐向硬端图中，$Q_r$ 内各点的原场响应至少为其各自 $5r$ 大盒的中心响应。加 $h\mathbf1_{Q_r}$ 后再增加。对内盒求和并乘 $h$，按 Ward 将横向曲率的两端分出，一项在去掉外场后增加，补满格子并把内场加到全格，另一项把内场加至硬端，原内点半径再增至一均不减，用[相位 Rayleigh 比较](../../../ising-to-o-n/work/lee/phase/rayleigh.md#标签相位与重定向)。之后才平均表，用平移不变性。这同样给略放宽的整数半径版。按[四次历史权](dock.md#在原表上读硬边界的单点和小盒)，对任意固定 $c>0$ 足够小、$l\asymp cR$ 二进，
$$
              V_l\lesssim_c
                    \bar m(h)+T(R)/(h R^3).                         \tag{3}
$$
原始几档直接用一上估。尤其 $h=h_j$ 时第二项至多 $C_c a_j$。逐表角图按裸相位线性插值有 $T_r^\circ(a)\lesssim r$，故 $j\gtrsim R^{2/3}$。

## 中间带上的入口

先用 $\lambda T_R^\circ=T(R)-1$ 的纪录。中间半径 $3R/2\le |i|\le3R$ 的带内，$u,v$ 都在远处。取 $l\asymp cR$ 充分小固定，$R^{1/2}\le s\le c'R$ 二进且 $c'$ 充分小。以
$$
                  f=C_*[\bar m(h_j)+a_j]
$$
为上盖，$C_*$ 足够大。由[硬端对全部小窗 (3)](dock.md#结论)及 (3)，除去任意幂小的表概率，带内以下所有 $s$ 格窗的 $B_s(m)$ 均至多 $f$。若 $s$ 介于 $R^{1/2}$ 和 $l^{1/2}$ 之间可取更小的幂下限，这里 $l<R$。用[正场单根 (1)](mast.md#结论)，先要求 $f\le\rho_0 a_s$。

令 $\mu=\mu_{uh,h}$ 是从外端 $u$ 至两端全部场的实际横向路，$h=u+v$。采用[首入后的撤场比较](../../../ising-to-o-n/work/xy-cft/comparison/entry.md#首入后撤掉纵场)。以 $P_s(z)$ 为 $\mu$ 命中中间带内 $z+Q_s$ 的未归一质量，放大盒半径为 $(L+1)s$。在首次入口 $w$ 停下，余图为 $p$。此时 $B_s(m^p)\le f$。给定该前缀用正场单根，再用
$$
              G^p(w,F_s)\le 2K^p_h(w,F_s)+m_h^p(w) f
$$
将第一项按原前缀重拼到 $K_h(u,F_s)\le m_h(F_s)\le f$，第二项重拼到命中放大盒的质量。故在同一张图上
$$
             P_s(z)\le C(f^2/g_s)[1+P_{(L+1)s}(z)] .              \tag{4}
$$
两端含每枚实际读数振幅。这里从未将到外端后返回的那批路删去。

按[中间带的网格](../../../ising-to-o-n/work/xy-cft/comparison/entry.md#选择一圈中心)，取 $K=R/s$，以 $s$ 格长逐步加厚网格，向两侧每次约 $(L+4)s$，得到 $m\asymp_L K$ 圈。$Y_i$ 为第 $i$ 次加厚后全部中心的 $P_s(z)$ 之和。则
$$
  c K T_R^\circ(a)\le Y_0,\qquad
  Y_i\le C (f^2/g_s)(K^3+Y_{i+1}),\qquad
  Y_m\le C K^3 \mu\{\text{命中 }Q_{3R}\} .
$$
中式用 (4) 和放大盒覆盖重数。最后命中质量的表平均至多 $C T(R)$。具体按[整带返回费用 (4)](../../../ising-to-o-n/work/xy-cft/comparison/entry.md#无界纪录的真实路)在内部另加无穷强场，先撤下原 $v$，再把 $Q_{3R}$ 以固定多座 $r=\lfloor R/10\rfloor$ 盒覆盖。每个小盒与外端曲率由分片及相位增边上估为相应平移的 $T_r^\circ(a)$，因为各四倍盒都与外端分离且保留原表半径只需增添缺边。最后取表平均即可。取 $\rho_0$ 再小使中间系数至多 $1/2$，迭代得到
$$
               T(R)-1\lesssim K^2+
                         2^{-m}K^2 T(R)+o(1).                       \tag{5}
$$
坏表以 $T_R^\circ(a)\le C R$ 控制。

取 $s\asymp R/T(R)^{5/12}$，$K\to\infty$，$K^2=o(T(R))$。因此必有 $f>\rho_0 a_s$。而 $a_s/a_j\gtrsim (j/s)^{1/2}\gtrsim T(R)^{1/24}$，这证明 (2)。

## 从均值上盖到给定表

若 (M) 成立，则已证 $T(R)$ 一致有界。固定足够大二进 $K$，取 $s\asymp R/K$，$j\asymp R$，使 (4) 的系数至多 $1/2$。上述网格迭代在单表给
$$
      T_R^\circ(a)\le C K^2+
                 C K^2\,2^{-c_L K}
                        \sum_{z\ {\rm 有限批}} T_{\lfloor R/10\rfloor}^\circ(a,z)
$$
其中 $z$ 是相应平移。对任意固定多项式位置区域，从 $R$ 到 $R^{1/2}$ 同时使用这些估计，取足够大固定 $K$ 使所有项的系数和至多 $10^{-3}$，底层粗上盖为 $C R$，递推即可得 (1) 的环估计。每一层只需向外增加固定倍起始半径的平移，合计仍是多项式。对标准柱的一面按[两端分片 (5)](../../../ising-to-o-n/work/xy-cft/column/annulus.md#一次求和给-h)分成有限多座小片，以小片所在 $r=\lfloor R/32\rfloor$ 盒为内端，其四倍盒外为外端，补足位置和边，得 (1) 的柱估计。硬端结果由 (3)、(M) 及[单点正矩](dock.md#结论)直接给出。
