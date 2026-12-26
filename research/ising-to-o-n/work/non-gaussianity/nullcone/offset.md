# 同图两次任意偏移接触只损失一个普通因子

**研究推导，待复核。** 取三维最近邻铁磁单位球面，固定有限整数 $N\ge3$，在[偶周期磁化率端点及其选态](../continuation/README.md#阈值态与单位)工作。下面的二阶估计不要求 Wick、普通两点的离轴下界或用磁窗亏损剔除例外位置表。交换时把分母与同号偏导一起估计，只需一枚格点腿连接磁窗的下界。

## 位移配对

沿用[任意配对](../continuation/scales/ordinary.md#任意配对的盒平均)的记号。令 $z=s^1+\mathrm i s^2$，$g_r=\nu(z_0\bar z_{re_1})$，$b_r^2=\nu(z_0^2\bar z_{re_1}^2)$，$g=g_R,\ b=b_R$。固定
$$
     1<\rho<3/2,\qquad b_l\le C_0 b (R/l)^\rho\quad(1\le l\le R).
$$
$R$ 为二进数，先固定 $R$ 再取充分大的偶周期体积。对[真桥的分离盒和端窗](../continuation/meeting/critical.md#在同一侧放好两端) $I,f$，端窗按 $\langle(s_f^1)^2\rangle=1$ 归一。取 $\Pi_2$ 为两条指定 $f\to f$ 同图桥的未归一测度。记 $I_i^a$ 为桥 $a$ 实际访问 $i$ 的指示，$T_i^a$ 为其时间。对 $(RI\cap\mathbb Z^3)^2$ 上任意概率表 $\lambda$，只要求两边缘的最大原子都至多 $C_1 R^{-3}$，有
$$
 \boxed{\quad
   \int\left(\sum_{i,k}\lambda_{ik} I_i^1 I_k^2\right)^2d\Pi_2
                         \le C b^3 g .
       \quad}                                                        \tag{1}
$$
指示可全部或部分换成时间。与[一般阶的普通单位](forest.md)相比，四个普通因子中三个可换成二荷单位。只取 $\lambda_{ik}=0$ 于 $i\ne k$ 时，[同点的三组比较](triangle.md#可积纪录上的逐格相遇)把第四个也换成二荷单位。

## 三色及一对内边

取两个编号 $i,k$ 为正组，用 $P_x=z_x/\sqrt g$，两个编号 $j,l$ 为负组，用 $P_x=\bar z_x/\sqrt g$，同组位置允许相同，仍按编号计数。暂取跨组最小距离
$$
   r=\min\left(R,\ \min_{a\in\{i,k\},\,c\in\{j,l\}}|a-c|_\infty\right)
$$
至少为一。固定 $\rho<s<3/2$，写 $L=(R/r)^s$，$\zeta=\min(1,b/g)$。由[普通四腿比较](../../continuity/cut.md#两个交叉配对)，$\zeta\asymp b/g$。设 $Y=(e_1+\mathrm i e_3)\cdot s_f$，可使
$$
                   \langle P_xY\rangle\asymp1                       \tag{2}
$$
在整个观测盒成立。如有必要，按[端窗补入轴点邻域](../continuation/decay/fast.md#可允许的常数项)给未归一窗添一块非负光滑窗，仍保留分离空带。方差只增大固定倍数，以补入后的窗证明上界即可，因为指定配对的未归一测度对四枚端权分别正线性。

四个编号各取零、一或两份，所得表为 $J$，总份数为 $m$，有两份的编号数为 $q(J)$。定义
$$
    F_h(J)=L^{-h}\left\langle Y^{m-2h}\prod_{a\in J}P_a\right\rangle
                            \quad(0\le 2h\le m).
$$
由三个颜色的内积，所有质量非负，每项恰有 $h$ 对格点腿互连。先证
$$
          F_0(J)\lesssim\zeta^{q(J)},\qquad
          F_1(J)\lesssim\zeta^{q(J)} \quad(m\ge2).                    \tag{3}
$$
第一式是[全接到端窗的上界 (3)](../continuation/decay/fast.md#可允许的常数项)。更重要的是，对任一不满两份的编号 $a$，
$$
       \frac{F_0(J+a)}{F_0(J)}
             \lesssim \zeta^{q(J+a)-q(J)} .                          \tag{4}
$$
事实上 $F_0(J)/m!$ 是同号生成式
$\langle \exp(\bar z_f+\sum_a t_a z_a/(2\sqrt g))\rangle$
在零点的对应混合偏导。有限连通正耦合图上分母严格正。由[同号偏导负相关](../reconnect/pin.md#钉点后的同号源)，添加 $a$ 的偏导比值可用只保留此前 $a$ 的份数时的比值上控。已有一份时用 $F_0(2a)\lesssim\zeta$ 和 (2)，没有时直接用 (2)，阶乘只给固定常数。

当 $J$ 至多含两个不同编号时，(3) 第二式用[一对内边的三类基本表](../continuation/decay/fast.md#只留一对格点腿互连)。两个单编号由普通增长，一个加倍和一个单编号由[近远端 (3)](../twoplane/regular.md#结论)，两个加倍由[单桥二访 (2)](../continuation/scales/border.md#结论)。这些基本表只需该对异组编号距离至少 $r$，因各次直接用实际距离的上界再放大至 $L$。同组为零。

其余情形从 $J$ 从三个不同编号各取一枚格点腿组成 $U$，写 $J'=J-U$。用[两表交换 (1)](../stair/even.md#交换)，第一表为 $F_1(J)$ 的腿，第二表为 $F_0(J')$ 的腿，冻结所有公共腿后恰余 $U$ 和一枚 $Y$。指定 $Y$ 并平方，得
$$
        F_1(J)\lesssim\sum_{a\in U}
                  \frac{F_0(J'+a)}{F_0(J')} F_1(J-a).
$$
这里取 $U$ 的三枚来自三个不同编号，故 $q(J'+a)-q(J')=q(J)-q(J-a)$。代 (4) 归纳即证 (3)。不要求 $J'$ 的质量有统一下界。

## 两对内边

有
$$
              F_2(J)\lesssim\zeta^{q(J)-1}\qquad(m\ge4).             \tag{5}
$$
先看 $m=4$。至多一个加倍时，直接由[空表交换](../stair/even.md#交换)抽出普通配对，每条非零边至多 $CL$，足够。两个加倍时用跨组二荷轴值上界，得更强的 $C\zeta^2$。同组时为零。

$m\ge5$ 时必有加倍编号 $a$。与表 $(P_a,Y)$ 交换，冻结共同的一枚 $P_a$ 及一枚 $Y$，指定第一表多余的一枚 $P_a$。另一枚若为 $Y$，第二表变成 $F_0(2a)$ 的腿，若为格点腿 $P_v$，须取异组 $v$。除以 (2)，得到
$$
     F_2(J)\lesssim
          F_0(2a) F_2(J-a)
          +\sum_{v\in J\ {\rm 异组于}\ a}
                  F_1(2a+v) F_1(J-a-v).
$$
首项仅在 $m\ge6$ 时列入。它由归纳给所需上界，和式由 (3) 及 $q(J-a-v)\ge q(J)-2$ 也给同样的界。这里 $v$ 若来自加倍编号，其在新第二表中只有一份，这就是 (5) 仍损失一次 $\zeta$ 的地方。

取四个编号全部加倍。按[十二腿切口](../continuation/scales/groups.md#再固定四枚腿)，只留第一桥读 $i,j$，第二桥读 $k,l$，原始颜色因子每桥为二。还原八根格点腿的权和两条内边，得
$$
       \int T_i^1 T_j^1 T_k^2 T_l^2\,d\Pi_2
                     \lesssim g^4 L^2\zeta^3\lesssim b^3g L^2 .
$$
由[给定两份访问集合的比较](../continuation/scales/ordinary.md#去掉时间并对位置求和)可换成四个访问指示。

## 对两张表求和

独立按 $\lambda$ 抽 $(i,k)$ 与 $(j,l)$。四个跨组点对中每一对的两位置独立，故 $\Pr(r\le u)\lesssim (u/R)^3$ 于 $1\le u\le R$，$\Pr(r=0)\lesssim R^{-3}$。非零档有 $\mathbb E[\mathbf1_{\{r>0\}} L^2]\lesssim1$，因为 $2s<3$。零档只留 $I_i^1 I_k^2$ 并用[一桥一访 (6)](../continuation/scales/groups.md#盒平均和例外表)的 $C b^2$。由 $g\gtrsim b\gtrsim R^{-\rho}$，有 $R^{-3} b^2\lesssim b^3 g$，证得 (1)。

特别地，对[小盒平均接触](../continuation/scales/ordinary.md#任意配对的盒平均)，$Q=\Pi_2/|\Pi_2|$，所有相容分辨率均有
$$
                 \mathbb E_Q S_h^2\lesssim\zeta^{-1}.
$$
对沿此列的单窗亏损 $d$，在[单窗稀有事件 (4)](../continuation/scales/ordinary.md#单窗亏损给出的显式稀有事件)的原分辨率和原事件上，可把其中的 $\eta$ 换为 $\zeta$，直接对 $\mathbb E_Q[S_h\mathbf1_E]$ 用 Cauchy 即可。若只需在依赖亏损的一个分辨率上获得正底概率，已有[大窗的证明](../continuation/decay/fast.md#结果)结合[单窗覆盖](../continuation/decay/one.md#一个预先固定的体窗即可)。本页未把任意位移表的 (1) 提高到 $C b^4$。
