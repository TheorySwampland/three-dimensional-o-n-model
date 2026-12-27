# 一份低于邻域高度的输入可用早已出现的轨道在外端代替

**研究推导，待复核。** 固定[稍高矩比较](higher.md)的任一超滤。$\mathcal C$ 取 $q$ 侧所有如下非磁轨道。底能恰三，且在第 $0\le j=o(L)$ 层有真壁输入，$m\le1$、模至多 $d^{-o(1)}$，对该轨道有非零球面分量。取 $V$ 为所有对称磁层至三加 $\mathcal C$ 对应的正底轨道实线，含真空。完整行和 $\lambda_r$ 均按[同一壁](interval.md)及第零层格胞单位。

## 两档高度

给定固定充分小的 $\eta>0$，有 $\epsilon_0>0$，使不变实输入在 $1\le r\le d^{-\epsilon_0}$ 的壁上满足
$$
        |(1-P_V)\lambda_r F|
              \le\eta m_r(F)+d^{\epsilon_0}\|F\|_\infty .           \tag{1}
$$
这里 $\eta$ 只用于[严格高带的吸收](interval.md#在外端将可读坐标置零)，可预先固定。否则取 $\epsilon_0=1/n$，对任一固定 $n$ 都有超滤大集合上的反例。按 $m_r=1$ 归一，它们的模至多 $C d^{-1/n}$。取当前最长的合格前缀，得到 $n\to\infty$ 的反例列。其半宽及模都是 $d^{-o(1)}$，到最近的较大报告壁只损固定倍，并可保留非零分量。低底的全部非磁荷仍由[前史高度限制](restriction.md#结论)排除。按[真实低行识别](decay.md#在同一远壁拆开全部非磁低层)，这一列在 $\mathcal C$ 以外的某一三次正底轨道有非零分量，矛盾。

另一方面，任一已选轨道在半宽 $P=b^{\lfloor c L\rfloor}$，$c>0$ 固定充分小时，均有[低带制备 (2)](interval.md#中间单位)的同时版本
$$
        m_P(J_P)\le C,\qquad
        \|J_P\|_\infty\le d^{-o(1)},\qquad
                           P_V\lambda_P J_P=1_V .                  \tag{2}
$$
程序用本层报告，支在 $P/16$ 内。因见证明显早于 $P$ 所在层，所需对数高度为 $o(L)$，用[正底的终端制备](forward.md)即可。磁列及有限换基同原文。两档的作用不同，(1) 给一份固定正幂，(2) 只付任意小的幂。

## 在一张指定的外壁求替代

取[完整谱余项](terminal.md#扣尽全带后的衰减)的严格余量 $\zeta>0$ 充分小。给定 $x>0$ 充分小，$R=b^{\lfloor x\log_b(1/d)\rfloor}$，考虑
$$
          R/100\le r\le 10R^6,\qquad
         P=b^{\lfloor \theta\log_b R\rfloor},\qquad
              0<\theta<\frac{\zeta}{8(3+\zeta)} .
$$
令 $B$ 为任一不变实报告程序，支在 $P/16$ 内，满足
$$
      m_P(B)\le d^{-o(1)},\qquad
       \|B\|_\infty\le d^{-\epsilon_0/4},\qquad
                     |\lambda_r B|\le d^{-o(1)}r^{-3}.
$$
在 $P$ 的小固定比例壁上也给 $d^{-o(1)}$ 上盖。则有 $D_r$，支在 $P/16$ 内，只读第零层报告，使
$$
    \boxed{\qquad
       \|D_r\|_\infty\le d^{-o(1)},\qquad
             m_r(B-D_r)\le d^{-o(1)}r^{-3-\zeta/2}.
        \qquad}                                                    \tag{3}
$$
这一次的替代只要求在这一张 $r$ 壁上精确求解，程序本身可以随 $r$ 改变。

确实由 (1) 及[外端吸收证明](interval.md#在外端将可读坐标置零)，对 $P_V\lambda_r F=0$ 的输入，
$$
        m_r(F)\le C(P/r)^{3+2\zeta}m_P(F)
                                      +C d^{\epsilon_0}\|F\|_\infty ,
$$
起壁可按固定内缩加上小壁上盖。由 (2) 及此估计在一般 $F$ 上加回读数项，矩阵 $M=P_V\lambda_r J_P$ 的逆至多 $(r/P)^3 d^{-o(1)}$。具体地，用单位系数 $u$，先得
$$
       m_r(J_P u)\le C|Mu|+C(P/r)^{3+2\zeta}+d^{\epsilon_0-o(1)}.
$$
由 $|\lambda_P J_P u|\ge1$，逆传递的左端下界为 $(P/r)^3 d^{o(1)}$。选 $x$ 使 $6(4+2\zeta)x<\epsilon_0/4$ 即可吸收。置 $D_r=J_P M^{-1}P_V\lambda_r B$，系数仅 $d^{-o(1)}$。差在外端满足零条件，故再用吸收，按 $P\le C r^\theta$ 即得 (3)。常数和 $d^{-o(1)}$ 在所列 $r$ 上共同。
