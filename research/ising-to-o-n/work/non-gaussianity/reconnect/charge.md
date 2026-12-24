# 从一点到远磁窗的高荷代价，以实际一荷响应计

**研究推导，待复核。** 延续[钉点](pin.md)的 $A_i$，令 $A_k=A_i(f,\ldots,f)$，$A_1=\langle s_i\cdot s_f\rangle$。取三维最近邻球面模型，$N\ge2$ 固定有限，$\beta$ 在正紧区间内。下文用自由盒或偶周期盒，只要求所用的 $i$ 附近格立方体和一层邻点完整且无周期重叠。零外场，$f\ge0$ 任意。与[有序相单点球谐](../../uniform-phase-diagram/ordering/point.md)的复转动相比，这里在负指数外保留 **$A_1^k$**，允许实际磁响应任意微弱，适用于零磁化温度。

## 结论

有只依赖上述统一参数的 $c,c_0>0$、$k_0<\infty$，对整数 $k\ge k_0$，只要 $f$ 在半径 $r=\lfloor c_0\sqrt k\rfloor$ 的 $i$ 心格立方体内为零，就有

$$
 \boxed{\qquad
     0\le A_k\le A_1^k\exp(-c k^{3/2}) .
       \qquad}                                                     \tag{1}
$$

允许各腿分别用不同的非负窗 $f_a$，要求它们都空出同一内盒。这时 $A_k$ 换成 $A_i(f_1,\ldots,f_k)$，$A_1^k$ 换成 $\prod_a A_i(f_a)$。证明中的固定格立方体可先取有限体积再取热力学极限，不要求全空间唯一 Gibbs 态。

## 外图上的全部磁端

先记一个有限图不等式。取 $h\ge0$，$L=\sum_j h_j$，$Z$ 取零场真空归一。写

$$
       P_k(t)=\left\langle \prod_a z_{f_a}\ e^{t X_h}\right\rangle,
               \qquad t\ge0 .
$$

按 $X_h$ 的次数 $m$ 展开，系数非负，仅有 $m=k+2l$，$l\ge0$。在 $P_k(1)>0$ 时以这些系数除以 $P_k(1)$ 得概率。则

$$
 \boxed{\quad
     \mathbb E m \le k+L,\qquad
     P_k(1)\le e^L
                \prod_a\left(\sum_j h_j\langle X_j X_{f_a}\rangle\right) .
        \quad}                                                     \tag{2}
$$

