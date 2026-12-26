# 近邻平移的首相遇位置及全部更早相遇

**研究推导，待复核。** 沿用[平移稳定性](shift.md)的三维最近邻自由 XY、$\beta_\chi$、$P$、$J(v)$、$R=2^j$ 和 $\mathcal E$。在第一条步列 $A$ 上，对每个 $v$ 按首次到访顺序列出 $A\cap (B+v)$ 的**不同**格点。记第 $i$ 个的位置为 $Z_i(v)$，首访步号 $T_i(v)$，只在 $i\le J(v)$ 定义。

存在 $\mathcal E'\subseteq\mathcal E$ 同样有正下密度，及常数 $\kappa,c>0$。取 $j\in\mathcal E'$ 和 $v,w\in Q_R$，写 $\xi=(1+|v-w|)/R\le1$。则对于任意正整数 $m$，
$$
 \boxed{\begin{aligned}
   P\{\exists\, i\le J(w)\wedge m,\ n<T_i(w),\
       A_n\in B+v,\ |A_n-Z_i(w)|>R\xi^\kappa\}\\
     \lesssim \exp(Cm)\big(1+R^3 b_R^2\big)^2\,\xi^c .
 \end{aligned}}                                                     \tag{1}
$$
这里允许在较早的平移 $v$ 已有任意多个不同交点。与[相同位移的第一批](../first.md)思路相近，使用[两枚二荷的联合幂降](pair.md)后，位移差可达 $R^{1-\epsilon}$，$\epsilon>0$ 任意固定。该版本估计每一对给定平移，不按全部平移并界。

## 纪录之间的距离

固定 $c_0>0$ 小于 $\mathcal E$ 的下密度一半。在 $\mathcal E$ 中只留每个后缀区间 $(i,j]$ 都满足
$|\mathcal E\cap(i,j]|\ge c_0(j-i)$ 的 $j$。
按[后缀筛选](../virial/slope.md#两项同时的单向比较)，每段前缀从右至左删去不交的违反区间，累积删去的 $\mathcal E$ 指标数至多为前缀长的 $c_0$ 倍。因此余集 $\mathcal E'$ 仍有正下密度。

令 $\theta>0$ 充分小，取 $\kappa=c_0\theta/4$。只证 $\xi$ 充分小的情形，在 $j$ 之前最后 $\lfloor\theta\log_2(1/\xi)\rfloor$ 步里有指标 $i'\in\mathcal E$，其 $s=2^{i'}$ 满足
$$
                      R\xi^\theta\le s\lesssim R\xi^{2\kappa}.
$$
这是因为最后 $\lceil 2\kappa\log_2(1/\xi)\rceil$ 步仅占所保证指标数的一半左右。因此 $R\xi^\kappa\ge 8Ls$，$L$ 为[联合幂降](pair.md)的常数，且 $R\xi\le s$。本页所有隐常数允许依赖历史指数和 $L$。

## 去掉近端和远行

