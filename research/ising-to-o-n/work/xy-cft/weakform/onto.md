# 从单向收缩和楔交织恢复满射

**条件定理，研究推导待复核。** 三维零场自由 XY 于 $\beta_\chi$。假设 [W](../normalization.md) 和[二进压强前缀均值有界](../entropy/mean.md)。记 $H=P_u,\ p=P_v,\ Q=P_{y^2}$。只要求
$$
 \boxed{\qquad
         \mathcal R(\xi)=Q[H\xi]-\Re\langle H^2\xi,Q\xi\rangle
                                             \le H[\xi] .
       \qquad}                                                       \tag{1}
$$
测试为支在正紧 $p$ 段及有界 $Q$ 段内的 $\operatorname{Dom}H^2$ 向量。按[单侧等价条件](return.md#等价条件)，亦可仅在任一非空开形状上对所列 $C$ 光滑向量给 $F[w]\ge-K_0\|w\|^2$，$K_0$ 任意有限。

则 $b=B/2$ 在形式域 $\mathcal D$ 的算子表示本质自伴，有界 $C$ 谱段的并为算子核心。由[按横向切开的平移比较](../copy/row.md)随即有**全阶磁矩共形**。这是去掉该条件定理的算子核心假设，不曾由 W 单独证明压强条件或 (1)。

## 取相反方向的等距半群

按[单侧表示](return.md)，$b:\mathcal D\to\mathcal V$ 有界且
$$
             2\Im\langle Cw,bw\rangle\ge0
                                \qquad(w\in\operatorname{Dom}C).
$$
将[单侧半群](semigroup.md#一个亏格为零)的角向论证用于 $-b$ 和常数零，得到 $ib$ 的闭包产生的正时等距半群。在全空间以 $W_t$ 表它，零半径上用 $S_t^0$，真空上取恒等。写 $G_t$ 为 $(u,v,y)\mapsto(e^{2t}u,v,e^t y)$，则对每个 $t\ge0$ 有
$$
           G_{-t}W_t=\mathrm{s}\!-\!\lim_{s\to+\infty}V_{-s}(-t),
            \qquad V_{-s}(-t)=e^{it H_{-s}/s}.                       \tag{2}
$$
确实在[正半径的张量核心](semigroup.md#右楔上的端同态)上一次项反号，极限生成元为 $-i(L_Y-P)+ib$。在零半径用[单点空间的极限](../modulus/dilation.md#结论)，以楔模共轭将 $V_s(-t)$ 搬至 $V_{-s}(-t)$，因为 $H,Q$ 都为实，几何伸缩与该共轭交换。

每个 $V_{-s}(-t)$ 仍是[楔内移](../modular/drift.md#抛物线的精确速度)，因 $t/s\ge0$。故由[真空强收敛与光向复制](semigroup.md#右楔上的端同态)，$W_t$ 在右楔 $\mathcal M$ 实现保真空的正规端同态 $\alpha_t$，且
$$
             H[W_t\xi]\le H[\xi].
                                                                    \tag{3}
$$
这里的能量比较只用 $C$ 不增和 $b$ 形式保持，和半群方向无关。$W_t$ 还与 $G_r$、$p$、全部光面位移 $U_f$ 交换。它与楔模共轭交换，因为正半径上的 $jbj=-b$ 在 $\mathcal D$ 成立并沿算子图闭包延拓，零半径用 $S_t^0$。故也在 $\mathcal M'$ 实现保真空端同态 $\alpha'_t$，即把 $\alpha_t$ 用楔模共轭搬过去。

以下只需一个时刻。写 $W=W_1,\ \alpha=\alpha_1,\ \alpha'=\alpha'_1$。用
$$
        \mathcal B=\{X\in\mathcal M:\alpha(X)=X\},\qquad
        \mathcal A=\bigvee_{s\in\mathbb R}e^{isp}\mathcal B e^{-isp}.
$$
每个 $\mathcal A$ 中的算子与 $W,W^*$ 交换。这由 $WX=\alpha(X)W$ 同时用于 $X,X^*\in\mathcal B$ 得到。

## 正向平移保持固定代数

令 $R_0=(1+H)^{-1}$。由 (3)，
$$
                         R_0\ge W R_0 W^* .                          \tag{4}
$$
在 $\langle\eta,R_0\eta\rangle$ 的变分式中把输入限制成 $W\xi$，使用等距性和 (3) 即得。对 $W\xi=\xi$ 有 $W^*\xi=\xi$，所以 (4) 在 $\xi$ 上二次式取等，得到 $R_0\xi=W R_0\xi$。故 $W$ 的固定向量空间约化 $H$。对 $X\in\mathcal B$，$e^{irH}Xe^{-irH}\Omega$ 仍是固定向量，而 $r\ge0$ 时此共轭在 $\mathcal M$ 内，真空分离性给
$$
                e^{irH}\mathcal A e^{-irH}\subset\mathcal A
                                       \qquad(r\ge0).               \tag{5}
$$
最后用了 $p,H$ 强交换。

## 归纳极限中的固定元

取等距 $i_j:\mathcal H\to\widetilde{\mathcal H}$，$j=0,1,2,\ldots$，满足
$$
       i_j=i_{j+1}W,\qquad
       \widetilde{\mathcal H}=\overline{\bigcup_j i_j\mathcal H}.
$$
这是把每份 $\mathcal H$ 按 $W$ 嵌到下一份所得的完备化。$\widetilde\Omega=i_j\Omega$ 与 $j$ 无关。$D i_j=i_{j+1}$ 定义一个酉，因像中已含所有层。$p$ 和 $U_f$ 有同一份延拓 $\widetilde p,\widetilde U_f$，在每层与 $i_j$ 交织，$p$ 先延拓整条酉群。二者都与 $D$ 交换。

对 $X\in\mathcal M$ 定义
$$
               X^{(j)}i_l=i_l\,\alpha^{l-j}(X)
                                            \qquad(l\ge j),
$$
对 $Y\in\mathcal M'$ 用 $\alpha'$ 同样定义 $Y^{(j)}$。这是相容的保幺星表示，因 $WX=\alpha(X)W$ 及对偶侧的同一关系，范数保持由第 $j$ 层可见。令 $\widetilde{\mathcal M},\widetilde{\mathcal N}$ 分别由两族生成。它们对易，因任取两枚生成元可在所有充分大的层上检验。$\widetilde\Omega$ 对两代数都循环，故也都分离。$D X^{(j)}D^*=X^{(j+1)}$，同样对另一侧成立，并且第零层代数包含在第一层代数中，所以 $\operatorname{Ad}D$ 双向保持两代数。

$\widetilde{\mathcal M}$ 中任意 $D$ 固定元都形如 $X^{(0)}$，$X\in\mathcal B$。事实上任一 $D$ 固定向量到 $i_j\mathcal H$ 的投影范数与 $j$ 无关，故已在第零层。对固定元 $A$ 用此于 $A\widetilde\Omega$。压缩 $X=i_0^* A i_0$ 与 $\mathcal M'$ 交换，因为 $A$ 与每个 $Y^{(0)}$ 交换且 $i_0\mathcal H$ 约化后者。故 $X\in\mathcal M$。$X^{(0)}$ 与 $A$ 作用于真空相同，所以二者相等。再用 $D^* i_0=i_0 W$，有 $W X\Omega=X\Omega$，即 $X\in\mathcal B$。反之对 $X\in\mathcal B$，$X^{(0)}=X^{(1)}$，所以是 $D$ 固定元。对偶侧用同一证明。即
$$
     \widetilde{\mathcal M}^{D}=\{X^{(0)}:X\in\mathcal B\},\qquad
     \widetilde{\mathcal N}^{D}
                =\{Y^{(0)}:Y\in\mathcal M',\ \alpha'(Y)=Y\}.
$$
这一论证不要求原半群满射。

## 逐层取交织的极限

令 $R_j'=i_j R_0 i_j^*$，在该层正交补上取零。(4) 给 $R_j'\le R_{j+1}'$，故强趋于某正收缩 $R_\infty$。其核包含于全部 $R_j'$ 的核的交，因而为零。令 $\widetilde H=R_\infty^{-1}-1$，它与 $\widetilde p,D$ 强交换，后者由 $D R_j'D^*=R_{j+1}'$ 得到。对固定 $a,b>0$，
$$
     i_j e^{i(bp-aH)}i_j^*
              \longrightarrow D_{a,b}^\infty
                         =e^{i(b\widetilde p-a\widetilde H)}
                                    \quad\text{强星收敛}.             \tag{6}
$$
确实对 $e^{-iaH}$ 作 $R_j'$ 的函数演算，在零处指定函数值零。可先于零附近连续截断，由极限的零核撤去截断，伴随同样。

对连续非负紧支 $f$，$b\ge8\|f\|_\infty$。用[整楔交织算子](../copy/implement.md#除掉平均及已有的位移)取
$$
  e^{i(bp-aH)} X e^{-i(bp-aH)}=U_f Y,\quad
       X\in\mathcal M,\quad Y\in\mathcal M',\quad
       \|X\|,\|Y\|\le1,\quad
       1-\Re\langle\Omega,Y\Omega\rangle\le C_f/(b\sqrt{ab}).
$$
令 $D_j=i_j e^{i(bp-aH)}i_j^*$，则在全归纳极限空间上有
$$
         D_j X^{(j)}D_j^*
                  =\widetilde U_f Y^{(j)} i_j i_j^* .
$$
两边在第 $j$ 层以外都是零。这一步不要求 $W$ 与 $H$ 交换。按 (6) 及 $i_j i_j^*\to1$，在任意两槽中将 $D_j$ 换为 $D_{a,b}^\infty$ 并撤掉末投影，误差趋零。对 $j$ 从零到 $n-1$ 平均，取 $X^{(j)},Y^{(j)}$ 的平均的共同弱聚点 $X_0,Y_0$，它们在各自的极限代数中且由 $D$ 固定。故有
$$
       D_{a,b}^\infty X_0 (D_{a,b}^\infty)^*
                     =\widetilde U_f Y_0,\qquad
       1-\Re\langle\widetilde\Omega,Y_0\widetilde\Omega\rangle
                                 \le C_f/(b\sqrt{ab}).              \tag{7}
$$

现在如[固定代数生成光面位移](../copy/fixed.md#把交织算子送回固定代数)，取 $a=1/n,\ b=n$。$Y_0$ 随 $n$ 强星趋于恒等，因为它和伴随都为收缩，在真空上收敛，且可在稠密集 $\widetilde{\mathcal M}\widetilde\Omega$ 上交换。将 (7) 两侧共轭 $e^{ia\widetilde H}$，右端强趋 $\widetilde U_f$。左端为 $e^{ib\widetilde p}X_0e^{-ib\widetilde p}$，上一节说明其在第零层上的限制属于 $\mathcal A$。压回第零层得 $U_f\in\mathcal A$。紧支正负部分及二次增长截断给
$$
                         e^{isQ}\in\mathcal A
                                     \qquad(s\in\mathbb R).          \tag{8}
$$

## 两份正向作用在固定代数上一致

给出另一个可以单独用的结论。记
$$
     \widetilde{\mathcal A}=
       \bigvee_{s\in\mathbb R}e^{is\widetilde p}\,
                   \widetilde{\mathcal M}^D e^{-is\widetilde p}.
$$
每一层 $i_j\mathcal H$ 都约化此代数，其限制均为同一份 $\mathcal A$。事实上各个生成元已逐层按同一份算子作用，取弱闭包时此性质保留，反过来任一逐层相容的 $A\in\mathcal A$ 都可由生成元的有界强逼近得到。每个 $r\ge0$，$\operatorname{Ad}e^{ir\widetilde H}$ 在 $\widetilde{\mathcal A}$ 上就是逐层的 $\operatorname{Ad}e^{irH}$。

先说明 $e^{ir\widetilde H}$ 将 $\widetilde{\mathcal M}$ 共轭进自身。对 $X^{(k)}$，在 $j\ge k$ 层用
$$
       \big(e^{irH}\alpha^{j-k}(X)e^{-irH}\big)^{(j)}
                    \in\widetilde{\mathcal M}.
$$
这组一致有界算子压到第 $j$ 层后，由 (6) 的同一函数演算强趋于所求共轭。压缩前也强收敛，因为末层投影强趋恒等且约化各自的算子。再对生成元取闭包即可。

对 $W\xi=\xi$，$R'_j i_0\xi=i_j R_0\xi=i_0 R_0\xi$，由 (4) 时的固定向量论证。所以 $e^{ir\widetilde H} i_0\xi=i_0 e^{irH}\xi$。因此对 $X\in\mathcal B$，
$$
           e^{ir\widetilde H} X^{(0)}e^{-ir\widetilde H}
                       =(e^{irH}X e^{-irH})^{(0)} .
$$
两边均在 $\widetilde{\mathcal M}$ 内且真空作用相同。右边的原算子仍固定，由 (5) 前的论证。再用两份正平移都与相应的光向平移交换，得到结论。此节只用 (3)–(6) 和等距端同态，未用光面交织 (7)。

## 从倒振子读出满射

由[倒振子的酉群乘积](../modular/oscillator.md#差算子的交换子界)，对于 $t\ge0,\ s>0$，
$$
        V_{-s}(-t)e^{-itH/s}\in\mathcal A .
$$
事实上 $V_{-s}(-t)=e^{-isQ} e^{it\overline{(H-s^2Q)}/s} e^{isQ}$。在中间用等步长的 $H,Q$ 酉群乘积，将所有 $H$ 平移移到最右，恰被 $e^{-itH/s}$ 抵消。余下各因子均为 $Q$ 的酉群或它们经非负 $H$ 平移的共轭，属于 $\mathcal A$ 由 (5)、(8) 得到。取强极限即得断言。

在 $t=1$ 送 $s\to\infty$，由 (2) 得 $G_{-1}W\in\mathcal A$。因此它与 $WW^*$ 交换，而 $G_{-1}$ 自己与该投影交换。于是 $W$ 与 $WW^*$ 交换，$W^*W=1$ 迫使 $WW^*=1$。等距半群在时刻一满射，所以所有时刻都满射，先取 $0\le t\le1$ 再用半群律。正半径部分因而给酉群，$b$ 的原对称实现本质自伴，有界 $C$ 谱段的并仍为核心。此即[平移分裂及横向比较](../copy/row.md)所需的额外假设，故得全阶共形。