确实，在 $\langle e^{z_p+\bar z_q}\rangle$ 上将 $p=q=h/2$，再沿 $p$ 加 $k$ 枚 $f_a$ 方向导数。按正负总次数配平，$l$ 是另取的正 $h/2$ 腿数。用[同号 Rayleigh 符号](pin.md#钉点后的同号源)，这些 $f_a$ 腿只会降低再加正 $h/2$ 腿的导数比，故

$$
       \mathbb E l\le \tfrac12\langle X_h\rangle_h\le L/2 .
$$

这给第一式。依次取正 $f_a$ 腿的导数比，每次都可去掉之前同号标签，并把正向背景从 $h/2$ 降到零。保留负向背景 $h/2$ 时无插入的值是一，单腿之值是 $\langle z_{f_a}\bar z_h\rangle/2$。故有第二式。分母为零的情形可在正场下逼近，乘法不等式直接传到极限。

## 复转动与内部代价

记内盒为 $D$，外图为 $E$，$S\subset D$ 是有外邻点的内边界。对 $j\in E$ 令 $h_j=\sum_{x\in D}J_{xj}$。此时 $|S|+L\lesssim r^2$。取 $P_k$ 为**自由外图**上的 (2)，保留外图全部原有边。给定根 $s_i=e_X$，对平面角作复平移，使

$$
           z_x\longmapsto e^{-\tau\min(|x-i|_\infty,r)} z_x,
         \qquad \bar z_x\longmapsto e^{\tau\min(|x-i|_\infty,r)}\bar z_x,
                    \qquad \tau>0 .
$$

固定平面半径及其余坐标后，平面角逐点均匀。这个积分变换可逐项用 Fourier 零次系数不变证明。含根的角固定，平移量为零。外图及跨边的作用不变，所有磁腿给 $e^{-\tau rk}$。内图边作用实部的增加至多为 $C e^{\tau} r^3$。此时先做外图**未取绝对值**的积分。给定内部实方向，跨边给实向量场 $b_j=\sum_{x\in D}J_{xj}s_x$，$|b_j|\le h_j$。相对于外图真空的带腿积分模至多 $P_k(1)$。为证此式，把全部边、场与标签作球面配对。两根同号腿相遇给零，$z$ 腿与 $b_j$ 的收缩模至多 $h_j$，两根场腿也只付相应模长积。全改为 $h_j e_X$ 恰给这一上界。零腿时未转动的外图配分至少为外图真空配分乘 $e^{-L}$。内图权及真空因子相除得到

$$
             A_k\le e^{-\tau rk+C e^{\tau} r^3+L}P_k(1).                  \tag{3}
$$

## 把外图响应接回原图

不能默认自由外图普通二点被原图上控。改在**原图**内边界 $S$ 上加单位纵向场，置

$$
          \widetilde P_k
             =\left\langle\prod_a z_{f_a}\,
                         e^{\sum_{x\in S} X_x}\right\rangle .
$$

则有

$$
        P_k(1)\le \exp\{C(k+r^2)\log(2+k+r)\}\,
                                              \widetilde P_k .      \tag{4}
$$

若左侧为零即得，以下假定为正。把 $P_k$ 中的场按所有跨边分别展开，边 $xj$ 提供 $J_{xj}X_j$。总次数恰为 (2) 中的 $m$，故可以限制 $m\le 2(k+L)$ 并保留至少一半质量。将 $x\in S$ 上的跨边副本数记为 $m_x$。

在 $\widetilde P_k$ 的球面配对展开中所有项都非负。只取无内边界到内图的边及无内边界内部边的项，$D\setminus S$ 中其余边完整保留，贡献这一部分的真空配分。对各跨边用与上一段相同的次数。每个 $x\in S$ 从 $e^{X_x}$ 取恰好 $m_x$ 条场腿，给每根跨边各配到一条场腿。它们有 $m_x!$ 个双射，抵消场腿阶乘，剩下球面积分系数 $[2^{m_x}(\kappa)_{m_x}]^{-1}$。在外端 $j$ 恢复的正是 $X_j$，不辨从该端延伸的路径以后通向磁端还是另一根场腿。外图边和配对原样保留。故所有局部损失合计至多付

$$
      \prod_{x\in S}2^{m_x}(\kappa)_{m_x}
          \le [2(\kappa+m)]^m .
$$

原图真空配分与两处剩余真空配分之积的比至多 $e^{C r^2}$，因为只涉及触到 $S$ 的边。在 (4) 中并入截断和这些损失即得。这里一次接回全部 $k$ 根腿，真空代价只付一次。

## 固定参数

再用 (2) 的第二式于 $\widetilde P_k$。沿格路反复用[逐邻点比较 (3)](../../continuity/cut.md#邻点移动)，对每个 $x\in S$ 有 $\langle X_x X_{f_a}\rangle\le e^{C_1r} A_i(f_a)$，常数不依赖单步转角 $\tau$ 和各窗形状。于是 (3)、(4) 给

$$
  \frac{A_i(f_1,\ldots,f_k)}{\prod_j A_i(f_j)}
     \le \exp\left\{-(\tau-C_1)rk+C_2 e^{\tau} r^3
                        +C_3(k+r^2)\log(2+k+r)\right\}.
$$

零分母时结论由 (2) 或 (4) 直接得到。取 $\tau>C_1+2$，再取 $c_0>0$ 足够小使 $C_2 e^{\tau} c_0^2<1$。取整后的 $r\sim c_0\sqrt k$，末项为 $o(rk)$，这证明 (1)。

## 多桥同访与单点零点

对 $r'$ 条桥，若全部端窗距根足够远，在[共同访问 (1)](pin.md#钉住一个自旋给出的最优共同访问界)中还可把右侧各对单访质量换成各自两根钉点一荷响应之积除以 $2\kappa$，再将右侧乘 $\exp[-c(2r')^{3/2}]$。这由[拆点公式 (3)](pin.md#不读根点的配对)与上面的多窗版直接得到。

沿[单点同号极限](../symmetric/root.md)取与根有正的宏观间隙的固定非负窗，先固定 $k$ 再送格距，(1) 给出

$$
              0\le c_k\le \frac{\kappa^k k!}{(\kappa)_k}
                         e^{-c k^{3/2}}\qquad(k\ge k_0).
$$

由该文系数与磁窗、位置无关，这也限制端窗与根重叠时的极限。未钉生成式 $P$ 和[钉点生成式 $Q$](pin.md#单窗极限里的零点)都没有指数项。将任一生成式的因子 $1+\lambda_j t$ 按 $\lambda_j$ 非增排列，不足补零，则

$$
           \lambda_j\le C e^{-c'\sqrt j},
      \qquad \log P(t)+\log Q(t)\le C\log^3(2+t)\quad(t\ge0).
$$

确实二者 $j$ 次系数都至少为 $\lambda_j^j$，又都至多 $C^j e^{-c j^{3/2}}$。后一界也直接排除指数项。把系数乘以 $t^j$ 后保留 $e^{-c j^{3/2}/2}$ 求和，其余部分对 $j$ 优化给出对数界。

在[同点接触比](../symmetric/root.md#结论)的 $c_2>0$ 分支，这一估计还排除[两桥最优上界](pin.md)在临界极限中取等，因为那会要求 $Q=e^t$。低阶接触比仍可能为零，本页给出的是高次上界。

## 与单点通量代价的比较

取同温全格和上述单点极限。对[三向通量代价](../../uniform-phase-diagram/ordering/cell.md)定义

$$
            C_\beta=\inf_{\operatorname{div}J=\delta_0}
                      \int_{\mathbb R^3}\tau_\beta(J)\,dx
                      \quad\text{允许为 }+\infty .
$$

则有

$$
         \boxed{\qquad
            \liminf_{k\to\infty} - k^{-3/2}\log c_k\ge C_\beta .
               \qquad}                                             \tag{5}
$$

零系数的负对数取正无穷。特别在[单轴积分发散](../../uniform-phase-diagram/ordering/charge.md#由一条格轴作有限性检验)时，上述两种生成式的零点斜率都满足 $-\log\lambda_j/\sqrt j\to\infty$。这里先取每一固定荷的单点极限，随后才让荷增大。无序时没有用孤立荷在不变态中的非零性。

为证 (5)，仍空出根附近的宏观固定邻域，所有窗取同一规范的 $f$。固定 $b>1$，改用半径 $r=\lfloor b\sqrt k\rfloor$ 的内盒 $D$。在 $\langle\bar z_i^k z_f^k\rangle$ 中只对 $D$ 内格边作[平面角流展开](../../uniform-phase-diagram/ordering/cell.md#图权与切割)。除内边界 $S$ 外的各点角积分给严格散度条件，根处为 $-k$，其余为零。此时给定边界上的所有实自旋，外图积分模仍至多为其真空配分乘 $P_k(1)$，按 (3) 以前的球面配对即可。边界角处的内部 Fourier 字模为一，直接舍去，根点半径的 $k$ 次幂也可舍去。内外自由配分之积与真空配分比至多 $e^L$。于是

$$
       \langle\bar z_i^k z_f^k\rangle\le e^L P_k(1) R_D(k),\qquad
       R_D(k)=\frac{1}{Z_D^0}
          \sum_{\operatorname{div}n=-k\delta_i\ \text{于 }D\setminus S}
                                          w_D(n;0).
$$

注意保留了内区的**真空权** $w_D(n;0)$ 和自由配分 $Z_D^0$。由[局部流条件的上界 (2)–(3)](../../uniform-phase-diagram/ordering/action.md#局部条件与配分上界)中对严格内点约束和的选箱估计，

$$
       \liminf_{k\to\infty}-k^{-3/2}\log R_D(k)
           \ge \inf_{\operatorname{div}J=\delta_0\ \text{于 }(-b,b)^3}
                          \int_{(-b,b)^3}\tau_\beta(J)\,dx.
$$

这里流可整体反号，放大倍数可取 $\lfloor\sqrt k\rfloor$，严格内点总荷除以该倍数的平方趋于一。

另一方面，对 $e^L P_k(1)$ 仍用 (4) 和 (2)。对于每个固定 $k$，先送格距趋零，$\langle X_x X_f\rangle/\langle X_i X_f\rangle\to1$ 对有限个 $x\in S$ 成立，由普通二点极限及光滑窗平移即得。因此对这个因子除以 $\langle z_i\bar z_f\rangle^k$ 后只付 $\exp[O_b(k\log(2+k))]$，不用逐邻比较。先做完这一步，才取 $k\to\infty$，再送 $b\to\infty$，由同一[局部紧性](../../uniform-phase-diagram/ordering/action.md#局部条件与配分上界)即得 (5)。该文有序背景下的反向构造不直接适用于这里的远磁窗归一。
