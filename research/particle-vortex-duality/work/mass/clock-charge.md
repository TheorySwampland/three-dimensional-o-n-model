# 由有隙长波谱恢复实际单极质量

**条件定理，研究推导待复核。** 接[两温度的真空谱匹配](hot-charge.md#结论)，也可从[齐次磁通比较](../lattice/uniform.md#输入与结论)或直接给出下列匹配。只看一个固定物理耦合处方；$t_i$ 表升温一侧的实际质量平方增量，可以取真实单侧值。$R_i\to\infty$。区别于[低谱有限的条件 (4)](../lattice/hinge.md#允许有限多低质量的条件)，下面的锥定位版本不对阈下谱点数作假定。

## 假设与结论

设 $\mu>0$，有
$$
 \begin{aligned}
  A_i(q)&=c_e^2 f_{t_i}(q^2),\qquad
  F_i(u)=R_i A_i(u/R_i)\longrightarrow F(u)\quad(u>0),\\
  F(u)&=\int \frac{u^2}{u^2+M^2}\,d\sigma(M),
      \qquad \inf\operatorname{supp}\sigma=2\mu,\qquad
                 0<\int M^{-2}\,d\sigma(M)<\infty,\\
  &\limsup_i R_i m_1(t_i)\le\mu .
 \end{aligned}                                                     \tag{1}
$$
$m_1$ 是[真实荷一扇区](packet.md#结论)的物理谱底。末项例如由单极二点匹配和[热磁场可见](../radial/purity.md#热磁场在原格质量尺度上可见)给出。这里要求实际真空乘子收敛，不是单凭弱极限律内的二阶矩。

假设 $m_i=m_1(t_i)>0$ 最终成立，且有下列两组之一。

* **锥定位。** 在每个 $1/m_i$ 尺度有[质量单位的流表示](../radial/representation.md#结论)与[类空锥外等价](../radial/cone.md#结论)的输入。包括一致正的中性相对隙、整荷一扇区的简单最低壳与共同相对余隙、在此长度上的静态真空压强上界等。可用任意子列再取共同表示。
* **割面。** 每个 $m_i$ 有[形状因子和散射的条件](../radial/dispersion.md#单一通道的条件)，在 $2m_i$ 以下只允许有限个正质量，且对应 $b_{*,i}$ 有共同正下界。可取[候选穿越](../radial/graph.md#结论)的各项充分条件。此处用荷一。

最后只须下列两项之一。
1. $R_i$ 递增且 $R_{i+1}/R_i$ 一致有界。不要求该比值趋于一。
2. 在任意稀疏列上，$\sup_i\chi_i/R_i<\infty$，$\chi_i=c_e^2\int M^{-2}d\rho_{t_i}(M)$。

则
$$
        \boxed{\qquad
       R_i m_1(t_i)\longrightarrow\mu,\qquad
           \frac{\chi_i}{R_i}\longrightarrow\int M^{-2}\,d\sigma(M).
        \qquad}                                                    \tag{2}
$$
实际单流质量满足 $0<\liminf R_i m_J(t_i)\le\limsup R_i m_J(t_i)\le 2\mu$。割面版本另有 $R_i d_J(t_i)\to2\mu$ 及 $R_i\inf_{b\ne0}m_b(t_i)\to\mu$，其中 $d_J$ 为[删有限集后的下端](../lattice/hinge.md#允许有限多低质量的条件)。无阈下极点时亦有 $R_i m_J(t_i)\to2\mu$。锥定位版本未给这些额外取等。

## 排除质量比趋零

两组条件都给
$$
                     A_i(m_i)\ge c m_i,\qquad m_J(t_i)\ge c m_i . \tag{3}
$$
第一项在锥定位情形由[真空低频读数](../radial/cone.md#真空低频读数不能消失)，在割面情形由[圆盘下界 (3)](../radial/dispersion.md#结论)直接取得。第二项分别是中性相对隙和[阈下 Blaschke 因子](../radial/scaling.md#趋近临界真空)的结果。因 $A_i(m_i)\le m_i^2\chi_i$，给定第二项长度假设时便有 $R_i m_i$ 正下界。

现在用第一项长度假设，记相邻比至多 $B>1$。按[正频率等度性](calibrate.md#确定一个实际质量)，(1) 首行在正频率紧集上一致。只须取 $2\le R_j/R_i\le4B$，充分大 $i$ 时必有
$$
                            A_i(q)\le A_j(q)\qquad(q>0).
$$
否则依[同族的逐频率序](../guard/response.md#结论)有反序，取失败列使 $R_j/R_i\to a\in[2,4B]$，得 $F(u)\le a F(u/a)$。除以 $u^2$ 后令 $u\to0$，与 (1) 矛盾。若比值更大，从 $R_i$ 起反复取至少前一长度两倍的第一个长度，每步比值至多 $2B$，直到末端相差至多 $4B$，最终一步比值仍至少二。故上述序对所有 $R_j/R_i\ge2$ 成立，起始下界统一。

若某列 $R_i m_i\to0$，先固定任意小 $\epsilon>0$，取第一个满足 $R_j\ge\epsilon/m_i$ 的 $j$，$u_i=R_j m_i\in[\epsilon,B\epsilon]$，$R_j/R_i\to\infty$。于是
$$
 c\le \frac{A_i(m_i)}{m_i}\le \frac{F_j(u_i)}{u_i}
             \le B\epsilon\!\int M^{-2}\,d\sigma(M)+o_i(1).
$$
矛盾。此处借助的是**另一份实际质量**的二点上盖，不要求 $m_1$ 随 $t$ 连续或给定任何临界指数。

## 排除正的较低比值

设任一子列 $R_i m_i\to r\in(0,\mu]$。按[质量表示的加权收敛](calibrate.md#谱本身的传递和不可见端)，改到真实单极的质量单位后，单流谱
$$
          \frac{c_e^2}{m_i}(M\mapsto M/m_i)_*\rho_{t_i}
               \longrightarrow
                \frac1r(M\mapsto M/r)_*\sigma
$$
在有限质量段模糊收敛，且有共同 $(1+M^2)^{-1}$ 加权总量上界。极限谱底是 $2\mu/r$。锥定位情形可以再取共同表示，单流在任意实时间 Schwartz 测试上的真空平方由这些测度确定，尾部衰减足以传到极限，故该表示看到的正是右侧。由[锥局域交换子](cone-charge.md#结论)，该谱底至多二。割面情形有 $A_i(2m_i)=O(m_i)$，由[质量尺度的极限](../radial/dispersion.md#质量尺度的极限)得右侧在 $(2,\infty)$ 有几乎处处正的绝对连续部，也使谱底至多二。两者都迫使 $r=\mu$。

现在 (3) 给出缩放后的一致下隙，故可在加权弱收敛中直接传逆二次矩，得 (2)。实际单流上极限由 (1) 的支撑给出。若有割面条件，每份 $d_J(t_i)\ge2m_i$，再用[有限删除的共同上界](flux.md#结论)便有 $d_J(t_i)=2\inf_{b\ne0}m_b(t_i)=2m_i$。这只识别实际单流的首个聚点。共同表示中看不见的更低中性态仍可能存在。

## 实际阈值

若在[单一有隙目标的标尺](approach.md#结论)上满足以上条件，由温序与相邻长度比趋一，(2) 中的质量关系传至全部下侧接近方式，
$$
                     \ell_h(t)\,m_1(t\pm)\longrightarrow\mu
                                  \qquad(t\uparrow t_*).
$$
具体在 $R_j$ 为最后一个 $t_j<t$ 的长度时，取约 $(1-\epsilon)R_j,(1+\epsilon)R_j$ 的两个基准，实际增量严格夹住 $t$，而 $m_1$ 随增量不增，由真实二点序取指数率即可。再取 $\epsilon\downarrow0$。按[实际相界的端点位置](../lattice/hinge.md#端点位置)，单极质量消失的阈值也被识别。没有用这一推论消除最初给定列上的正质量及单壳条件。

## 稀疏列的另一项充分条件

可以不用相邻观察长度界，也不预设所选列的 $\chi_i/R_i$ 有界。一个不同的输入是在实际质量阈值左侧某个开区间中，$m(t)=m_1(t)>0$ 向右趋零，$t_i$ 最终都在其内，且对每个该区间的真实质量
$$
               A_t(m(t))\ge c m(t),\qquad
               \chi(t)\le C/m(t)                                   \tag{4}
$$
常数共同；每个正频率的 $A_t$ 随实际参数连续。连续性可用真空压强无折点及[单侧真空](../current/unique.md#结论)。例如 (4) 可在整个左区间一致满足锥定位假设时用[真空低频结论](../radial/cone.md#真空低频读数不能消失)。这里的区间只须靠近右端；给 (4) 后仍须在所选列保留主定理的锥或割面输入，才可排除正的较低比值。

事实上 $m(t)$ 不增，即使它本身不连续，在任意内点 $t$ 的左右数值极限 $m_-,m_+>0$ 仍满足
$$
                     c m_+\le A_t(m_+)
                             \le C m_+^2/m_- .
$$
右侧逼近时取 (4) 第一项传极限，频率也可动，由正质量表示在远离零的频率段等度连续。左侧用 $A_u(q)\le q^2\chi(u)$。故 $m_+/m_-\ge c/C$，排除任意大倍率的跳降。更一般地若实真空有跳，但两侧乘子之比有共同上界，同一证明只改变常数。

若 $R_i m_i\to0$，固定任意小 $\epsilon>0$，在 $t_i$ 左侧选 $u_i$ 使
$$
                      \epsilon\le R_i m(u_i)\le C'\epsilon .
$$
这由所给区间和有界跳比实现，$C'$ 可取略大于 $C/c$。于是 $z_i=R_i m(u_i)$ 满足
$$
              c\le A_{u_i}(m(u_i))/m(u_i)
                  \le F_i(z_i)/z_i\le C'\epsilon\int M^{-2}d\sigma+o_i(1),
$$
矛盾。这一附加条件把稀疏列中跨越空档的工作改到实际参数轴上。只凭点核的[一般左连续性](../gauge/escape.md#两个不同的右极限)不能推出有界跳比。

## 只在最轻的非零荷附近检验

在 (1) 下，设 $d_i=\inf_{b\ne0}m_b(t_i)>0$，并取一份
$$
                  d_i\le m'_i=m_{b_i}(t_i)\le(1+o(1))d_i .
$$
不假设下确界取得，也不预先固定 $b_i$。若在每个 $1/m'_i$ 上满足主定理的锥定位输入，各相对隙及静态压强的常数共同，并且有界相邻比的长度条件或 $\sup_i\chi_i/R_i<\infty$，则
$$
                R_i d_i\to\mu,\qquad R_i m_1(t_i)\to\mu,\qquad
                    \chi_i/R_i\to\int M^{-2}\,d\sigma(M).
$$
此结论不要求荷一壳本身简单或孤立。

确实由[大荷页的复盘界 (5)](large-charge.md#给交换子估计保留隙的幂)的静态压强版本，有 $|b_i|\le C$。重要的是其证明只需首个解析半径由隙决定，而解析模上盖由流能带界给出，未要求逐荷的点单极高能常数预先共同。再取列把荷固定即可。$m'_i\le(1+o(1)) m_1(t_i)$，所以仍有上极限界。前面的排零和锥局域论证对 $m'_i$ 原样成立，得 $R_i m'_i\to\mu$，再夹住 $m_1$。这里得到的是所有非零荷的共同下端，尚不推出 $R_i m_b(t_i)\to |b|\mu$ 对每个固定 $b$ 成立。
