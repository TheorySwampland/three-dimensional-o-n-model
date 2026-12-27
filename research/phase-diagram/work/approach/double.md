# 在相隔的两端各用一次临界二荷包络

研究推导，待复核。取[真实易面图](../stream/packet.md)的三、四分量，$t=0,\ u_{\rm site}=0,\ \gamma=\kappa+q,\ q\ge0$，被动场 $h\ge0$，边长 $L$ 的偶周期。以各向同性零场的 $\beta_*$ 为参考，取该处的[二荷包络](../fieldpower/outer.md) $X_R,B(R),m(R)=R^3 B(R),\theta_R=m(R)/X_R$，$3/2<\rho<3$。定义
$$
 \begin{gathered}
    k_x=E[X_0X_x],\quad S=\sum_x k_x,\quad
    p_x=E[X_0X_xY_0Y_x],\qquad w_x=E[X_0X_xY_0 Y_\Sigma],\\
    r_x=w_x/(S k_x),\qquad t_x=\sqrt{p_x}/k_x .
 \end{gathered}
$$
$\Sigma$ 是整图全一权。则有固定 $c,\eta>0$，当
$$
       |\kappa-\beta_*|+q+h+L^{-1}\le u,\qquad u>0\ \text{充分小},
       \qquad
       \Theta(u)=\min\big(\{1\}\cup\{\theta_R:1\le R\le c u^{-\eta}\}\big)
$$
时，
$$
       \boxed{\qquad
             \sum_x k_x(r_x^2+t_x^2)
                              \le C S\Theta(u)^2 .
                      \qquad}                                     \tag{1}