两种位移分别把第二条路平移到所选位置，端窗均由双倍大窗控制。按[首相遇的近端计数](../first.md#丢掉靠近端点的相遇)去掉任意两端距小于 $4Ls$ 的情形，同桥费用 $\lesssim X_{4Ls}/X_R$，异桥费用 $\lesssim (s/R)^3$。再以六面镜像及滑动红外去掉两路有一条离开 $Q_{R\xi^{-\theta}}$ 的情形，至多付 $C\xi^\theta$。此处只对原来两条独立步列计，平移后可用两倍盒。

还需去掉任一相遇点距某端小于 $4Ls$ 的情形。记 $P_0$ 为普通无限臂一访，$B_l=\max_{u\le l}(u/l)^\rho b_u$。
按[全尺度一访 (2)–(4)](../virial/charge.md#所有尺度)，原端窗或双倍大窗均记为 $f$，有
$$
 \begin{gathered}
    H_{if}(x)\le P_0(i-x) G(x,f)+G(x-i)P_0(x,f),\\
    G(x,f)\lesssim\sqrt{a_R},\qquad P_0(x,f)\lesssim b_R/\sqrt{a_R},
        \qquad H_{ff}(x)\lesssim b_R,\qquad
    \sum_{Q_{4Ls}}P_0\lesssim s^3 B_s\lesssim s^3(R/s)^\rho b_R .
 \end{gathered}
$$
故由[普通桥访问](../../large-charge/twotrail.md#单点次数与访问概率)和独立性，一枚端点的此项费用至多
$$
  \sum_{x\in Q_{3R}} H_{ff}(x)\sum_{|i-x|\le4Ls} f_i H_{if}(x)
     \lesssim R^3 b_R^2\big[(s/R)^{3-\rho}+X_{4Ls}/X_R\big] .
$$
$\rho<3$ 且 $X_{4Ls}/X_R\lesssim (s/R)^{1+\alpha}$。两张位移表的所有例外合计符合 (1)。

## 在较晚的不同交点处截短

记 $y=A_n,\ z=Z_i(w)$。在 (1) 的事件上把第二条路移到 $B+w$，则它访问
$y_*=y+w-v$ 和 $z$。截取 $A$ 至 $z$ 的前缀 $A^-$，保留 $z$。由[截短](../first.md#在较晚的接触处截短)可用 $C\sqrt{a_R}$ 乘到 $z$ 的普通桥权控制这枚前缀，未定的后端已按 $f$ 求和。把可能的前缀长度放开求和，余下的是两条完整步列。

保留 $A^-$ 到访 $y$、$B+w$ 到访 $y_*,z$ 及两访问集交点至多 $m$ 个的条件。它们只读端点及两张访问集。因此由[固定访问集 (3)](../drift/multiplicity.md#对两个访问集直接比较)，可改用同图指定配对步列权乘 $e^{Cm}$。这一步不要求在给定访问次序以后仍有相同的重数估计。

恢复两条有序路，对所需访问各取一枚标记。把 $A^-$ 的起点记为 $i_0$，第二桥的端点 $j_0,k$ 按经过 $y_*,z$ 的方向记，计入两个方向。按[三个切口 (3)](../first.md#在较晚的接触处截短)，同图部分至多
$$
     C\, C(2y+2y_*+k-3z-i_0-j_0)
                   \lesssim a_s b_s^4(R\xi/s)^\gamma .
$$
最后是[近二荷与远三荷 (1)](pair.md)。两种位移的端点和交点都经过上述筛选，移动 $|v-w|$ 后所有异号间隔仍至少 $Ls$。

计入 $y,z$ 选择和三枚窗的总质量，所得费用至多
$$
 \begin{aligned}
   C e^{Cm} a_R^{-1} R^6 \xi^{-6\theta}
                        a_s b_s^4(R\xi/s)^\gamma
    &\lesssim e^{Cm}(R^3 b_R^2)^2
             \xi^{(1-\theta)\gamma-(9+4\rho)\theta}.
 \end{aligned}
$$
用到 $a_s\le(R/s)^3 a_R,\ b_s\lesssim(R/s)^\rho b_R$。令 $\theta$ 充分小使指数为正，即证 (1)。

## 绝大多数平移的共同位置

若 $Y_R=R^{o(1)}$，给定 $0<\epsilon<1$，取充分小固定 $\eta>0$。除 $O(R^{-\eta})$ 的 $P$ 质量，在 $J(0)>0$ 上，至少 $1-R^{-\eta}$ 比例的 $v\in Q_{\lfloor R^{1-\epsilon}\rfloor}$ 同时满足
$$
    J(v)\ge m=\lfloor\eta\log R\rfloor,\qquad
    \max_{i\le m} |Z_i(v)-Z_1(0)|\le R^{1-\eta}.
$$
事实上第一项用[相交稳定 (2)](shift.md)，第二项按先后次序对 $0,v$ 和 $v,0$ 各用一次 (1)，再平均 $v$ 用 Markov。相同步号一定给出相同的 $A$ 位置。原位移的前 $m$ 个也在此盒内，且 $J(0)\ge m$，用 $v=w=0$。交换两个桥、反读任一桥都可同时得到结论，各种排序的首位置允许不同。

特别，对一项固定正质量，$A,B$ 各有全局确定于该对步列的子集
$$
           A'=A\cap (Z_1(0)+Q_{2R^{1-\eta}}),\qquad
           B'=B\cap (Z_1(0)+Q_{2R^{1-\eta}}),
$$
使上述绝大多数 $v$ 有 $|A'\cap(B'+v)|\ge m$。正质量来自 $\mathcal E'$ 保留的四点亏损及[独立两桥相交下界](../drift/near.md#独立步列的形状比较)。所给小盒仍可以比平移区域大一个幂次，不能据此推出交点数有正的幂指数。
