# 重抽单点后的双投影与有效电流

在三维最近邻 XY 模型取 $\beta>0$ 和任意 Gibbs 态 $\eta$。用[两色 Edwards–Sokal 加边](split.md)，无需加入连续的桥。记 $\mathcal O$ 为全部顶点振幅、两色开闭和无穷簇上的符号标签所生成的域，见[电缆角增量](cable.md)。$\mathbb E$ 包含自旋与开边两种随机性。

以下将 $s_i=(X_i,Y_i)$ 写成二维实向量，$v\wedge w$ 表示它们的行列式。取格点的一个奇偶类 $I$。记 $\partial i$ 为 $i$ 的六个邻点，$D_i=\{i\}\cup\partial i$。对 $c=X,Y$ 令
$$
 B_i^c=\{D_i\cap\mathcal I_c\ne\varnothing\},\qquad B_i=B_i^X\cap B_i^Y ,
$$
其中 $\mathcal I_c$ 为本色无穷开簇之并。删去接触 $i$ 的全部格边后，$B_i^c$ 等价于 $\partial i$ 中至少一点仍属本色无穷簇。因为恢复这些格边只能合并有限个分量。

## 局部中心化的估计

在 $I$ 中有限多个点各给一个实函数 $Z_i=Z_i(s_{D_i})$，其余点置零。要求

* 给定 $i$ 以外的自旋后，$Z_i$ 均值为零，并且 $|Z_i|\le b_i$，$b_i$ 为确定常数。
* 在 $D_i$ 上同时把所有 $X$ 坐标反号时 $Z_i$ 变号，同时把所有 $Y$ 坐标反号时亦变号。

令
$$
      U=\mathbb E\left[\sum_i Z_i\mid\mathcal O\right],
      \qquad Q=\sum_i b_i^2\mathbf1_{B_i}.
$$
则对任意 $h>0$、$p\ge1$，
$$
 \mathbb E[\mathbf1_{\{Q\le h\}}|U|^p]\le C_{p,\beta} h^{p/2}.        \tag{1}
$$
特别地，对任意 $0\le q\le1$ 有
$$
 \boxed{\quad
   \mathbb E[qU^2]\le C_\beta\mathbb E[qQ^2]^{1/2}.
 \quad}                                                               \tag{2}
$$
这允许 $q$ 读取全部振幅。无权时还有 $\mathbb E[U^2]\le C_\beta\mathbb E Q$。

### 把中心化分给两种颜色

令 $F\subset I$ 是上述有限支撑。固定 $F$ 以外的全部自旋和不接触 $F$ 的全部开闭，记这些数据为 $\mathcal D$。各 $i\in F$ 的自旋连同其六条边上的两色开闭组成相互独立的随机组，因为 $F$ 内无格边。记本点两色的整组开闭为 $\omega_i^X,\omega_i^Y$，写
$$
  p_i=\Pr(\omega_i^X=\varnothing\mid\mathcal D,\omega_i^Y)
     \ge e^{-12\beta}.
$$
的确，给定完整自旋时，六条第一色格边均闭的概率至少是这个数。定义
$$
   Z_i^Y=\frac{\mathbf1_{\{\omega_i^X=\varnothing\}}}{p_i}
                  \mathbb E[Z_i\mid\mathcal D,\omega_i^Y],\qquad
   Z_i^X=Z_i-Z_i^Y .
$$
对 $c=X,Y$ 及其另一色 $d$，
$$
   \mathbb E[Z_i^c\mid\mathcal D,\omega_i^d]=0,\qquad
   |Z_i^c|\le (1+e^{12\beta}) b_i.                                     \tag{3}
$$
第一色由定义。第二色在 $\omega_i^X\ne\varnothing$ 时恒为零，在其余事件上的总积分是 $\mathbb E[Z_i\mid\mathcal D]=0$。这一步专门为同一个角变量同时影响两色开边而设。

