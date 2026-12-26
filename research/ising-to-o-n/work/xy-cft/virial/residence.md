# 真相遇点周围的双侧总停留

**研究推导，待复核。** 取[任意间距相遇盒](cluster.md)的三维 $\beta_\chi$ 自由 XY、独立普通桥 $A,B$、端窗 $f$、测度 $P$、$Y_l=l^{o(1)}$ 以及外尺度 $R$ 的普通历史。沿用[裂腿的历史比](envelope.md)的 $L_l$、$\preceq$ 与 $r(x,y)=1+|x-y|_\infty$。$n_A(D)$ 表示 $A$ 在集合 $D$ 中的到达总次数，计重。

任给 $\sigma>0$。存在 $\kappa>0$，除去 $O(R^{-\kappa})$ 质量后，对所有 $v\in Q_{R^\kappa}$、$x\in A\cap(B+v)$ 及全部整数 $1\le d<h\le R$ 同时有
$$
 \boxed{\qquad
    L_d\le R^{-\sigma} L_h
       \ \Longrightarrow\
       n_A(x+Q_{h R^\sigma})\ge d^{3/2}R^{-\sigma}.
       \qquad}                                                      \tag{1}
$$
对 $B+v$ 同样成立。右端的 $R^\sigma$ 可换成任意给定的 $R^\tau$，$\tau>0$，只需把 $\sigma$ 同时缩到 $\min(\sigma,\tau)$ 先证较强陈述。用的是整条路的到达。尚未对相遇点的一侧或两次相遇中间的指定段给出这个下界。

## 在命中点旁加一条短路

先固定 $v=0$，允许端窗放大固定倍。先把 $h$ 改成达到 $L_h$ 的二进纪录点。因 (1) 的条件，改后仍有 $h\gtrsim R^{2\sigma}d$。置
$$
     w=\text{在 }x+Q_d\text{ 上的均匀概率权},\qquad
     g=\text{在 }x+(Q_{2h}\setminus Q_h)\text{ 上的均匀概率权}.
