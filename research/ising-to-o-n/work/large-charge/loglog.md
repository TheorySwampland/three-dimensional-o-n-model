# 三维临界 XY 普通二点纪录的双对数幂下界

**研究稿，待复核。** 在 $\mathbb Z^3$ 取最近邻 XY，单点 Haar 概率测度，边权 $\exp(\beta\cos(\theta_x-\theta_y))$。零场，$\beta=\beta_\chi$ 为自由态磁化率的发散阈值。先对固定的所有位置和半径取自由盒热力学极限。设 $z_x=e^{\mathrm i\theta_x}$，$G(x)=\langle z_0\bar z_x\rangle$，$K(x)=\langle z_0^2\bar z_x^2\rangle$，$|x|=|x|_\infty$，$Q_r=\{x:|x|\le r\}$，$X_r=\sum_{Q_r}G$。

## 定理

存在仅依赖固定模型的 $\epsilon,c>0$，对所有充分大的整数 $N$，
$$
 \boxed{\qquad
 \max_{1\le r\le N}\frac{X_r}{r^{3/2}}
 \ \asymp\ \max_{1\le r\le N}r^{3/2}G(re_1)
 \ \ge\ c(\log\log N)^\epsilon .
 \qquad}                                                         \tag{1}
$$
因而对任意 $0<\eta<\epsilon$，有
$$
             \limsup_{r\to\infty}
             \frac{r^{3/2}G(re_1)}{(\log\log r)^\eta}=\infty.
$$
这将[严格端点](strictendpoint.md)中的无界性提高到一个在每个足够大的截止尺度上成立的纪录下界。它仍允许例如比双对数幂更快的缓变增长，未给出严格的幂指数改进。

Ising I 的[壳递推](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/IsingI/Prefix/Iteration.lean)保留前面各壳的存活质量，再由[障碍能量论证](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/IsingI/BoxHit/Contradiction.lean)排除过稀的触面集。本证明用普通链的最后一次命中代替能量比较。XY 的重配使两端局部流和两条独立链的访问集不能直接认同。下面使用两个量化步骤，一是比较增长盒内的两端资料，二是把换源标记夹在相邻两次观测之间。两步都允许损失下列 $A$ 的固定幂。

## 参数和临界性

置
$$
 A=\max\{2,\max_{1\le j\le N}j^{3/2}G(je_1)\},\qquad
 R=\lfloor\sqrt N\rfloor,\qquad g(x)=(1+|x|)^{-3/2}.
$$
由[位置比较](../infrared/scale.md)及逐壳求和，(1) 中两个最大值可比（固定倍率缩小半径后用一范数内盒）。若 $\liminf_j jG(je_1)>0$ 则结论直接成立。下设该下极限为零。将证有固定 $C_*$，使
$$
                            \log\log R\ge A^{C_*}                   \tag{2}
$$
不可能。以下在 (2) 下工作，$C_*$ 最后才选定。记 $A^C$ 为 $A$ 的固定幂，可逐行加大以吸收常数，指数均与 $A,N,R$ 无关，也不依赖 $C_*$。

对 $|x|\le1000R$ 有
$$
        A^{-C}g(x)\le G(x)\le A^C g(x),\qquad
        A^{-C}g(x)^2\le K(x)\le G(x)^2 .                           \tag{3}
$$
这里正是用到临界性的地方。由自由态磁化率发散所得[反射下界 (3)](../os/reflection.md)，在 $j\le N$ 时 $G(je_1)\ge c A^{-1}g(je_1)$。对 $l=|x|_1\ge1$ 在[折叠荷二 (2)](foldcharge.md)取大半径 $s=\lceil D A^8 l\rceil$，$D$ 为充分大的固定数。由 (2) 可保证 $3s\le N$。其中普通二点和的归一最大值至多 $CA$，故浅层项至多 $C A^3 s^{-3/2}\sqrt{l/s}\le G(3se_1)/2$。深层项给 $\sqrt{K(le_1)}\ge c A^{-3} s^{-3/2}\sqrt{l/s}$。再用[荷二位置比较](pointmirror.md)即得 (3)。上界用整数荷凸性。所有后续有限尺度引理中二点比较的参数均可取为 $A$ 的固定幂。

## 最后命中迫使逃逸

取 $b_0=4Re_1$，从 $0$ 到 $b_0$ 抽一条普通有向流的均匀配对开链，分母为 $G(b_0)$。对 $Q_R$ 六面各抽两份[独立折叠参数](../sector/fold.md)，全部独立于普通链。沿链逐步按这些参数作生存试验，最迟在盒面首次失败。选定一个面后将坐标转至该面为 $x_1=R$，记 $\vartheta$ 为反射，$\Lambda_y=1-t_y$ 为其中一份的[触面局部时间](../sector/residue/fold-moment.md)。置
$$
 E=\{y\in Q_R:|y|\ge\delta R,\ R-y_1\ge\delta R\},\qquad
 \lambda_y=\mathbf1_E(y)\Lambda_y,\qquad S=\{y:\lambda_y>0\}.