由有限簇翻转，$\mathbb E[Z_i\mid\mathcal O]$ 在 $B_i$ 外为零。若某色在 $D_i$ 中全是有限簇，同时翻转该色接触 $D_i$ 的所有簇即可。因此
$$
        U=\mathbb E[U_X+U_Y\mid\mathcal O],\qquad
        U_c=\sum_{i\in F}\mathbf1_{B_i^c}\mathbf1_{B_i^d} Z_i^c .         \tag{4}
$$
此处只要求 $Z_i$ 有规定的反号性，分解后的每一项无需单独具备这种性质。

### 从无穷分量向内揭示

固定 $\mathcal D$ 与全部 $\omega_i^d$。于是各 $B_i^d$ 已知，剩余的点组条件独立。先在删去全部接触 $F$ 的格边的 $c$ 色图上，标出所有无穷分量。依某个固定次序，每次选择一个尚未读取、且有邻点在当前已知无穷分量中的 $i\in F$，读取该点组，恢复其 $c$ 色边并更新无穷分量。没有这种点就结束。

所读点恰为 $B_i^c$ 成立的点。每个读点显然有此性质。结束时，尚未恢复的格边都不接触已知无穷分量，且只有有限多条，故不能创造新的无穷分量。这里尚未读取的点在当前图中是孤点。由 (3)，读取时加入的 $\mathbf1_{B_i^d} Z_i^c$ 是鞅差，其绝对值至多 $(1+e^{12\beta}) b_i\mathbf1_{B_i^d}$，此界在读取之前已知。正交求和给出 $\mathbb E U_c^2\le C_\beta\mathbb E Q$，再用 (4) 即得无权二阶式。

若下一次读取会使已读点的 $\sum b_i^2\mathbf1_{B_i^d}$ 超过 $h$，就在读取之前停止。记停和为 $U_{c,h}$。原定读取的总预算等于 $Q$，故在 $\{Q\le h\}$ 上 $U_{c,h}=U_c$。对任意 $t\in\mathbb R$，逐项使用中心有界增量的指数矩界，得
$$
     \mathbb E e^{tU_{c,h}}\le
           \exp\big((1+e^{12\beta})^2 t^2 h/2\big).
$$
具体地，每步将指数减去 $t^2/2$ 乘本步可预测绝对界的平方，所得指数过程是上鞅。由高斯尾积分及 (4)，在 $\mathcal O$ 可测的 $\{Q\le h\}$ 上作条件 Jensen，得到 (1)。

为证 (2)，置 $L=\mathbb E[qQ^2]^{1/2}$。$L=0$ 时由 (1) 在 $\{Q=0\}$ 上取极限即可。否则在 $\{Q\le L\}$ 用 (1) 的 $p=2$ 情形。对 $k\ge0$，在 $A_k=\{2^k L<Q\le2^{k+1}L\}$ 上有
$$
 \mathbb E[q\mathbf1_{A_k}U^2]
 \le \mathbb E[q\mathbf1_{A_k}]^{3/4}
         \mathbb E[\mathbf1_{A_k}|U|^8]^{1/4}
 \le C_\beta 2^{-3k/2}2^{k+1}L .
$$
求和即证。这里没有把一般振幅权放进鞅中心化条件。

## 两个活跃点的加权计数

现在取全对齐磁化为零、$\eta\ne\pi$ 极端，并假设[局部折叠交比](balance.md)满足
$$
            B=\limsup_n R(Q_n)/(m_{\lfloor n/2\rfloor}^+)^2>0 .
$$
令 $q_0=r_0 u_0 M_0 N_0$，其中 $M,N$ 是两色冻结耦合下的正边界符号均值。记
$$
   A_d=\{i:\operatorname{dist}_1(i,\mathcal I_X)\le d,            \operatorname{dist}_1(i,\mathcal I_Y)\le d\}.
