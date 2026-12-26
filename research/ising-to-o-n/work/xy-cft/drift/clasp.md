# 二荷中介所需的两个原格上界

**研究推导，待复核。** 三维最近邻临界 XY，取 $\beta_\chi$ 的自由态。沿用[真二荷与裂腿](../exact.md)的记号
$$
   G_{ij}=C(i-j),\qquad K(i-j)=C(2i-2j),\qquad
   a_r=r^{-3}\sum_{Q_r}G,\quad b_r=\sqrt{K(r e_1)},\quad d_r=b_r/a_r .
$$
若 $E$ 为两枚正标签，$F(E,J)=C(E-J)$。两标签同点 $x$ 时写 $2x$。取 $3/2<\rho<2$，令
$$
     A_l=\max_{s\le l}(s/l)^\rho a_s,\qquad
     B_l=\max_{s\le l}(s/l)^\rho b_s .
$$
最大值在二幂上取，$l$ 也向下取成二幂。称 $s$ 合格若 $B_s\le C_* b_s$，$C_*$ 固定。所有常数容许依赖这些参数及固定几何。由[合格壳 (3)](../../embedding/association/residence-power.md)，$A_s\asymp a_s$，同尺度普通二点、真二荷和无限臂一访分别与 $a_s,b_s^2,b_s$ 可比，任一固定倍率也合格，只改常数。

## 外距不必合格

给两座直径至多 $s,t$ 的团 $E,J$，$s,t$ 合格，跨距介于 $r$ 与 $C r$，$r\ge 100\max(s,t)$。则即使 $r$ 不合格，
$$
  \boxed{\qquad
                   F(E,J)\lesssim B_r^2/(d_s d_t).
        \qquad}                                                      \tag{1}
$$
同点团允许直接取宽度一，这时不付小尺度代价。假设 $s\le t$。令 $M$ 是四条跨边中最大的 $G$。由[历史比 (1)](../virial/ratio.md)，
$$
             d_t\lesssim d_s,\qquad B_r/d_s\gtrsim A_r(s/r)^{\rho-1}.