$$
取 $F_{wg}(q)$ 为平方半径表 $q$ 上的二点，含两外腿的实际半径。由[普通纪录的固定倍率比较](../winding/record.md#两方向的纪录传递)，$F_{wg}(1)\asymp a_h$。若整条路在此盒中停留太少，这份普通二点在余图中仍然可用。

具体地，固定 $0<\epsilon\ll\sigma$。去掉 $O(R^{-c_\epsilon})$ 的质量，使两路均留在 $Q_{R^{1+\epsilon}}$，每处相遇到各端距离至少 $4R^{1-\epsilon}$，由[靠近端点的相遇](../first.md#丢掉靠近端点的相遇)。还可要求每条路在任一半径 $l\ge1$ 的格盒中有至多 $R^\epsilon l^{3/2}$ 次到达。对所留盒内的二进半径和格点，用[有限桥集合矩 (3)](../../large-charge/finitebridge.md#结论)及任意大的固定阶数取并界即可，固定的倍数由先缩小 $\epsilon$ 吸收。

按[实际时间](../drift/triangle.md#两处时间切口)记 $T_z$ 为整条路在 $z$ 的总用时，$q=1-T$。由[平方半径导数 (2)](../drift/weight.md#一处实际平方半径的导数)，
$$
   0\le F_{wg}(1)-F_{wg}(q)\lesssim
           \sum_z T_z H_{wg}(z),\qquad H_{wg}(z)=\langle z_z^2\bar Z_w\bar Z_g\rangle.
$$
对任意 $z$，由[一访及无限臂 (2)–(4)](charge.md#所有尺度)分为两项，
$$
   H_{wg}(z)\preceq d^{-3/2} a_h + a_d h^{-3/2}
                                 \lesssim d^{-3/2}a_h .
$$
这里 $h$ 是 $L$ 的纪录。若 $l\le |z-x|_\infty<2l$、$l\ge 4h$，则
$$
                  H_{wg}(z)\preceq l^{-3/2} a_h (h/l)
$$
由滑动红外及同一无限臂界。故在违反 (1) 的步列上，内盒贡献至多 $R^{-\sigma+o(1)}a_h$，其外各壳之和至多 $R^{\epsilon-\sigma+o(1)}a_h$。于是
$$
                  F_{wg}(q)\gtrsim a_h                               \tag{2}
$$
在这些步列上与各允许的时间表同时成立。

## 余图收费

只给两端均在上述远处的桥计权，用 $f^x$ 表示 $f$ 删去 $x+Q_{2R^{1-\epsilon}}$ 的限制。则
$$
 \int T_x F_{wg}(q)\,d\mu_{f^x f^x}
     \lesssim C(2x+w-2 f^x-g)
     \preceq R^{C\epsilon} R^{-3/2} a_h\,\frac{L_d}{L_h}.            \tag{3}
$$
窗名表示对该枚荷按窗求和。第一步在 $x$ 内的某个用时切开，把两段都反向或保向使两段从 $x$ 出发。同时在余图加一条 $w\to g$ 普通桥，恢复原图后是三条同图指定配对的质量，见[时间切口](../drift/triangle.md#两处时间切口)及[余图再添一条路](../recurrent/stopping.md#剩余响应与后半路)。放开配对即得。可先取有限盒，此时 (2) 的普通二点下界在充分大的盒内成立，导数上界用全格的 $H$。各固定步列权及时间积分沿自由穷竭收敛，非负求和用 Fatou。

证明 (3) 第二步。固定 $x'\in\operatorname{supp}w$、$z\in\operatorname{supp}g$ 及 $i,j\in\operatorname{supp} f^x$。若 $d\gtrsim R^{1-\epsilon}$，与 $h\gtrsim R^{2\sigma}d,\ h\le R$ 矛盾。取负荷源
$$
         \omega=\frac{\delta_i+\delta_j}{a_R}
                       +\frac{h^{3/2}\delta_z}{L_R}
                       +\frac{\delta_y}{a_s},
$$
$s$ 为达到 $L_R$ 的某个二进半径，$y=x+4s e_1$。则 $s\ge h$ 可通过取最后的最大点保证。对 $p=x,x'$，三组源各自的普通读数至多
$$
            C R^{3\epsilon},\qquad C L_h/L_R,\qquad C .
$$
最后一组还有固定正下界。三组距两正点的距离下界分别为 $R^{1-\epsilon}$、$h/2$、$s$。故[真空裂腿 (2)](envelope.md#真空下的两侧增益)给
$$
       C(2x-\omega^2)\preceq R^{7\epsilon}/L_R,\qquad
       C(x+x'-\omega^2)\preceq R^{7\epsilon} L_d/L_R .
$$
任一对负标签只取正侧的 $\phi$，较短一腿所用 $L$ 由该腿的普通读数抵消。按[同号比较](forest.md#对每条树边使用一次同号比较)在 $x$ 的第一枚正荷上分别接上另一枚 $x$ 和一枚 $x'$，得
$$
       C(2x+x'-\omega^3)
              \preceq R^{14\epsilon} L_d/L_R^2 .
$$
只取 $i,j,z$ 三枚负标签，除所用权重再按实际窗求和，$f^x$ 的总质量至多 $C/\sqrt{a_R}$，故所求六点至多为
$$
           R^{14\epsilon+o(1)}\frac{a_R L_d}{h^{3/2} L_R}
                  \lesssim R^{14\epsilon+o(1)}
                                 R^{-3/2} a_h\frac{L_d}{L_h}.
$$
证得 (3)。

## 从时间到相遇

给定整条桥步列，若路过 $x$，则 $T_x$ 的均值有统一正下界。事实上再给定其余点的时间，除去真空比权，它服从 $\mathrm{Beta}(n_A(\{x\}),1)$，真空比在该点变化的上下比有界，仍见[二访的末段](../drift/triangle.md#足以控制任意两个交点间步数的一项)。故由 (2)、(3) 知所留步列路过 $x$ 却不满足 (1) 的质量至多 $R^{-3/2+C\epsilon-\sigma+o(1)}$。独立的 $B$ 经过 $x$ 再乘 $R^{-3/2+o(1)}$。在 $Q_{R^{1+\epsilon}}$ 上求和仍有固定幂降，只须取 $\epsilon$ 足够小。

$d$ 向下、原 $h$ 向下取二进，固定倍差异可先将 $\sigma$ 缩小一半，便可只并合对数平方数目的选择。最后对小位移平移第二路，按两倍大窗支付，取 $\kappa$ 小于各幂降的四分之一并合，即得 (1)。
