# 只读辅助桥的前段时，额外根传到哪个活动端

**研究推导，待复核。** 合用[两枚活动点的公式](../largefield/two.md)和[完整桥的倒响应比](density.md)。在主桥上冲处，再把一条辅助桥读到它不会承担额外根的时刻。即使辅助桥的活动响应任意弱，主桥的根与响应仍按同一倍数改变。新图上这枚根倒数与辅助桥读完后的条件均值之差落在一段显式区间内，区间长度就是两端直接接合比。

## 顺序与记号

用[两臂试验](../largefield/two.md#两臂试验)的有限图列，固定整数 $N\ge2$，零场球面铁磁，实色用 $X=\sqrt2s^1$，含实际半径。初图非负窗 $F$ 有方差一，四点亏损趋零。取两条共表指定桥，都以 $F$ 为终窗，给各自取 $[0,F]$ 中的非负起窗，初图响应各有正底。先在主桥任一真实停法停下，不看辅助桥，保留尚未读完的主桥。再从头读辅助桥到自己的一个真实停法，允许用主桥已有的报告，不预读两条桥的余段。只计两臂都还未读完的部分。用完整共表测度除以初始总质量。

设两个活动点为 $i,j$，前者属于主桥。主桥停下的图记为 $q_0$，两条前缀均已扣除的图记为 $q$，辅助桥进一步读完、主桥仍停在原处的图记为 $q_1$。写
$$
 \begin{gathered}
   W_i=V_q(i,F),\qquad W_j=V_q(j,F),\qquad
   W_{ij}=\|\Pi^q_{iF;jF}\|,\quad R=W_iW_j/W_{ij},\quad
                  h=V_q(i,j)/W_{ij},\\
   W^0=V_{q_0}(i,F),\quad W^1=V_{q_1}(i,F),\\
   a_l=(V_{q_l}(F,F)-1)_+\quad(l=0,1),\qquad
                  d=(V_q(F,F)-1)_+.
 \end{gathered}
$$
沿用[额外根的指定端](../largefield/subset.md#记号与结论)，以 $\mathcal C\subset\{i,j\}$ 表根所对应的活动编号。取该页的联合聚点，同时可加入任意仅看两条前缀的紧度量读数，用 $\mathcal H$ 表截至此处的极限报告，含 $d,a_0,R,h,\mathcal C,W_i/W^0$ 等报告极限，比值可先紧化。$R,h$ 在此试验下紧。$q_1$ 的读数也取联合极限，未加进 $\mathcal H$。

## 结论

在 $\{j\notin\mathcal C\}$，几乎处处有
$$
   \boxed{\quad
        0<W_i/W^0<\infty,\quad
         d=a_0 W_i/W^0,\quad
         a_1=d W^1/W_i,\quad R=1+d h.
   \quad}                                                          \tag{1}
$$
比值均指**先算格点比再取极限**。尤其 $i\in\mathcal C$ 当且仅当 $a_0>0$。在 $a_0=0$ 时三个响应彼此的比均为一。如果 $a_0>0$，令 $T=1/d,\ T_1=1/a_1$，则对每个 $s>0$，
$$
 \boxed{\begin{aligned}
     T&\le \mathbb E[T_1\mid\mathcal H]\le T+h,\\
     \mathbb E\left[\frac1{T_1+s}\ \biggm|\ \mathcal H\right]
         &\le\frac1{T+s}+\frac{T h}{s(T+s)^2},\\
     \mathbb E\left[\frac{(T_1-T)^2}{T_1+s}
                               \ \biggm|\ \mathcal H\right]
         &\le h(1+T/s).
 \end{aligned}}                                                     \tag{2}
$$
从而在 $h=0$ 处两图的根完全相同。若 $h>0$，只获得条件界，没有将其改为等式。

在[宽纪录的真实两桥](../largefield/rank.md#三维可见跳跃)上，若辅助桥在所选时刻没有可见跳跃，则自动 $j\notin\mathcal C$。具体为三维零场最近邻单位球面，固定有限 $N\ge3$，偶周期磁化率端点及该温度的周期热力学极限，W 和 $3/2<\rho<2$ 的宽二荷纪录与共同子列，可积纪录亦可。各磁窗取同一大光滑体窗内的非负光滑体窗。比如把辅助桥读到任一固定正定标时间，只保留两条尚未终止的部分。可见参考桥在该确定时刻无跳，故即使主桥选在大跳中，(1)–(2) 也可用。

## 从直接接合项得到反向估计

设 $z=W^1/W_i$，这里小写 $z$ 仅指比值。给定两条前缀，读完辅助桥的余段 $\gamma$ 的条件律在有限图上恰是
$$
    z\,dU,\qquad dU=\frac{W_i}{W_{ij}}\,d\mu^q_{jF}(\gamma).
$$
所以 $\mathbb E[1/z\mid\text{两条前缀}]\le R$。记 $t=\sqrt{2s}$，$s>0$，$P_s$ 是在 $q$ 上加 $tF$ 纵场的配分比，$K_s(u,v)$ 是同图的横向二点。换图至 $q_1$ 后记 $P_s^1,K_s^1$，并记
$$
           r_s=P_s^1/P_s,\qquad
                       B_s=K_s^1(i,F)/K_s(i,F).
$$
用[一根弱腿的反向实场行式](../arrival/linear.md#一根弱腿的两场亲和度)，起腿 $j$、终窗 $F$、探针 $i$，得
$$
 \begin{aligned}
   \int r_s(B_s-1)^2\,dU
    &\le-\frac{2W_i}{W_{ij}\,t^3 K_s(i,F)^2}
                \left.\partial_u K_{j,i}(tF+u\mathbf1_i)\right|_{u=0}\\
    &\le \frac{W_i K_s(j,i)}{s W_{ij}K_s(i,F)} .
 \end{aligned}                                                       \tag{3}
$$
末步舍去非负的两根横腿一根纵腿磁矩，剩下的纵向均值由转动为 $t K_s(i,F)$。用这个弱起腿版本很重要，$V_q(j,F)$ 不需要固定正底。

下文在 $\{j\notin\mathcal C\}$ 读极限。按[一枚根的公式 (1)–(2)](../largefield/two.md#两臂试验)，
$$
 \begin{aligned}
    P_s&\to e^s(1+d s),&
    K_s(i,F)/W_i&\to 1/(1+d s),\\
    \frac{W_i}{W_{ij}}K_s(j,F)
          &\to 1+\frac{d h}{1+d s},&
    K_s(j,i)/W_{ij}&\to h/(1+d s).
 \end{aligned}                                                       \tag{4}
$$
确实 $R=1+d h$，活动端 $i$ 自己插入以后不留根，单独插 $j$ 则留下 $d/R$。无根情形同取 $d=0$。末式将 $i,j$ 用另一根轴连接，不接纵场，故只有直接接合桥的末图配分，按[换接后的同窗极限](../largefield/subset.md#换接和两种号)它归一到 $W_{ij}$ 后趋于 $h e^s$。$j,F$ 一项的极限可连同任一固定阶的 $s$ 导数使用，由同样的复紧集收敛。

主桥的停法没有看辅助桥，所以先读完辅助桥再按主桥规则停下，可用[完整桥的同倍公式](../largefield/ratio.md#两图都有单根公式)，
$$
   P_s^1\to e^s(1+a_1 s),\qquad
   K_s^1(i,F)/W^1\to 1/(1+a_1 s).
$$
保留辅助桥本次停下成功的筛选只限制原有结论。由此 $r_s B_s/z\to 1$。将 (3) 左侧看成条件概率下的
$$
              (r_s B_s/z)\,(B_s+1/B_s-2)
$$
的均值。右侧由 (4) 趋于 $h/s$。故在联合极限中 $0<z<\infty$，且
$$
   \mathbb E\left[b_s+1/b_s-2\mid\mathcal H\right]\le h/s,
                  \qquad b_s=z\frac{1+d s}{1+a_1 s}.
                                                                    \tag{5}
$$
为取条件下极限，可在报告中并入 (3) 的右侧及全部带场量在固定正有理参数的读数，先乘非负连续报告测试及右侧的连续截断，再取极限，用左侧非负性。去截断及限制在所需的报告事件均在极限中进行。若 $s>0$ 固定时 $z$ 趋于零或无穷，则 (5) 左侧的被积量发散，故此两支都没有质量。

最后使正整数 $s\to\infty$，(5) 迫使 $b_s$ 的极限为一。因此 $d=0$ 与 $a_1=0$ 等价，两者为零时 $z=1$，两者为正时 $a_1=z d$。完整桥同倍公式已给 $a_1=a_0 W^1/W^0$，且 $W^1/W^0$ 有正有限极限，在 $a_0=0$ 时为一。故 (1) 成立。

## 剩余桥的倒数

在 $d>0$ 时，令 $Y=1/z=T_1/T$。由 (5) 中 $b_s=(T+s)/(T_1+s)$ 立得 (2) 末行，而 $\mathbb E[Y\mid\mathcal H]\le R$ 给出首行上界。

要得下界，对 $K_s(F,F)$ 用[倒响应比的反向实场 (4)–(5)](density.md#反向实场)的同一平方，积分测度换成本页的 $U$。给定格点报告，令
$$
        L_s=K_s(F,F),\qquad J_s=(W_i/W_{ij})K_s(j,F).
$$
得
$$
   \int r_s (K_s^1(F,F)-1)^2\,dU
    \le -(\partial_s J_s)/s
          +2(L_s-1)\partial_s J_s+(L_s-1)^2 J_s .
$$
由 (4) 及其导数，$L_s\to1+d/(1+d s)$，$J_s\to1+d h/(1+d s)$。把 $dU$ 换成条件概率乘 $Y$，与 (5) 同样取非负量的下极限，得到
$$
       \mathbb E\left[\frac1{Y+d s}\ \biggm|\ \mathcal H\right]
         \le \frac1{1+d s}+\frac{d h}{d s(1+d s)^2}.
$$
这正是 (2) 第二行。将它改写为
$\mathbb E[s(T_1-T)/(T_1+s)\mid\mathcal H]\ge- T h/(T+s)$，令 $s\to\infty$ 得首行下界。

本页处理的是一条辅助桥固定在某个切口再读完。尚未把 $T$ 在任意两个中途切口之间也比较成条件单调的过程。