$$
以下 $\delta=A^{-C_4}$，$C_4$ 充分大且固定。各面先在各自的反射对称自由盒内取样，固定 $R$ 后过任一共同局部极限。

由[首次停止估计](foldcharge.md)，距致停面小于 $\delta R$ 的失败概率至多 $A^C\sqrt\delta$。确实深度 $d$ 上，已生存前段由同面另一份折叠和浅层差分控制为 $A^C(1+d)R^{-5/2}$，致停均值至多 $A^C(1+d)^{-3/2}$，尾段至多 $A^C R^{-3/2}$，每层至多 $CR^2$ 点，最后除以 $G(b_0)$。另在中心 $Q_{\lfloor\delta R\rfloor}$ 内，普通一访至多 $A^C g(y)$，折叠正权概率至多 $2G(y-\vartheta y)\le A^C R^{-3/2}$，求和至多 $A^C\delta^{3/2}$。取 $C_4$ 使这两项之和小于 $1/2$，则至少一份折叠的 $S$ 被命中的概率不小于 $1/24$。固定这份折叠并相应旋转 $b_0$。

在 $E$ 内普通一访至多 $A^C R^{-3/2}$。给定触面时局部时间为参数 $h\ge1$ 的 $\operatorname{Beta}(h,1)$ 混合，故命中某个 $0<\lambda_y<\zeta$ 的概率至多 $A^C\zeta$。选 $\zeta=A^{-C_5}$ 充分小，最后命中点的权至少 $\zeta$ 的概率便不小于 $1/48$。这也说明可从有限图传递正权事件，在有限位置上先截去 $(0,\zeta)$ 再令截断趋零。按权选根，根及平移环境的联合律定义为
$$
 {\bf E} f(y,\mu)=
 \frac{\mathbb E\sum_y\lambda_y f(y,(\lambda_{y+x})_x)}
      {\mathbb E\sum_y\lambda_y}.
$$
分母为 $\sum_E G(y-\vartheta y)$，在 $A^{\pm C}R^{3/2}$ 之间。

选根后从原点到 $b_0-y$ 独立抽普通链，给定 $y$ 后不再使用环境选链。令 $P_{\rm esc}$ 为离开起点后完全避开正权点的概率，包含环境平均。由[最后命中 (11)](foldpotential.md)，
$$
 \frac1{48}\le
 C\,\mathbb E\sum_{y\in E}\frac{\lambda_y}{\zeta}
       \frac{G(y)G(b_0-y)}{G(b_0)}
       \Pr_{y\to b_0}\{\text{起点以后避开 }S\}
 \le A^C P_{\rm esc}.
$$
第一步从 $b_0$ 反读，在首次到达 $S$ 时从下一条边切开，保留前段的回避限制，后段按 Ginibre 去削弱。因而存在固定 $C_6$ 使
$$
                          P_{\rm esc}\ge A^{-C_6}.                 \tag{4}
$$
此时固定 $M>C_6+1$。后文参数可以任意依赖 $M$。

## 触面根的势

写 $V_l=\sum_{|x|\le l}g(x)\mu_x$。由[折叠局部时间 (8)](../sector/residue/fold-moment.md)，两点 $y,y+x\in E$ 时
$$
 \frac{\mathbb E\Lambda_y\Lambda_{y+x}}{G(y-\vartheta y)}
 \le A^C(R^{-3/2}+g(x)).
$$
这里两个到面距离至少 $\delta R$，所有跨面二点至多 $A^C R^{-3/2}$。所以
$$
              {\bf E}(1+V_l)\le A^C\log(2l)\qquad(l\le R^{1/10}).   \tag{5}
$$

以下证明存在固定 $B$，使任一满足
$$
 \log L_1\ge A^B,\quad L_{j+1}\ge L_j^{100},\quad
 4L_m\le R^{1/10000},\quad m=\lceil A^{B_1}\rceil
$$
的整数序列（$B_1<B-1$ 稍后固定）都有
$$
 \boxed{\quad {\bf P}\{\exists j\le m:\ 
           V_{4L_j}\ge A^{-B}\log(8L_j)\}\ge1-A^{-M-12}.\quad}       \tag{6}
$$

