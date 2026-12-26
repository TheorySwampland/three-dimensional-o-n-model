# 等权层环的单层正算子

**研究推导，待复核。** 三维最近邻零场单位球面，固定有限 $N\ge3$。在偶周期磁化率端点先取周期热力学极限，沿 W、可积二荷纪录及[层网络的共同子列](layer.md#层和空间)。用 $M=v^{\mathsf T} Y,\ X=(I-vv^{\mathsf T})Y$，$K$ 是单色协方差，$\eta^2=\tau$。以下用正算子的幂处理[分层投影](partial.md)中多个层同时读同一个缩放参数时的乘积。

## 一个径向函数

取整数 $m\ge2$，固定 $\beta>1$。记
$$
   d_h(M)=\exp\{h\cdot M-|h|^2/2-\beta|M-h|^2/2\},
                     \qquad h\in\mathbb R^N .
$$
用余模实空间的对称 Fock 空间，向量 $e_x=(x^{\otimes k}/\sqrt{k!})_{k\ge0}$ 的内积是 $e^{x\cdot y}$。定义正算子和径向函数
$$
          P_R(h)=\mathbb E\,d_h(M)\,
                           |e_{X/\sqrt2}\rangle\langle e_{X/\sqrt2}|,
              \qquad g_{m,R}(h)=\operatorname{tr}P_R(h)^m.
$$
在固定格距的有界自旋上是正迹类算子。于是
$$
          g_{m,R}(h)=\mathbb E
                   \exp\{\tfrac12\sum_{i=1}^m X_i\cdot X_{i+1}\}
                                    \prod_{i=1}^m d_h(M_i),
                                                                    \tag{1}
$$
层号按模 $m$ 取，$m=2$ 时同一层边计算两次。

令 $A$ 为此等权环的层阵，主列为 $a_i=1/\sqrt m$。$D_m$ 表[层与空间](layer.md#层和空间)在各空间边为恒等时的 $D_1(1)$，即余模的高斯重叠积分。则
$$
 \boxed{\quad
        g_{m,R}(u/\eta)\ \longrightarrow\
           (1+\beta)^{-mN/2}D_m\mathcal L(u)^m
                                      \qquad\text{于 }L^1(du).
             \quad}                                                \tag{2}
$$
另有
$$
            \int_{|h|\le H}g_{m,R}(h)\,dh\lesssim_{m,\beta} H^N
                                          \quad(H\ge1).             \tag{3}
$$

写
$$
       \bar M=m^{-1/2}\sum_i M_i,\qquad
       B=\tfrac12\sum_i X_i\cdot X_{i+1},\qquad
       W=\tfrac12 M^{\mathsf T} A M+B
$$
其中层阵默认与颜色恒等作张量积。记 $J=aa^{\mathsf T}$。在 (1) 中对 $h$ 完成平方，得到
$$
     g_{m,R}(h)=
        \mathbb E e^W
         \exp\{-\tfrac12 M^{\mathsf T}(A-J+\beta(I-J))M
                          -\tfrac{1+\beta}2|\bar M-\sqrt m h|^2\}.
                                                                    \tag{4}
$$
后两个二次惩罚均非负。在全耦合 $e^W$ 的归一律下，$(I-J)M$ 收敛到 $a^\perp$ 上协方差为 $(I-A)^{-1}$ 的高斯。在[只给主模](layer.md#只给主模耦合)时这由线性化计算，余模重叠的指数按[全耦合压强](layer.md#压强)一致可积，极限又与该高斯独立。

因此 (4) 的 $h$ 积分给 $(2\pi/(m(1+\beta)))^{N/2}$，另一个因子在极限中把原来 $a^\perp$ 的行列式因子 $D_0(1)$ 换成 $(1+\beta)^{-(m-1)N/2}$。代入全耦合公式，正好得到 (2) 的积分极限。固定 $u$ 在 (1) 中用独立的 $u/\eta$ 实场，保留负平方项，按[强场中心联合收敛](../largefield/pressure.md#初始强场的重叠)和 Fatou 得 (2) 右边的下极限。合并积分极限即证 (2)。

## 截到一个实场球

取 $0<b<1$，记 $D_*=|B|+b\sum_i|M_i|^2/2$。先记录独立层的尾界
$$
         \Pr\{D_*>k\}\lesssim e^{-(1+c)k}
                   \qquad(1\le k\le H_*=\tau^{-7/6}).              \tag{5}
$$
这是[独立两层的尾估计](../onset/tail.md#有限个低模式)在环上的直接应用。对给定小数 $\xi>0$，按该文 (2) 对环上每一条边作相同的充分细而固定的空间胞投影 $F$，先以 $O(e^{-3k})$ 的费用去掉绝对值超过 $\xi k$ 的高模重叠之和。因 $\|A\|\le1$，余项受 $\sum_i\|F X_i\|^2/2$ 控制。
对所有 $\sqrt b M_i,F X_i$ 拼接的列作有限球面网。任一单位方向在参数 $p\sqrt k$、$p$ 固定时的对数矩母函数至多
$k(p^2\max(b,1-\gamma/N)/2+o(1))$，由[谱隙 (4)](../continuation/response/ising.md#保留任一分量的空间谱隙)逐层合计，余项除以 $k$ 至多为 $C_{F,p} k\tau^2$。取 $\xi$ 和网孔足够小，优化 $p$ 得 (5)。

在 (3) 只须处理 $1\le H\le 1/(\sqrt2\eta)$。限于 $D_*\le L H^2$，则 $W\le C_b L H^2$。用 (4) 对 $h$ 积分，费用至多
$$
          C_{b,L}\mathbb E e^{(1-1/(2H^2))W}
                           \lesssim_{b,L} H^N ,
$$
后一步由[弱层权的压强界](scalar.md#按两种能量分层)的同一计算。具体地，参数有严格次临界极限时用[次临界主模](fock.md)，$H\to\infty$ 且 $\tau H^2\to0$ 时用[内部区间式 (5)](fixed.md#内部区间的导数)在 $u=0$ 的值，$\tau H^2$ 有正下界时用全耦合上界。在 $LH^2<D_*\le H_*$ 中，(1) 的被积式至多为 $e^{D_*+C_b H^2}$，由 (5) 取 $L$ 充分大即够。最后在 $D_*>H_*$ 用 (4) 作全积分。
因 $D_*\lesssim |W|+\sum_i |M_i|^2$，[末端指数矩 (9)](turn.md#一个有小超额的水平)在全耦合下给至多 $C\eta^{-N}e^{-c'\tau H_*}=o(1)$ 的费用，得到 (3)。

## 对所有低维片的正算子逼近

取任一正维子空间 $E\subset\mathbb R^N$，在 $E$ 上取 Lebesgue 测度 $du$。另取任意固定 $\sigma>0$，$w$ 在 $\mathbb R^N$ 上用协方差 $\sigma^2 I$ 的中心高斯 $\nu$。置 $h=u/\eta+w$。沿[径向低维片的证明](radial.md#切到一个低维片)，由 (2)–(3) 得
$$
          g_{m,R}(h)\longrightarrow
                (1+\beta)^{-mN/2} D_m\mathcal L(u)^m
                                    \quad\text{于 }L^1(du\,d\nu).
                                                                    \tag{6}
$$
$w$ 在 $E$ 中的分量只使 $u$ 平移 $\eta\Pi_E w$，故该文只用 $E^\perp$ 上的噪声已足够。这里子空间至少一维，避免小球积分在零处出现对数。

取 $P_{\rm G}$ 为把 $X$ 换成各余模 $\sqrt{\ell_j}G_j$ 后的高斯正算子，不含 $d_h$。在无限多个模式上按有限前缀定义，利用对应的真空向量嵌入共同的 Fock 空间。则有
$$
    \boxed{\quad
         P_R(h)\longrightarrow (1+\beta)^{-N/2}\mathcal L(u)P_{\rm G}
                           \qquad\text{于 }L^m(du\,d\nu;S_m),
          \quad}                                                   \tag{7}
$$
$S_m$ 是 Schatten $m$ 范数。

给出逼近细节。对正算子 $P$，正交投影 $\Pi$，记 $Q=I-\Pi$。把 $P$ 和 $(\Pi-Q)P(\Pi-Q)$ 取平均，得
$$
        \|\Pi P\Pi\|_{S_m}^m+\|Q P Q\|_{S_m}^m\le\|P\|_{S_m}^m .
$$
由 $P^{1/2}$ 分解及 Schatten Hölder，
$$
           \|Q P\|_{S_m}\le
                     \|Q P Q\|_{S_m}^{1/2}\|P\|_{S_m}^{1/2}.
$$
所以只要投影块的范数趋近总范数，就能在 $S_m$ 中逼近整个算子。对高斯先截取有限个空间模式，投到更少模式的 Fock 空间正好是对应的高斯算子，因 $e_x$ 投到子空间的 Fock 空间就是相应投影列的指数向量。各截断算子的 $m$ 次范数幂，按 (1) 的高斯积分趋于 $D_m$。因此这些算子在 $S_m$ 收敛，定义 $P_{\rm G}$。

对任意固定的一批正极限特征值和总次数有界的 Fock 单项式，$P_R(h)$ 在它们上的矩阵元逐点收敛到 (7) 右端。确实仅需在独立单层加实场 $h$ 后保留余模多项式和 $e^{-\beta|M-h|^2/2}$，用[强场中心联合收敛](../largefield/pressure.md#初始强场的重叠)及单层剖面。每个有限矩阵块的范数 $m$ 次幂由 (6) 的函数上控，故收敛于所需的积分范数。把这些块逐步增大，极限右侧能用它们逼近，且总范数的 $m$ 次幂恰为 (6) 右端的积分。上面的两个算子界再用一次积分 Hölder 即得 (7)。

这也说明 $\beta>1$ 的作用。共同变量的积分恰好比实际未旋转的层环多扣一份层差平方，余模仍可用全部空间模式。由此能在[实场参数共用的层环](circuit.md)中处理 $m>2$，无需固定实场下的逐点 $m$ 次矩上界。

## 两端权不相等

对任意固定 $0<r<1$，令
$$
        P_R^{r}(h)=\mathbb E\,d_h(M)\,
                   |e_{\sqrt r X}\rangle\langle e_{\sqrt{1-r}X}|.
$$
$P_{\rm G}^{r}$ 按相同端权取高斯版。则对任意固定实数 $p\ge2$，
$$
         P_R^{r}(h)\longrightarrow
                  (1+\beta)^{-N/2}\mathcal L(u)P_{\rm G}^{r}
                      \qquad\text{于 }L^p(du\,d\nu;S_p).
                                                                    \tag{8}
$$
$h=u/\eta+w$ 如 (7)。当 $p$ 是偶数时，$\operatorname{tr}[(P_R^{r})^*P_R^{r}]^{p/2}$ 是 (1) 的层环，层边系数由 $1/2$ 改成沿环交替 $r,1-r$。每层行和仍是一，主列仍为均匀单位列，$p=2$ 时两边合并成系数一。其余谱在一以下，(2)–(6) 的论证对这一层环原样成立，仅将 $D_m$ 改为相应的余模因子。(5) 中仍是固定条数的边和范数为一的层阵。

对不自伴的 $P$，将前述分块不等式用于 $P P^*$ 的 $S_{p/2}$ 范数，得
$$
        \|\Pi P\|_{S_p}^p+\|(I-\Pi)P\|_{S_p}^p
                                           \le\|P\|_{S_p}^p .
$$
对 $P^*P$ 用同样的方法控制另一侧。故两个尾部都能从 $\|\Pi P\Pi\|_{S_p}^p$ 与总范数 $p$ 次幂之差控制。和 (7) 一样取有限块极限即得偶数 $p$ 的 (8)。夹在两个相邻偶数之间的指数，对算子差的奇异值及积分变量一起用 Hölder 即得。有限个给定的 $r,p$ 可在同一列上使用。
