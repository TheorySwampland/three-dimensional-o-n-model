# 一份红色总时间到一份蓝色总时间的谱

**研究推导，待复核。** 采用[单圈方差](../plateau/variance.md)的周期端点 $\beta_*$、固定 $N\ge3$ 和牛顿平台。把该文的判据化为一份只给逐点总量、不保留圈的自伴转移。对 $p=1/N$ 就是两根真实坐标的逐点平方。若 W，则这份转移除掉**所有单点函数的闭线性张成**以后，仍须有任意多维趋近于 $+1$ 的谱。也可以把 $p$ 取为任意小的固定正数。以下先给任意有限图上的定量式。

## 两个独立颜色

有限零场铁磁球面图，$\theta=N/2$。采用[给定总时间的真空圈](../insert/sample.md#真空圈的大小)，含零步圈，各点总时间为一。独立给每枚圈取红、蓝、其它三种标号之一，概率为 $p,p,1-2p$，其中 $0<p<1/2$。两种颜色在同一枚圈上互斥。红、蓝逐点总时间表记为 $A,B$，联合律可交换。定义自伴收缩
$$
                  P F(A)=\mathbb E[F(B)\mid A].
$$
这只涉及一个表的函数。若 $p=d/N$，$d$ 为整数，两表恰是原自旋在两组互相正交的 $d$ 维块内的平方振幅。据[逐圈染色](../coloring/limit.md#给定颜色)，$p=1/N$ 时可先给定 $A_i=(s_i^1)^2$，再在半径 $\sqrt{1-A_i}$ 的零场 $O(N-1)$ 图上抽出第二根实轴的逐点平方。

对一般 $p$，给定 $A$ 后先在总时间 $\mathbf1-A$ 下抽强度 $\theta(1-p)$ 的圈，再独立按概率 $p/(1-p)$ 保留各圈。保留者为蓝。这是 Poisson 分割和密度条件化，因为给定各色总表后各色圈系相互独立。可先在足够大的统一质量下用裸圈律，逐色取非零步圈，再给每点补上独立 Gamma 零步总量。这样各色在严格正象限都有密度，分割公式逐点适用于共同总表 $\mathbf1$。

## 单点空间的全部特征值

令 $\mathcal A$ 为所有单点函数 $f(A_i)$ 的闭线性张成，包含常数。对每一固定 $i$，
$$
   A_i\sim\operatorname{Beta}(\theta p,\theta(1-p)),\qquad
   B_i\mid A\ \overset{\rm law}=\ (1-A_i)D,\qquad
              D\sim\operatorname{Beta}(\theta p,\theta(1-2p)).
                                                                    \tag{1}
$$
注意这里给了**整张**红表。给定各点总时间时，任一点的各圈时间除以该点总量再降序恰为 $\mathrm{PD}(0,\theta)$。同一公式对任意正强度及任意严格正总时间成立。确实[单点拆开再插回](../plateau/site.md#两个拆点共同给出的分拆)只用闭圈权为强度的二倍，乘点总量后 Dirichlet 比例不变。给这些块独立标色时，其各色质量为 Dirichlet 向量，由产生该分拆的 Gamma 点过程独立分割即得。把这件事分别用在全图和给定红表后的余图，得到 (1)。

因此 $\mathcal A$ 对 $P$ 不变。对于上述第一份 Beta 律的首一正交多项式 $J_r$，有
$$
             P J_r(A_i)=(-1)^r
         \frac{(\theta p)_{\uparrow r}}{(\theta(1-p))_{\uparrow r}}
                                            J_r(A_i).                \tag{2}
$$
这里 $(x)_{\uparrow r}$ 为上升阶乘。由 (1) 对 $A_i^r$ 取最高项，再用自伴性消去低次即可。各点的多项式在其单点空间稠密，不同次数的特征值互异。因此 $\mathcal A$ 内去掉常数后的谱范数为 $p/(1-p)$。其中第一层的符号为负，最高正特征值为第二层。

## 从单圈到整张红表

取任意确定的单圈函数 $g$，假设以下两项有限且和可以按绝对可积的截断取极限，
$$
            S=\sum_\gamma g(T^\gamma),\qquad
            V=\operatorname{Var}S,\qquad D=\mathbb E\sum_\gamma g(T^\gamma)^2 .
$$
对 $\sum_\gamma|g(T^\gamma)|$ 二阶可积的测试自然可用。写 $Y_A=p^{-1}\sum_{\gamma\ {\rm 红}}g(T^\gamma)$，$Y_B$ 同理。令
$$
            F(A)=\mathbb E[Y_A\mid A]-\mathbb E S.
$$
给定未染色的圈后，用红蓝互斥可得
$$
     \operatorname{Var} Y_A=V+(1/p-1)D,\qquad
                    \operatorname{Cov}(Y_A,Y_B)=V-D .
$$
再给定两份总表，条件独立性使协方差不变。于是
$$
      \boxed{\qquad
       V-D=\langle F,P F\rangle,\qquad
       \|F\|_2^2\le V+(1/p-1)D,\qquad
       \langle F,(I-P)F\rangle\le D/p .
       \qquad}                                                       \tag{3}
$$
还有 $\|F(A)-(S-\mathbb E S)\|_2^2\le 4D/p$。确实 $Y_A$ 与 $S$ 的均方差为 $(1/p-1)D$，而
$\mathbb E\operatorname{Var}(Y_A\mid A)=\operatorname{Var}Y_A-\|F\|^2\le D/p$。

若 $\lambda$ 是 $P$ 在 $\mathcal A^\perp$ 上的谱上端，就取
$$
     q=\max\left\{\lambda,\
         \frac{(\theta p)_{\uparrow 2}}{(\theta(1-p))_{\uparrow 2}}\right\}.
$$
在 $q<1$ 时，(3) 给
$$
          \boxed{\qquad V\le
                  \left(1+\frac{q}{p(1-q)}\right)D .\qquad}          \tag{4}
$$
这对有号 $g$ 也成立。只要找到一个固定 $p$ 使 $\lambda$ 在三维所取图上一致小于一，就得到[单圈方差判据](../plateau/variance.md#结论)。

## 多个方向

反过来，取上述平台上任意固定 $p\in(0,1/2)$、任意 $k\ge1$ 和 $\epsilon>0$，沿共同子列的充分大图，$P$ 在 $\mathcal A^\perp$ 的谱投影
$$
                         \mathbf1_{(1-\epsilon,1]}(P)
$$
的秩至少为 $k$。这里先取尺度，再在足够大的有限偶周期图上读出转移，不要求有限图上先有非平凡的特征值一。

选 $k$ 枚非负非零、支撑分离的光滑紧支测试 $v_j$。相应的标量场 $H(v_j)$ 的协方差矩阵严格正定，因为牛顿核平方 $|x|^{-2}$ 的 Fourier 变换为正数乘 $|\xi|^{-1}$。对任意 $\eta>0$，可以同时选 $k$ 份[方差测试](../plateau/variance.md#从局部乘法撤掉密度) $g_j$，使得格点上充分靠后时
$$
    \mathbb E\sum_\gamma g_j(T^\gamma)^2\le\eta,\qquad
       \operatorname{Var}\left(\sum_j t_j S_j\right)\ge c|t|^2
                       \quad(t\in\mathbb R^k)
$$
且 $c>0$ 不随足够小的 $\eta$ 变化。说明第二项的同时性。所引证明的 (4) 是中心化无色和投到原高斯磁场后的**二阶范数**逼近。每个测试分别逼近 $H(v_j)$，用三角不等式后对所有单位向量 $t$ 的误差同时小。再按该文末节将有限组无色和的联合二次矩传回格点，交叉项用同一编号截断和二次尾即可。$g_j$ 在格点均把 $T^\gamma$ 先换为定标占用 $L_{\gamma,R}$。

由 (3)，$k$ 个 $F_j$ 的单位系数组合的二范数平方至少 $c-k\eta$，而 $I-P$ 的二次型至多 $k\eta/p$。取 $\eta$ 充分小，投到 $(1-\epsilon',1]$ 后仍线性无关，其中 $0<\epsilon'<\min(\epsilon,1-p/(1-p))$。因各 $F_j$ 已中心化，按 (2) 这份投影全在 $\mathcal A^\perp$ 中。结论得证。可沿对角列同时令 $p\downarrow0$，但没有给出关于格距的速率。

判据中的空缺在多点函数。虽然 (1) 有精确的仿射均值，改变一个红坐标时其它蓝坐标的均值不改变，它们的相互关联却可以改变。因此不能由逐点均值直接推得整体转移的随机单调。
