# 加权远对平方和及齐次场定标

研究推导，待复核。取[齐次场初步界](loft.md)和[有限段的相对幂](turn.md)。借助[加权行和 (1)](raft.md)验证[加权检验 (R)](sandbar.md#只须一个加权平方和)。于是得到
$$
   \boxed{\qquad
    hm(h)s(h)^3\asymp1,\qquad
    \bar m(h_r)\asymp m(h_r)\asymp a_r,\qquad
    \bar U(h_r)\asymp U(h_r)\asymp b_r
         \qquad(h^{-1},r\in\mathcal R_1).
   \qquad}                                                         \tag{1}
$$
横线指先抽零场表再在条件角图加同一场。以下只考虑 $\tau=hm s^3\to0$ 的列。$A'$ 为加权行和的保留点，$\nu_i=l_i$，$v_i=\mathbf1_{A'}l_i/j_i^2$，$\lambda=hm$。$\mathscr L(x)=E_h [\Im P_0^2\Im P_x^2]$ 取真场值，$L_{ik}$ 是有限角盒条件核，均带原始真半径。

## 中等距离

按[真场六面反射](../distant/criterion.md#中等距离)，
$$
            0\le\mathscr L(x)\le C U^2 s/|x|
                                     \qquad(s\le |x|\le h^{-C_0}).
$$
这里 $C_0$ 可任意固定。每个固定 $h>0$ 先以[路径长尾](../passage/local.md#按步数的指数尾)排除横向谱的零原子，$s$ 附近的二荷付[真场 (1)](loft.md#先去掉未进入相对幂的短距)以后所得的全尺度上盖。

对 $s\le r=|i-k|\le s^{1+\alpha}$，$\alpha\in(0,1)$，将 $2L_{ik}$ 写成两份有场二荷词之差，用[同一端系数](loft.md#有场分离标签)，得
$$
  E\left[\mathbf1_{\{i,k\in A'\}}\nu_i\nu_k
         \left|\frac{\widehat L_{ik}}{U^2}
                      -\frac{\mathscr L(i-k)}{U^2}\right|^2\right]
                     \lesssim s^{-c},\qquad
              \widehat L_{ik}= L_{ik}/(j_i j_k).                   \tag{2}
$$
$c>0$ 可在 $\alpha$ 以前固定，因有限角盒直径上界固定，$A'$ 中所有出现的点权和端单位逆至多次幂。对 $s\le r\le K s$，$K$ 固定，(2) 与 $E l_i l_k\lesssim1$ 给按 $V/\lambda$ 归一的平方和至多 $C K^3 \tau$。对 $K s<r\le s^{1+\alpha}$ 用 $x^2\le 2ax+|x-a|^2$，其中 $x=\widehat L_{ik}/U^2,\ a=\mathscr L(i-k)/U^2\lesssim 1/K$。首项按[行和](raft.md)至多 $C_\varepsilon/K$，余项至多 $C\tau s^{3\alpha-c}$。先固定 $3\alpha<c$，再在 $s\to\infty$ 后令 $K\to\infty$。


## 远处按原单位工作

对 $r>s^{1+\alpha}$，只需在原计数、物理端不加权的证明中保留一个严格负幂。先重取[可用点集 $D,D'$](../distant/core.md#可用点)。单个确定点失败概率仍为负幂，$D$ 稠密，任一预定范围 $O(h^{-C_0})$ 可同时使用。说明输入的改动。

* 有场单表正矩只要求次幂精度，用[位置分解及短距](loft.md#有场分离标签)。在有限角图撤场后的大距上界，先按[三表夹逼](bracket.md#一座窗口上的夹逼)换至最高零场表，再补满到其全格。此时所有需用的零场词在标签间距 $l\ge s^\delta$ 上，由[高荷正矩](pallet.md#高荷正矩)及[相对幂](turn.md#结论)得 $s^{o(1)}a_l^e b_l^f$ 上盖，$\delta>0$ 任意固定。若以全格撤场图作比较，取硬角边界上界后按[小场余量](stair.md#原场和零场)付任意幂误差，正如[原可用点证明](../distant/core.md#证明)。对于有限图中切口后先撤场再补满的上盖，实际也可直接以最高零场表在全格付费。
* 撤场普通下界从低表的[允许阶负矩](slat.md)取得。在 $s^\delta\le r\le h^{-C_0}$ 的位置上，对每个预定固定阶 $z$ 选足够大的固定端盒，$\lambda_0[(G/T_B)^z]\le s^{o(1)}$。在 $r<s^\delta$ 则用同文 (1) 得 $s^{C_z\delta}$，先选 $z$，再缩小 $\delta$。

  故所需固定盒的每对 $s^{-\eta} G$ 下界只失任意预定概率幂，$\eta>0$ 可先选。回单点的稠密性只用零附近单点密度。对实际有限正场的普通下界仍按[行均方的有限盒比较](../distant/record.md#有限盒)取全格正场再退回，并未将低表全格零场读数直接作为较小盒的零场下界。
* 对[各端最近距离](../distant/nearest.md)和[平方和剂量 (1)](../distant/weight.md)，$d_t\lesssim d_r,\ a_r/a_t\lesssim(t/r)^\rho$ 的比较在 $1\le r\le t\le s$ 上可多付 $s^{o(1)}$，后式 $2-\tau$ 在此不用，取 $p<\rho<3/2$。确实 $t\ge s^\delta$ 时直接用相对幂，$t=s^{o(1)}$ 时由粗下盖即可。最近距离证明的二进链对费用相加。在剂量的[单枚插入 (3)](../distant/weight.md#给一枚新双荷付费)和[首次越界](../distant/weight.md#连续估计中的辅助标签)中只用于固定至多三枚二荷和两枚普通腿，故仍为次幂。特别 $b_t\le C b_s(s/t)^\rho$ 对所有 $t$ 有固定常数。短辅助腿处理用 $b_t\gtrsim t^{-4}$，最多改变其中 $C_2$ 的固定值。先给 $\gamma$，再取小误差使最终 $C_4\eta<\gamma/2$ 即可。


把 $A'$ 再交 $D'$、深处 $\operatorname{dist}(i,\Lambda^c)\ge 3 h^{-2}$ 及全部表上好事件，得 $A$。损失为 $o(V)$ 的期望 $\nu$ 质量，由 $A'$ 上的次幂权及上述各项的负幂。故取充分小固定 $\varepsilon$ 可令 $E\nu(A)\ge V/2$。按[远标记行均方 (4)](../distant/record.md#从单枚时间到行的均方)及[异常位置四次幂 (1)](../distant/exception.md#结论)，仍以原计数及 $A_{ik}=L_{ik}/U^2$ 得
$$
  \frac{\lambda}{V}
       E\sum_{\substack{i,k\in A\\ r>s^{1+\alpha}}}
                      A_{ik}^2
     \lesssim s^{-\theta}
           \frac{\lambda}{V} E\sum_{i,k\in A} A_{ik}
          +C s^{2\theta-c(\alpha)}
          + C s^{10\theta-\alpha}\tau .
$$
具体对非异常位置用 $A_{ik}^2\le2s^{-\theta}A_{ik}+2s^{2\theta}(d_{ik}+p_{ki})^2$。异常位置用逐对上界 $s^\theta$ 和每个半径 $r$ 档中至多 $C(r/s)^3$ 座格胞，四次幂求和中 $b_r/b_s\lesssim s/r$ 由 (1) 所用的严格相对幂。取 $0<\theta\ll\min(c(\alpha),\alpha)$，再取其余误差。首项的行积分至多 $s^{o(1)}$，因为在 $A$ 上可用 $A_{ik}\le s^{o(1)}\nu_i\nu_k\widehat L_{ik}/U^2$，再用[加权行和](raft.md)。

故整式仍为严格幂小，再乘 $v_i v_k$ 也无妨。合并 (2) 得[加权检验 (R)](sandbar.md#只须一个加权平方和)。该检验给 (1) 的真场结论，零阶[两种取表比较](loft.md#表比较和尺度的选择)给其余两项。本页的定标只对允许尺度成立，未把它以下的全部格距当作好列。
