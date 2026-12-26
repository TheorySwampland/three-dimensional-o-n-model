# 加一个真切口后，跨层二访只剩相遇处停留过少

**研究推导，待复核。** 采用[双侧总停留](residence.md)的三维最近邻 $\beta_\chi$ 自由 XY、$A,B,P,f$、$Y_l=l^{o(1)}$、普通历史及 $\preceq$。距离用最大范数，$L_s=\max_{2^j\le s}(2^j)^{3/2}a_{2^j}$。

## 相互分离的三处切口

固定 $0<\epsilon<1/4$。三个点 $x,y,w$ 位于 $Q_{2R^2}$，最小间距至少 $s$，最大间距至多 $l$，$R^{4\epsilon}\le s\le l\le 4R^{1+\epsilon}$。末端 $i,j$ 距三点都至少 $c R^{1-\epsilon}$，且 $i,j\in Q_{2R}$。则
$$
  \boxed{\qquad
       C(2x+2y-2w-i-j)
           \preceq R^{C\epsilon} a_R R^{-3/2} s^{-3}
                                     (L_l/L_s).
        \qquad}                                                     \tag{1}
$$
该式不限于 $s,l$ 同阶。与[生成树点态界](forest.md)相比，这里只有一枚负二荷标记，可以在它处保留全部 $L_s$。

令 $s_0=\max(1,\lfloor c_1 s R^{-2\epsilon}\rfloor)$，$c_1$ 充分小。取 $a\le s_0$ 为达到 $L_{s_0}$ 的二进纪录点，$v=w+a e_1$，$W=G_{wv}\asymp a^{-3/2}L_a$，$D=v-w$。则
$$
                L_a\gtrsim R^{-\epsilon} L_s .
$$
令 $S$ 为最后达到 $L_R$ 的二进纪录点。则 $S\ge a$。在每个 $p=x,y$ 的 $S$ 至 $10S$ 壳取一枚 $y_p$，距 $x,y,w$ 均至少 $S$，故 $G_{p y_p}\asymp a_S$。为免 $v$ 靠近 $y_p$，要求 $y_p$ 距 $v$ 亦至少 $S$，按体积可行。

负标签分为两组。普通标签为 $i,j,y_x,y_y$，标记处标签为 $w,v$。置
$$
   \begin{array}{c|cccc}
        b&i,j& y_x,y_y & w&v\\ \hline
        B_b & R^{3\epsilon}a_R & a_S & s^{-3/2}L_s & s^{-3/2}L_s\\
        h_b & R & S & s & s\\
        \alpha_b&1&1&L_a&W
   \end{array}