$$
若 $M\le L B_r/d_s$，$L$ 是足够大的固定数，则 (1) 由 Wick 上界成立。否则取达到 $M$ 的边在 $J$ 内的一端为锚点。其到 $E$ 的 $8s$ 邻域的二点都与 $M$ 可比，因[分离差分](../../ward/flux/chart.md)的变化至多 $C(s/r)A_r$。这里该差分只用两点隔面的 $O(A_r)$ 范数乘积。无限臂一访至多 $C B_r$，除以实际二点后至多 $C d_s/L$。用[单段 (4)](../pole/split.md#二荷纪录处的一段)，
$$
                    F(E,J)\lesssim d_s^{-1}
                                     \sum_{x\in E} F(2x,J).
$$
对每个 $x$，置 $M_x=\max_{y\in J} G_{xy}$。若 $M_x\le L B_r/d_t$，则[无穷远三角 (2)](cone.md#小锥和两端)给 $F(2x,J)\lesssim B_r M_x\lesssim B_r^2/d_t$。否则换到 $J$ 用同样单段，右侧只剩两项同点 $K/d_t$，仍给所需上界。直接同点的一侧也可从头跳过。这就证明 (1)。

## 用一次镜移分开两枚真中介

取 $s\ll R$ 两个合格半径，$x=0$，远团 $Q=y+y'$ 满足 $|y|,|y'|\asymp R$，且 $y_3,y'_3\le0$。允许 $y=y'$，设
$$
           q_R=\begin{cases} b_R & (y=y'),\\ a_R & (y\ne y').\end{cases}
$$
设 $z,w$ 都在 $s e_3+Q_{\delta s/10}$，其中 $\delta>0$ 足够小固定。则
$$
    \boxed{\qquad
         C(2x+Q-2z-2w)\lesssim b_s^2 b_R q_R .
       \qquad}                                                       \tag{2}
$$
这是[真中介同壳 (2)](../pole/pinned.md#同壳上界)在两个合格尺度上的版本，不要求普通场全列极限。省去中介间距远小于 $s$ 时的额外增益。该增益在真二荷有可积上盖时不必使用。

在高度最接近 $(1+\delta)s/2$ 的坐标整面作反射 $\theta$。有
$$
            C(2x+Q-2z-2w)
                   \le C(2x+Q-2\theta z-2w).                        \tag{3}
$$
事实上[折角的系数 (4)](../../embedding/association/harmonic-fold.md#折叠后的系数)在每份固定的边重数上给出比较。把 $x,y,y'$ 所在侧作为正侧，则第一张角表的荷不变。第二张角表的荷除二后，左侧读数对应一张全非负表 $B+C$，右侧仅把来自 $z$ 的单位荷 $C$ 反向。
用 $f_{B+C}\le f_{B-C}$ 即得 (3)。当 $y,y'$ 不重合时，有些坐标为半整数；按[含奇次数的位置比较 (1)](../../embedding/association/harmonic-array.md#全部谐波的同侧比较)，在平移的整数网格上仍有同一系数不等式，此处 $2B,2C$ 都是整数非负表。先在反射对称的有限盒上算再取极限即可。

以下以 $z$ 表镜移后的点。可取 $s$ 充分大，故 $|x-z|\asymp\delta s$，$|x-w|,|z-w|\asymp s$。于是由 Ginibre 和反向 Wick 上界，
$$
 \begin{aligned}
         F(x+y,z+w)&\ge G_{xz}G_{yw}-G_{xy}G_{zw}\\
                    &\gtrsim a_s a_R .
 \end{aligned}                                                       \tag{4}
$$
因为[逐点尺度比较](../../continuity/prediction.md#逐点的尺度比较)给 $G_{xz}\gtrsim a_s/\delta$，$G_{zw}\lesssim a_s$ 的常数与小 $\delta$ 无关。取定 $\delta$ 后，所有近团内部的三点距离都与 $s$ 可比。

用[差向交换](../../large-charge/dipole.md)把 (3) 右端和 (4) 的左端相乘，从差荷 $x+y'-z-w$ 的 $y'$ 出发，积至多为
$$
       C(2x+y-z-2w)\, C(Q+x-2z-w)
                         + (z\leftrightarrow w).
$$
首因子由[单远端界 (6)](visits.md#一条辅助远边和-n-1-枚短偶极)至多 $C a_R b_s^2$，该处两枚双荷加一枚普通近腿的估计只用 $s,R$ 的合格性。也可直接在该因子与 $u-w$ 间从 $y$ 交换，$u$ 取离 $x,w,z$ 各约 $s$ 的一点。到 $u$ 的一项给 $C(2x+u-z-2w)G_{yw}\lesssim a_s b_s^2 a_R$，由[分离荷表 (5)](../../embedding/association/harmonic-array.md#任意分离构形)。到 $z$ 或 $w$ 时另一因子分别成为 $F(y+u,z+w)$ 或 $F(y+u,2w)$，各至多 $C a_R a_s,C a_R b_s$；留下的近因子分别至多 $C b_s^2,C b_s a_s$。除以 $G_{uw}\asymp a_s$ 即可。

对第二个因子用 $y-z$ 作另一份，从 $y'$ 交换，
$$
   G_{yz}\, C(Q+x-2z-w)
       \le F(Q,2z) F(x+y,z+w)+F(Q,z+w) F(2z,x+y).
$$
这里 $F(Q,2z)\lesssim b_R q_R$，$F(Q,z+w)\lesssim b_R q_R/d_s$，由 (1) 的同点情形或[单段 (4)](../pole/split.md#二荷纪录处的一段)。
更具体地，$Q$ 为普通对时并不限制其直径；$F(Q,2z)$ 用同尺度三点，若 $d_R/d_s$ 小就在 $z,w$ 用单段，否则直接 Wick。若 $Q$ 是真点，前项直接是二荷二点，后项由 (1)。再用
$$
       F(x+y,z+w)\lesssim a_R a_s,\qquad
       F(2z,x+y)\lesssim a_R b_s
$$
由普通 Wick 和[任意两腿的三点界 (1)](../../embedding/association/residence-power.md)，得 $C(Q+x-2z-w)\lesssim a_s b_R q_R$。交换 $z,w$ 两界不变，除以 (4) 完成 (2)。有界 $s$ 时先抽取从 $Q$ 出发的两根腿和它们的实际伙伴，至多付 $C b_R q_R$，其余至多为一，调整常数即可。

## 普通中介

仍取 $s\ll R$，不要求 $y_3,y'_3$ 的符号。两张普通点对 $I,J$ 的四枚标签均离 $x$ 约 $s$，同号点可重合，则
$$
         C(2x+Q-I-J)\lesssim a_s^2 b_R q_R.                        \tag{5}
$$
按[实际配对分组](../stress/ring.md#保留真实配对)，先将 $2x$ 所接的两枚伙伴和它一起读出，至多付 $C a_s b_s$。剩下两枚与 $Q$ 的读数至多 $C b_R q_R/d_s$，正如上段。这里只需四枚标签在相同的固定倍内，所用的小团直径可把 $s$ 换为其固定倍数。