$$
可以缩小 $\eta$。与[一处二荷](../stream/packet.md#允许两种键强和被动场的外腿估计)相比，(1) 处理了两次标记之间的任意距离，不用假设沿最优包络尺度的正则变化。给出的 $\Theta(u)$ 只是上界，未证明它与实际的 $\sum_x k_x r_x/S$ 可比。

## 两端的局部窗

用 $z=X+\mathrm i Y$ 及
$$
      K_x=E z_0\bar z_x=2 k_x,\qquad
      H_{ij}(a)=E z_a^2\bar z_i\bar z_j,\qquad
      P_x=H_{xx}(0)=8p_x .
$$
特别 $H_{x\Sigma}(0)=8 w_x$。记 $C(A)$ 为按正负标签插入 $z,\bar z$ 的矩。固定允许的 $R$，简写 $m=m(R),\ X_*=X_R$。常数吸收 $K,k$ 的归一差异。下文 $R$ 可限制在充分大范围，因有平凡界 $r_x\le 2,\ t_x\le1$。若 $\theta_R>1$ 也只用平凡界。

使用[真实图上弱腿矩的适用条件](../stream/packet.md#允许两种键强和被动场的外腿估计)及[弱腿时间矩 (1)](../../../ising-to-o-n/work/non-gaussianity/twoplane/weak.md)。令 $\mu_{ij}$ 是活动复腿链，质量 $K_{i-j}$，时间 $T_D$ 在实际剩余活动半径下计算。对任意边长 $O(R)$ 且与 $R$ 可比的胞 $D$，任意非负窗 $a$，有
$$
       \sum_{i\in D}\int T_D^d\,d\mu_{ai}
              \le C m^d \sum_{i\in D}K(a,i),\qquad d=1,2 .         \tag{2}
$$
在固定全部被动坐标后的条件圆周上可读普通指定开路、作时间切口，随后按实际边缘积分。含外腿的量全程按真实图比较，所需局部无外腿输入只在尺度 $O(R)$，对两个固定阶数可同时用同一 $\eta$。尤其
$$
       2\int T_a\,d\mu_{ij}=H_{ij}(a).
$$

可再缩小 $\eta$，使 $R^{260}$ 范围内普通二点均与参考值相差至多 $R^{-1500}$，周期长度大于 $100 R^{260}$。这只用[局部输运](../fieldpower/outer.md#弱腿一次矩的统一范围)，所有幂都是固定数。由[参考轴下界](../../../ising-to-o-n/work/periodic-threshold/chord.md#一轴向读数和标签链)及三维红外点界，令 $D_*=R^{80}$，有
$$
 \begin{gathered}
  c\le m\le C R^3,\quad c\le X_*\le C R^3,\qquad
     \sum_{i\in Q_R} K_i\asymp X_*,\qquad S\ge c R^{260},\\
       \sup_{|x|\ge D_*/2} K_x\le C R^{-70}.                       \tag{3}
 \end{gathered}
$$
最后一式先比较 $R^{70}e_1$ 的值，再用有限周期坐标反射的轴向单调和离轴不增，$|\cdot|$ 是周期最大范数。有限周期的这两个性质也可由正层转移矩阵直接读出。第二行只需远处上界，未假定远处核有正底。

## 一枚近端

置
$$
       F_x=\sum_{i\in Q_R} H_{xi}(0) .
$$
由普通配对界、(2) 及平移不变性，
$$
         F_x\le C X_* K_x,\qquad
                          \sum_x F_x\le C m S .                    \tag{4}
$$
第二式将根在 $Q_R$ 内平均，近端放宽到 $Q_{2R}$ 后用 (2)，外腿为 $\Sigma$。下面证明更强的
$$
                  \sum_x F_x^2/K_x\le C m^2 S .                    \tag{5}
$$

对 $|x|\ge D_*$ 取[局部基平均](smooth.md)中的窗 $U$ 为基坐标中边长约 $R$ 的均匀偶点立方窗，大固定倍的相同窗记为 $U'$。平移根并放宽近端给
$$
     (U*F)(x)
       \le C R^{-3}\!\sum_{a,i\in Q_{C R}} H_{xi}(a)
       \le C m R^{-3}\!\sum_{i\in Q_{C R}} K_{x-i}
       \le C m (U'*K)(x).                                         \tag{6}
$$
中间一步用 (2)，外端固定为 $x$。末步把任一点移到有界距离内的偶点，按[单腿移动](triangle.md#沿路长度的二阶矩)只付固定倍。

在 $F$ 用[可求和误差 (1)](smooth.md)，此时局部观测是 $z_0^2\sum_{i\in Q_R}\bar z_i$ 及 $\bar z_x$，二范数乘积至多 $C R^3$。对 $K$ 用同式，二范数乘积有常数上界。取 $b=R^{10}$，由 (3)–(4)，
$$
   \sum_{|x|\ge D_*} (|F_x-(U*F)(x)|+m|K_x-(U'*K)(x)|)
        \le C R^2\big(R^{-20} m S+ R^{20}(R^3+m)/D_*\big)
        \le C R^{-10} m S .
$$
把 (6) 乘 $F_x/K_x$ 再求和，主项用 (4) 第二式，误差用 (4) 第一式。近处 $|x|<D_*$ 的贡献至多 $C X_*^2D_*^3\le C m^2 S$。这就证明 (5)。

现在用[换端三角式 (3)](../../../ising-to-o-n/work/non-gaussianity/traceaxis/active.md#换端时的两项)，一端为 $x$、另一端为 $\Sigma$、中间端按 $Q_R$ 取和，得到
$$
      H_{x\Sigma}(0)\,X_*\le C(S F_x+K_x\sum_y F_y).
$$
代入 (4)–(5) 得
$$
                  \sum_x k_x r_x^2\le C S(m/X_*)^2 .               \tag{7}
$$

## 两枚近端

对 $|x|\ge D_*$ 置
$$
    J_x=\sum_{i\in Q_R,\ j\in x+Q_R}
                         C(+0,+0,-x,-x,-i,+j).
$$
用[带背景的六点交换 (2)](../../../ising-to-o-n/work/large-charge/labelexchange.md#三角不等式)，对 $i,j$ 求和，给
$$
  P_x\sum_{i,j} C(+0,-x,-i,+j)
                \le 2 K_x J_x+ 2 F_x F_{-x} .                     \tag{8}
$$
左侧分母和至少 $c X_*^2$。确实无背景的四标签三角给
$$
   K_i K_{x-j}\le 2 C(+0,-x,-i,+j)+2 K_x K_{i-j} .
$$
由 (3) 末项求和可吸收。又 $F_{-x}=F_x$，所以由 (5) 只需证明
$$
                   \sum_{|x|\ge D_*} J_x\le C m^2 S .              \tag{9}
$$

逐项按[实际时间的指定收缩](../../../ising-to-o-n/work/non-gaussianity/traceaxis/active.md#普通链的绝对时间)分成两类，条件于全部被动坐标后读也相同。

* 若 $-i$ 接 $+j$，另外两路各从 $0$ 到 $x$。把 $-i,+j$ 交换成 $+i,-j$，这一批质量由 $C(+0,+0,+i,-x,-x,-j)$ 上估，此时所有配对都要跨窗。用[普通腿抽取](../../../ising-to-o-n/work/large-charge/labelexchange.md#多标签交换)得到至多固定倍的三个跨窗二点乘积。以 (3) 压两项，余下一项按 $x$ 求和至多 $2S$，近端选择至多 $C R^6$，总计至多 $C S$。
* 若 $-i$ 接 $+0$，则 $+j$ 接 $-x$，余下还有一条 $0,x$。这三条指定路接回一条 $i,j$ 链，依次通过 $0,x$ 两个切口。对每一份指定标签的接法，时间密度中三个段的配分比相消，合并同一点两份端停留时间时，积分恰给该处被切的停留时间。因此质量至多 $C\int T_0 T_x\,d\mu_{ij}$，常数只计两对重复标签的选择。即使 $i=0$ 或 $j=x$，零步段仍有一次停留，故同样成立。

对第二类把两中心分别写作 $a,b$，再用平移不变性把总和除以体积 $V$。放宽中心间距，交换两层求和，有
$$
 \begin{aligned}
 \frac C V\sum_{i,j}\int T_{i+Q_R}T_{j+Q_R}\,d\mu_{ij}
     &\le \frac C V\sum_{i,j}\int T_{i+Q_R}^2\,d\mu_{ij}\\
     &\le C m^2 S .
 \end{aligned}
$$
第一步用反向读链及 Cauchy。第二步将端点 $i$ 分格，每格用固定倍放大胞 $D$ 覆盖全部 $i+Q_R$，将 $j$ 合成 $\Sigma$ 后恰为 (2)。放大胞只有有界重叠。由此得到 (9)。

合并 (8)–(9)、(5) 给 $\sum_{|x|\ge D_*} P_x/K_x\le C S(m/X_*)^2$。近处由 $P_x\le C K_x^2$ 及 (3) 同样成立。再用 (7) 并在 $R$ 上取最小值得 (1)。

## 直接推论

在各向同性 $q=0$，由[三分量正场三角式](rotate.md)或[三根空轴比较](triangle.md)，两端各求和的活动路步数满足
$$
                       \mathbf E D^2\le C S^2\Theta(u)^2 .          \tag{10}
$$
一阶项由[一处二荷](../stream/packet.md)及 (3) 吸收。正场各向同性时，置 $M=h S$，还得到
$$
 \sum_x E[X_0 Z_0 X_x Z_x]\le
            \sum_x p_x + C M^2 S\Theta(u)^2 .
$$
这是因为左端每项与 $p_x$ 的差是 $h^2 T(0,x,\Sigma)$。真实易面 $q>0$ 下 (1) 仍适用，但三条指定路中暂时缺少第三根同强的空轴，(10) 没有按此证明延伸。