$$
$u=x,y,w,v$ 对每个普通标签 $b$ 有 $G_{ub}\lesssim B_b$，距离至少 $cR^{-\epsilon}h_b$。$p=x,y$ 对标记处标签也成立，且 $G_{pw}\asymp G_{pv}=o(W)$。这是[滑动红外](../../infrared/scale.md)、$a\ll s$ 及[相对梯度](../../large-charge/directionalratio.md#结论)的结果。$a\le c_1sR^{-2\epsilon}\le4c_1 R^{1-\epsilon}$，可取 $c_1$ 保证 $v$ 距 $i,j$ 都足够远。

置 $C_D(U)=C(D+U)/W$。对 $p,q\in\{x,y\}$ 允许重复，有
$$
 \begin{aligned}
   C_D(p-b)&\preceq B_b/\alpha_b,\qquad
                 C_D(p-y_p)\gtrsim a_S,\\
   C_D(p+q-b-c)&\preceq R^{C\epsilon}
     \frac{B_b B_c}{\alpha_b\alpha_c}
                 \min\left(1,\frac{L_{r(p,q)}}{\min(L_{h_b},L_{h_c})}\right).
 \end{aligned}                                                       \tag{2}
$$
一腿上界对普通点用 Wick，对 $v$ 消去，对 $w$ 用[真空两侧界 (2)](envelope.md#真空下的两侧增益)，负荷重复得到 $1/L_a$。下界用 Ginibre 和反向 Wick 得 $C(D+p-y_p)\ge W G_{p y_p}-G_{pw}G_{v y_p}$，误差为小量。

若 $b,c$ 都是普通点，取第二荷表为 $p-y_p$，按[差方向交换 (3)](../../large-charge/dipole.md#输入和交换)从 $v$ 出发，
$$
 \begin{aligned}
   W G_{p y_p} C_D(p+q-b-c)\le {}
     & C(p+q-b-c) C(p+v-w-y_p) \\
     &+ C(p+q-w-c) C(p+v-b-y_p)\\
     &+ C(p+q-w-b) C(p+v-c-y_p).
 \end{aligned}                                                       \tag{3}
$$
保留重合时的中性标签。第一项用真空两侧界和 Wick。第二项写 $d=r(p,q)$，$t=\min(r(p,w),r(q,w))$。由真空两侧界，
$$
 \begin{aligned}
 C(p+q-w-c)&\preceq R^{C\epsilon} W B_c \min(1,L_d/L_t),\\
 C(p+v-b-y_p)&\preceq R^{C\epsilon} B_b a_S \min(1,L_{d+t}/L_R).
 \end{aligned}
$$
第一式用 $G_{pw},G_{qw}\lesssim W$，且 $t\le 4 R^{1+\epsilon}+1$，$L_t\lesssim R^{\epsilon/2}L_R$，所以普通负端可能先截短尺度所失至多 $R^{O(\epsilon)}$。第二式用 $r(p,v)\lesssim d+t$ 及两普通负腿所给尺度。乘积的两段历史比合为至多 $C\min(1,L_d/L_R)$，第三项也如此。这就证得 (2) 在两枚普通点的情形。特选 $y_p$ 作第二表，避免了用 $G_{pb}$ 作分母。

若有一枚负标签为 $v$，消去后直接应用真空两侧界。当另一枚为 $w$ 时负荷合并，得到所需 $1/L_a$，若另一枚为 $v$，多余的 $1/W\ge1$ 可舍弃。剩下 $b=w$ 且 $c\ne v$，以 $p-w$ 作第二表，
$$
 \begin{aligned}
  W G_{pw} C_D(p+q-w-c)
     \le{}& C(p+q-w-c) C(p+v-2w)\\
           &+ C(p+q-2w) C(p+v-w-c).
 \end{aligned}
$$
首行第二因子至多 $R^{o(1)}G_{pw} W/L_a$。次行第一因子相对于 $G_{pw}G_{qw}$ 取得负侧 $1/L_s$ 及正侧 $\min(1,L_{r(p,q)}/L_s)$。若 $c$ 普通，次行第二因子至多 $C W B_c$；若 $c=w$，两行相同。由此 (2) 也成立。

取负源
$$
  \omega
     =\frac{\delta_i+\delta_j}{a_R}
       +\frac{\delta_{y_x}+\delta_{y_y}}{a_S}
       +\frac{s^{3/2}}{L_R}(L_a\delta_w+W\delta_v).
$$
按 (2)，$C_D(p-\omega)$ 在固定正数和 $R^{C\epsilon+o(1)}$ 之间，且
$$
             C_D(p+q-\omega^2)\preceq
                         R^{C\epsilon} L_{r(p,q)}/L_R .
$$
用[树边的同号比较](forest.md#对每条树边使用一次同号比较)，
$$
      C_D(2x+2y-\omega^4)\preceq R^{C\epsilon} L_l/L_R^3.
$$
仅取 $i,j,w,v$，乘回 $W$，所得为
$R^{C\epsilon+o(1)} a_R^2 L_l/(s^3 L_R L_a)$。由 $a_R\lesssim R^{-3/2}L_R$ 及 $L_a\gtrsim R^{-\epsilon}L_s$ 得 (1)。

## 内部距离上的二访

给定 $\theta,\nu>0$，可取 $0<\gamma\ll\min(\theta,\theta\nu)$。有 $\kappa>0$，使除 $O(R^{-\kappa})$ 的质量外，对任意 $v\in Q_{R^\kappa}$，任意两个相遇位置 $x,y$ 若
$$
                 r\le |x-y|_\infty<2r,\qquad r\ge R^\theta
$$
其中 $r$ 为二进，且同一路相应两时刻之差小于 $|x-y|_\infty^{3/2-\nu}$，则必须
$$
  \boxed{\qquad
      r\le R^{1-10\gamma},\qquad
        L_{rR^{-\gamma}}>R^{-\gamma} L_{r R^\gamma}.
       \qquad}                                                      \tag{4}
$$
第二条件的 $R^{-\gamma}$ 可单独换成 $R^{-\sigma}$，任意固定 $0<\sigma\le\gamma$，允许 $\kappa$ 依赖 $\sigma$。这项小改动很重要，因为 $L$ 本身的上幂为 $1/2$。

只须先作 $v=0$，允许固定倍大窗。距上端 $r>R^{1-10\gamma}$ 的部分按[远盒少步界](island.md#各连接段有足够多的选择)，取 $\gamma$ 充分小即可。以下设 $r\le R^{1-10\gamma}$，且
$$
              L_{rR^{-\gamma}}\le R^{-\sigma} L_{rR^\gamma}.
$$
仍作[相遇与末端的分离](../first.md#丢掉靠近端点的相遇)，要求各末端到所有相遇点至少相距 $4R^{1-\gamma}$，并把两路限于 $Q_{R^{1+\gamma}}$。假设近步号发生在 $A$，则按[整路总停留 (1)](residence.md)于 $B$，在 $x$ 的半径 $2r R^{2\gamma}$ 盒内，至少有
$$
                c r^{3/2} R^{-5\gamma/2}
$$
次到达。取整可先将 $\sigma$ 缩小一半，$d$ 向下、$h$ 向上取整。按[有限桥的集合矩 (3)](../../large-charge/finitebridge.md#结论)同时要求每个半径 $s=rR^{-3\gamma}$ 的盒中至多 $R^\gamma s^{3/2}$ 次到达，代价幂小。故删去 $x,y$ 两座 $s$ 盒后，仍有至少一半的选择。任一所选位置 $w$ 到两末端均至少相距 $2R^{1-\gamma}$。

固定 $x,y$ 给第二条路三次切口。按[三次切口](../drift/blade.md#三次切口)对三次按任一次序断开，设先后为 $x',w',y'$，即得上界
$$
     C\sum_{i,j} f_i f_j C(2x'+2y'-2w'-i-j)
            \preceq R^{C\gamma}R^{-3/2}r^{-3}.
$$
求和限于给定末端分离要求。这里在 (1) 取 $\epsilon=\gamma$、$l=4rR^{2\gamma}$，利用 $L_l/L_s\lesssim R^{5\gamma/2}$。对 $w$ 求和再除上述选数，指定 $x,y$ 同时被 $B$ 访问且满足这些条件的质量至多
$$
                        R^{-3/2+C\gamma+o(1)}r^{-3/2}.             \tag{5}
$$
因而无须先证明第一、第二时刻之间在 $B$ 上有足够多的步。第三枚切口可任取于两时刻之外。

最后，$A$ 在所给大盒内总步数积分至多 $R^{3/2+3\gamma+o(1)}$，由[单访计重](../../large-charge/twotrail.md#单点次数与访问概率)与[端窗一访](charge.md#所有尺度)。每个步号只查至多 $C r^{3/2-\nu}$ 个近步号，由独立性和 (5)，这一层费用至多 $R^{C'\gamma+o(1)}r^{-\nu}$。取 $\gamma$ 充分小，求和后保留固定负幂。对平移用两倍端窗并取并界即得 (4)。

## 只剩没有充分增长的区间

结合[任意间距有限盒](cluster.md)，每个固定 $n$ 有 $\theta,\gamma>0$，可取充分小的固定 $\sigma>0$。除幂小质量外，任何非空且能用 $n$ 座幂小盒覆盖的相遇表，必有一对相遇点的二进间距 $r$ 满足 (4)，其中用任意事先固定的 $R^{-\sigma}$。若这类事件的质量沿一列不是幂小，可逐次令 $\sigma\downarrow0$ 取子列，得到
$$
              R^\theta\le r\le R^{1-10\gamma},\qquad
              L_{r R^\gamma}/L_{r R^{-\gamma}}=R^{o(1)} .
$$
这里还未排除这一历史最大值平台，也没有将其等同于 $X_s/s^{3/2}$ 本身在整段内都接近最大值。