给定根 $y$，在原真空展开中插入一个中性自环标记，要求它落在触面段上。在此处切开，将负端至面的配对段反向。这是[根换向](strictendpoint.md)的保权操作。得到一份物理源为 $y-\vartheta y$ 的流。将右半反射并反向，和方向在内点均匀重配，根处两枚正腿分别通面。其余各点的 $\Lambda$ 为这两条腿及其余触面段的合计份额。这里只读取两腿到首次出小盒为止的前缀。

设 $n=|y-\vartheta y|\ge 2\delta R$。两端读数在半径 $\lfloor n^{1/100}\rfloor$ 内即足以确定到达各 $L_j^5$ 以前的两条前缀及其访问集 $D_j$，其中使用给定读数后的独立配对。在[增长双端盒 (1)](jointbox.md)取该文截断参数 $A^{-C_7}$，令 $C_7$ 足够大，使其两个加法误差合计至多 $A^{-M-16}$。此时独立乘积项的系数为 $A^{C_8}$，$C_8$ 已固定。两独立流可同取源 $0-2ne_1$。由[两侧换源 (1)](between.md)，用足够高的精度指数，再取 $B_1$ 和 $\log L_1$ 的下限充分大，便有
$$
 {\bf P}\left\{\exists j:\ \sum_{\sqrt{L_j}/4\le |x|\le4L_j}
                     g(x)\mathbf1_{\{x\in D_j\}}
                         \ge A^{-C_9}\log L_j\right\}
             \ge 1-2 A^{-M-16}.                                  \tag{7}
$$
应用该文时以 $A$ 的固定幂作二点参数，所需序列长度不足 $m$ 时取前面所需数目。所有误差对根一致。

依 (3) 及 $E$ 的边界层体积，根距 $E$ 外部不超过 $4L_m$ 的概率至多 $A^C L_m/R$。对其余根和 $0<|x|\le4L_m$，由[根换向后的局部份额估计](strictendpoint.md)有
$$
 {\bf P}(x\in D_j,\ \mu_x<\tau\mid y)
                   \le \tau A^C (R^{-3/2}+g(x)),\quad 0<\tau<1 .
$$
确实暂不在 $y+x$ 配对，给定至少一个活动入口时活动份额为 $\operatorname{Beta}(h,1)$，$h\ge1$，小于 $\tau$ 的概率至多 $\tau$，均值至少 $1/2$。活动均值由 (5) 前的两点式控制。这里先放大到所有活动段，无需在给定前缀事件下重新断言 Beta 律。乘 $g(x)$ 后在第 $j$ 个窗口求和，期望至多 $\tau A^C\log L_j$。取 $\tau=A^{-C_{10}}$ 足够小，使 Markov 不等式对 $m$ 个窗口求并后，损失超过 (7) 门槛一半的概率至多 $A^{-M-16}$。在余下点上乘回至少 $\tau$ 的份额，增大 $B$，得到 (6)。

## 安排试验和结论

使 $B$ 同时覆盖 (5) 和 (6)。在[普通链有限换根定理 (9)–(11)](probeshell.md)中，目标距离 $|b_0-y|\in[3R,5R]$，分别用 (3)、(5)、(6) 作为输入。该定理在给定带标记前缀后，用同一个中间壳归一近、远两腿，给出未来访问一个点的下界及两点的上界。用 $1+V_{2l}$ 在目标点的平移值作分母，换根覆盖将一组中某个尺度的大势转成一次条件命中概率。只须控制失效组的平均比例，无须把 (6) 的例外概率乘上全部组数。

具体地，取该文的 $J$ 充分大，使 $J>B+2$。选 $k=\lceil A^J\rceil$ 组，每组半径为 (6) 的 $\{4L_j\}$。第一项取 $L_1=\lceil\exp(A^{2J})\rceil$，组内每步取上一个数的 $100$ 次幂，组间下一组的首项取上一组末项的 $\lceil A^{2J}\rceil$ 次幂。于是该文要求的各组对数间距成立。最后一项 $L_{\rm end}$ 满足
$$
 \log\log(8L_{\rm end})\le C J\log A+
                 C k(m+J\log A)\le A^{C_{11}} .
$$
所有指数至此都已固定，取 (2) 的 $C_*$ 充分大，即保证 $4L_{\rm end}\le R^{1/10000}$ 及此前所有半径限制。该文结论给 $P_{\rm esc}\le A^{-M}$，与 (4) 矛盾。这排除 (2)，证明 (1)。

目前 (7) 要求两次观测之间留出足够空间，使中间标记既远离旧盒，又接近新壳内的根。这解释了证明中出现的双对数。即便只把间距降为固定倍率，仍要改进随 $A$ 增长的比较代价，才能从纪录下界得到严格的指数增益。本证明没有得到端面刚度的统一上界、大荷能隙的超线性，或无条件的非高斯性。
