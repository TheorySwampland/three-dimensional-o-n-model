# 一枚自由盒流窗反推全钉柱曲率

**原格定理，研究推导待复核。** 取三维最近邻零场余弦 XY，固定 $0<\beta<\infty$，主要取 $\beta=\beta_\chi$。以下只测一枚无源整数净流窗的一个实指数矩。可以在一只固定比例的有限自由盒里测，不需要给出一族窗同时插入后的界。

## 试验

任取非负光滑函数 $\phi$，紧支于 $(-1,1)$，满足 $\sum_{l\in\mathbb Z}\phi(t-l)=1$。例如从一份在 $[-1/2,1/2]$ 上严格正的凸起出发，除以其整数平移和。坐标取 $(z,x,y)$。用[整数净流](../lattice/cosine.md)在正 $z$ 键上的分量 $I_z$ 定义
$$
          X_r=\frac1r\sum_{z,x,y}\phi((z+1/2)/r)
                     \phi(x/r)\phi(y/r) I_z(z,x,y),\qquad
          L_i(v)=\log\mathbb E^{\rm free}_{Q_{D 2^i}}
                                     \exp(v X_{2^i}) .
$$
$D$ 是足够大的绝对整数。期望也可以换成全格自由态或二者之间任一自由盒。记 $T_j=\mathcal T_{2^j}$ 为[标准柱曲率](../../../ising-to-o-n/work/os/vector/twist.md#把三维环带压到一个标准柱体)。有绝对整数 $b,d\ge1$ 及常数 $C$，使充分大 $j$ 和所有 $u\ge2$ 满足
$$
       \boxed{\qquad
               u T_j\le C T_{j-d}+C L_{j-b}(C u).
       \qquad}                                                          \tag{1}
$$
因此对某个固定充分大的 $v_*$，
$$
       \boxed{\qquad
               \sup_{j\ge0} T_j<\infty
                \quad\Longleftrightarrow\quad
               \sup_{i\ge0} L_i(v_*)<\infty .
       \qquad}                                                          \tag{2}
$$
正向实际给每个固定参数的一致界。反向不需另加自由流方差控制。这里未证明仅凭 $\liminf Y_R<\infty$ 或全尺度自由流二点有界就有 (2)。

## 将端面拆小

置 $R=2^j$，$r=2^{-b}R$，取 $b=14$。标准柱从 $z=0$ 到 $2R+2$，横截面 $[-4R,4R]^2$，侧壁自由。将两张端面各分成固定个数、直径至多 $r$ 的不交小片。由[两端分片次加](../../../ising-to-o-n/work/lee/series.md#串联与分片)，存在两端各一片 $A,B$，只钉这两片的相对角曲率满足
$$
                         T(A,B)\ge c T_j .                              \tag{3}
$$
这里余下端面点恢复为自由点。可先在整张端面逐点加纵场 $t$ 作分片，再令 $t\to\infty$。分片数虽大但与 $j$ 无关。

令 $\mathbb E_{A,B}$ 为只把这两片钉到零角、其余点自由时的整数流律。两片可接到同一个自由角。在正 $z$ 向键上取
$$
           a(z,x,y)=r^{-1}\phi((z+1/2-R-1)/r),
$$
横向取零。沿每条时间线的和恰好为一，因为 $r$ 是整数，按 $z\bmod r$ 求和即可。故 $a$ 是柱内的梯度，两端原函数差为一。若 $Z(\alpha)$ 是只钉两片时的相对角配分，有
$$
    \log\mathbb E_{A,B}\exp\{u(I,a)\}
          =\log\frac{Z(-\mathrm i u)}{Z(0)}
          \ge 2 T(A,B)\log\cosh(u/2)\ge c u T_j .                        \tag{4}
$$
第一步由角变量换元的解析延拓，或净流守恒。第二步用[角零点分解](../../../ising-to-o-n/work/lee/phase/angle.md#相对转角的零点)，每个因子 $1+p(\cosh u-1)$ 有 $0\le p\le1/2$。对数按 $p$ 凹，故至少为 $2p\log((1+\cosh u)/2)$。各 $p$ 之和趋于 $T(A,B)$，实际得到的下界还大一倍。最后一步用 $u\ge2$。

在两个横坐标分别插入 $\phi$ 的整数平移和，得到柱边上的恒等式
$$
                  (I,a)=\sum_{\nu=1}^{N} X_{r,\nu}.
$$
每项都是上文 $X_r$ 的一个整格平移，只在本柱存在的边上求和。中心为 $(R+1,l r,m r)$，且 $N\le(8\cdot 2^b+3)^2$。由 Hölder，至少一项满足
$$
                  \log\mathbb E_{A,B} e^{Nu X_{r,\nu}}\ge c u T_j .         \tag{5}
$$
此时流窗与两块钉片的时间距离均至少 $R-r$。不要求横向投影有空隙。

## 两张镜面移去钉片

以下给出[两片有场比较 (4)](wire.md#仅两片有场时的比较)保留曲率费用的有限盒形式。固定 (5) 的流窗，以它的中心为原点。先在两片各加场 $t$，纵场权记为 $W_A,W_B$。把柱嵌入更大的有限自由盒，窗补成完整平移窗。新增边从零耦合加到 $\beta$，两片场不动。由[纯虚偏移增边比较 (2)](../../../ising-to-o-n/work/lee/potential.md#纯虚偏移的单调性)，带场指数矩只会增大。把外场接到共同幽灵点即适用该式。下述上界对所有 $t$ 一致，故最后可送 $t\to\infty$。

大盒可选为相对于两镜面都对称的整格立方盒。具体用[正交镜面选择](../insertion/fold.md#两个反射面)。以 $a_0,b_0$ 为两片的中心，择 $|a_{0,i}|=|a_0|_\infty$。若 $b_0$ 在某个 $l\ne i$ 方向上投影的绝对值至少 $100r$，取法向 $v=e_i,w=e_l$。否则任选 $l\ne i$，取 $v=e_i\pm e_l,w=e_i\mp e_l$，选号使 $|v\cdot a_0|\ge |a_0|_\infty$。此时 $|w\cdot b_0|\ge R-100r$。在 $0$ 至 $v\cdot a_0$ 的中间三分之一选第一镜面截距，避开 $v\cdot b_0$ 的 $10r$ 邻域。在 $0$ 至 $w\cdot b_0$ 的中间三分之一选第二截距。两截距可取整，面对角时可取同奇偶。故交集有一个距原点 $O(R)$ 的整格点，以之为心取半径充分大固定倍数的 $R$ 盒即可。坐标过格点的反射与面对角反射一样，把面内边按一半耦合分给两侧。所有被测点、边都与实际用到的镜面留有至少 $c r$ 的间隔。这个盒总可含于以流窗为心的 $Q_{Dr}$，$D$ 固定。

在该大盒无场律上，使用[非负 Laurent 权的方括号与反射 (2)](../insertion/fold.md#两个反射面)，记 $H=e^{Nu X_r}$。带场的指数矩是 $[W_A W_B;H]/\langle W_AW_B\rangle$。若首镜将两片都与窗隔开，直接有
$$
       [W_AW_B;H]^2
          \le \langle W_AW_B\,\Theta_v(W_AW_B)\rangle\,
                      \mathbb E H^2 .
$$
若首镜将 $A$ 与 $B$ 和窗隔开，则
$$
 \begin{aligned}
       [W_AW_B;H]^2
           &\le \langle W_A\Theta_v W_A\rangle
                       [W_B\Theta_v W_B;H^2],\\
       [W_B\Theta_v W_B;H^2]^2
           &\le\langle W_B\Theta_v W_B\,\Theta_w(W_B\Theta_v W_B)\rangle
                         \mathbb E H^4 .
 \end{aligned}
$$
这里先在带源整数流正测度中用镜像对称把 $H H^\Theta$ 换成 $H^2$。第二镜保持首镜的正交投影，$B$ 与它的首镜像在第二法向的投影相同。有限 $t$ 时可对场权作正 Laurent 截断。

对上式任一无流窗磁权 $\mathcal W$ 与镜像 $\Theta\mathcal W$，有
$$
        \log\frac{\langle\mathcal W\Theta\mathcal W\rangle}
                    {\langle\mathcal W\rangle^2}
                        \le C T_{j-d} .                                 \tag{6}
$$
确实两侧支撑相隔至少 $c r$，每侧至多两片、直径总和 $O(r)$。由[正场混合压强](../../../ising-to-o-n/work/lee/phase/angle.md#定理)及端组分片，将第一侧覆盖为固定个数半径 $2^{j-d}$ 的小片。只要 $d-b$ 固定且充分大，第二侧在每片四倍盒外。由增边和[六面标准柱比较](../../../ising-to-o-n/work/os/vector/twist.md#把三维环带压到一个标准柱体)得 (6)。在第二种情形还用 $\langle W_AW_B\rangle\ge\langle W_A\rangle\langle W_B\rangle$ 及对 $W_B\Theta_v W_B$ 的同一估计。合并得
$$
          \frac{[W_AW_B;H]}{\langle W_AW_B\rangle}
                \le \exp(C T_{j-d})\,(\mathbb E H^4)^{1/4}.                \tag{7}
$$
最后只把无场大盒补边到 $Q_{Dr}$，再次用纯虚偏移增边比较，送 $t\to\infty$。由 (5) 得 (1)。取 $u$ 大到 $C/u\le1/2$，逐步迭代即得 (2) 反向。正向由[柱曲率到周期正弦模](../insertion/period.md)与[自由单窗上界 (1)](../insertion/torus.md#一个二阶输入)。

## 占比与一枚方差

给定 $\delta>0$，存在固定 $v_\delta$。若 $L_i(v_\delta)$ 在某门槛下的指标上密度至少为 $\delta$，则 $T_j$ 在某门槛下的上密度至少为 $\delta/2$。下密度版本也成立，且可保留所给前缀列。

为此记 $B_j=\max(1,(1+T_{j-d})/(1+T_j))$。有 $\sum_{j\le n}\log B_j\le C_d n$，因为[同一小柱的贴片比较](../current/density.md#相同的尾部下密度)给 $T_j\le C_d T_{j-d}$，先控制对数的正增量，再沿各余数类求和即可。取 $A$ 使 $C_d/\log A<\delta/2$，再取 $u\ge 2CA$。在 $B_j\le A$ 处由 (1) 得 $T_j\le 1+C L_{j-b}(C u)$，完成断言。若对每个固定 $v$，$L_i(v)$ 的经验律沿同一前缀列紧，则 $T_j$ 的经验律沿该列也紧，可接[单键预测的前缀结论](sparse.md)。

按[自由流单频率](plane.md)的记号，$\mathbb E X_r^2\le C Y_r$，由[自由乘子比较](../bound/heating.md#二次型比较给逐温度的紧性)及有限自由图的相位 Rayleigh 比较得到。因而当 $Y_{2^i}$ 有界时，(2) 的新增条件只需约束这一枚窗的远尾。例如若在所选尺度上 $\|X_{2^i}\|_p\le C p^\gamma \sqrt{Y_{2^i}}$ 对整数 $p\ge2$ 一致成立，某个 $\gamma<1$ 即够。由阶乘展开，每个固定 $v$ 在这些尺度上的对数矩都一致有界。没有由二阶矩直接使用这一尾界。