$$
对固定 $d$ 和 $b\ge1$，有
$$
       \boxed{\qquad \mathbb E[q_0|A_d\cap Q_b|^2]\le C_d b^4 .\qquad} \tag{5}
$$
这里以及下文的常数允许依赖 $B,\beta$。这是[共同邻域计数](recurrence.md#无穷簇的计数)的二阶版。

取 $x,x'$ 和 $y,y'$ 分别见证 $i,j$ 属于 $A_d$，即 $x,x'$ 属于第一色无穷簇，$y,y'$ 属于第二色无穷簇，$x,y$ 距 $i$ 至多 $d$，$x',y'$ 距 $j$ 至多 $d$。给定振幅和符号尾，两色独立，每色两点同时到无穷的概率至多为本色正边界的符号二点。事实上在有限盒内同时出盒是递增开边事件，被全接线支配，而在全接线下两点同时出盒就已经连通。用越来越大的盒即得所称上界。以 $P_X,P_Y$ 记两色正边界极限。再由 Griffiths，见证事件乘 $q_0$ 的期望至多为
$$
   \eta\left[r_0u_0 P_X(\sigma_0\sigma_x\sigma_{x'})
                  P_Y(\tau_0\tau_y\tau_{y'})\right].
$$
在右端额外乘入 $r_x r_{x'}u_y u_{y'}$ 只需固定常数。为见此，把 $x,x',y,y'$ 上的两种振幅都放进至少 $1/2$ 的范围，给定其余振幅时有一致正概率。在至多 $24$ 条边上每色边强至少为此前四分之一。按[单边有理式比较](recurrence.md#从带振幅的读数到邻点)，每个正边界符号矩至多损失固定倍数。该论证同样适用于三点，因为有限正边界图加鬼点后的高温展开分子、分母仍各自是关于 $\tanh J$ 的非负仿射式。若所改的点含原点，前因子 $r_0u_0$ 也至多损失固定倍数。最后对这些点的条件律积分。

取
$$
 F=r_0 r_x r_{x'} P_X(\sigma_0\sigma_x\sigma_{x'}),\qquad
 H=u_0 u_y u_{y'} P_Y(\tau_0\tau_y\tau_{y'}).
$$
$F$ 递增、$H$ 递减，故[三点折叠比较](balance.md#定理)的同一证明给
$$
 B\,\eta(FH)
 \le \frac{\mathcal W_K(0,x,x')\mathcal W_K(0,y,y')}{4c_1^2},
 \qquad c_1=3/8.
$$
确切地说，在该证明中把正边界三个均值的积换成正边界三点，单调性仍由 Griffiths 给出，重建律中的三点这时恰好等于振幅读数的期望。余下与全对齐角的比较及 Wick 上界完全相同。上式允许编号点重合，$K$ 为参考 XY 单分量二点。

由 $K_{ab}\le C/(1+|a-b|)$，每张表的 $\mathcal W_K$ 都至多为
$$
 C_d\left(\frac1{1+|i|}+\frac1{1+|j|}+\frac1{1+|i-j|}\right).
$$
平方后对 $i,j\in Q_b$ 求和为 $O_d(b^4)$。见证选择数只依赖 $d$，故得 (5)。

## 穿过一个奇偶类的角电流

令 $I$ 为黑点，白点为其补集，边从黑向白定向。写
$$
   P_i=\sum_{j\sim i}s_j,\qquad
   h(t)=\frac{\int_0^{2\pi}\cos\theta\,e^{\beta t\cos\theta}d\theta}
                   {t\int_0^{2\pi}e^{\beta t\cos\theta}d\theta},
   \qquad h(0)=\beta/2 .
$$
给定白点后，黑点相互独立且均值为 $h(|P_i|)P_i$。因此任意有限支撑格函数 $f$ 的旋转分数和给定白点后的均值分别为
$$
 \begin{aligned}
  J(f)&=\beta\sum_{i\in I}\sum_{j\sim i}
                    (f_j-f_i)\, s_i\wedge s_j,\\
  J_{\rm w}(f)&=\beta\sum_{i\in I} h(|P_i|)
             \sum_{\{j,k\}\subset\partial i}(f_k-f_j)\,s_j\wedge s_k .
 \end{aligned}
$$
第二式的每一对只取一次，源于将第一式中的 $s_i$ 换成其条件均值再合并两种次序。也可先对黑点积分，白点的密度含因子
$\int_0^{2\pi}e^{\beta |P_i|\cos\theta}\,d\theta$，其角导数给出同一个 $J_{\rm w}$（按转动方向相差整体符号）。

令 $f_n$ 为[对数截断](recurrence.md#对数截断)，在固定 $Q_m$ 中为一，在 $Q_{2^n m}$ 外为零，取 $m\ge1$。在 (5) 的假设下，
$$
  \boxed{\quad
    \mathbb E\left[q_0\left(\mathbb E[J(f_n)-J_{\rm w}(f_n)\mid
                      \mathcal O]\right)^2\right]\le C/n .
  \quad}                                                               \tag{6}
$$
也可将 $\mathcal O$ 换成振幅和符号尾所给的 $\mathcal H$。这是因为 $\mathcal H\subseteq\mathcal O$ 模零且 $q_0$ 只读振幅。

证明时取
$$
 Z_i=\beta\sum_{j\sim i}(f_n(j)-f_n(i))
           (s_i-h(|P_i|)P_i)\wedge s_j,\qquad
 b_i=2\beta\sum_{j\sim i}|f_n(j)-f_n(i)|.
$$
这满足 (1) 的所有条件，$B_i=\{i\in A_1\}$。第 $k$ 个二进环上 $b_i\le C/(n 2^k m)$，内外边界取同样的界。按加权 $L^2(q_0\,d\Pr)$ 三角不等式及 (5)，
$$
    \mathbb E[q_0 Q^2]^{1/2}
       \le C\sum_{k=0}^{n-1}
           \frac{\mathbb E[q_0 |A_1\cap Q_{2^{k+1}m+1}|^2]^{1/2}}
                {n^2 (2^k m)^2}
       \le C'/n .
$$
代入 (2) 即证。这给出一次全奇偶类积分后电流的替换，未估计余下白点电流自身的投影。

## 有限块的范围

把 $F$ 中的每个待抽点换成有限块 $V_i$，要求各块不交且没有连接两块的格边。改用 $D_i=V_i\cup\partial V_i$，其中 $\partial V_i$ 为外邻点。令 $Z_i$ 只读 $D_i$，给定块外中心化，并仍在每个坐标的整体反号下变号。则 (1)–(2) 和相应的无权式仍成立，常数可依赖所有块中接触边数的最大值。确实，给定块外自旋后各块条件独立，从无穷分量揭示的步骤只使用有限块性质。把 $\omega_i^c$ 改为全部接触边的开闭即可。当最大接触边数为 $L$ 时，(3) 的 $1+e^{12\beta}$ 变成 $1+e^{2\beta L}$。若把 $\omega_i^c$ 缩成它在 $\partial V_i$ 上诱导的连通关系，揭示算法仍成立，且只要所有穿出块的边都闭就得到离散划分，因此此处的 $L$ 可降为穿出边数的最大值。由于 (4) 在分解之前已成立，分解中只固定另一色的边界划分即可。

特别是对固定的有限块尺寸，取一族不交不相邻的块，在每块中把涉及该块的所有角电流之和减去给定块外的条件均值。两者之差在 $D_i$ 的每个坐标整体反号下都变号。以块内任一点作中心，(5) 的 $d$ 取大于块直径，重复 (6) 得有同样的 $O(1/n)$ 误差界，常数允许依赖最大直径。这里没有取得块直径趋于无穷时的一致估计。
