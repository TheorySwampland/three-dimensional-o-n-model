# 实场迹导数的弱边拼接

固定整数 $N=2\alpha\ge2$。本文把[树上热方程](tree-heat.md)推广到一类含环图上的交替构造。与[谱前缀的块比较](block-flow.md)相比，弱边在**精度矩阵**上添加，可任意稀疏、可有任意相对量级，不要求各块根分离。

本页的实场矩阵条件若在全部归一化图成立，会由[小根旁接的零处公式](leaf.md#零处的一个后果)及连续性推出普遍混合比较。因此在 $N=2$ 不能不加限制地推广到全部图，见[有限环反例](cubic/xy-cycle.md)。

## 严格条件

取有限正定协方差 $A$，精度矩阵 $B=A^{-1}$ 非对角元非正、$B\mathbf1\ge0$。本页每行都有一个平方标记。用 [式 (3)](tree-heat.md#一组随公共方差演化的量) 中的 $T,K,D,b,k$，共同实位移为 $y=r e,\ z=r^2/2\ge0$。取 $a_i=A e_i$，下文按下标 $i$ 指定方向 $a=a_i$。记
$$
       H_i[W]=D_i[W]-(N-1)\frac{z\,b_i[W]^2}{k_i}.
$$
这里的 $b_i$ 只表示 $a=a_i$ 时的横纵差，和谱线性型无关。取未重权高斯的外场 $r(B\mathbf1)_j e$，按标记重权后取各点沿 $e$ 分量的协方差矩阵 $\chi^\parallel$ 及一个垂直分量的协方差矩阵 $\chi^\perp$。高斯配方给
$$
 \chi^\parallel_{ij}=A_{ij}+L_{a_i a_j},\qquad
 \chi^\perp_{ij}=A_{ij}+R_{a_i a_j}.
$$

称一块满足严格条件，若它的正边图连通，且对所有 $z\ge0$ 有
$$
  H_i\succ0\quad(\text{每个 } i),\qquad
     \chi^\parallel_{ij}>0,\quad \chi^\perp_{ij}>0
                                 \quad(\text{每对 } i,j).             \tag{1}
$$
$H_i$ 为矩阵正定，后两项只要求逐项。此条件蕴含 $K\succ0$，因为对 $u=B\mathbf1$ 有
$K=\sum_i u_i D_i$，且 $u\ge0$ 不恒零。特别在 $z=0$ 有 $Q_A(\mathbf1,A v)\succeq0$ 对每个 $v\ge0$，见[树上两源比较](tree-heat.md#从树叶到根)。第一方向为本页固定的共同位移，未要求它可以换成任意另一方向。

以下两种操作保持严格条件。

1. 在已满足 (1) 的一块上增加任意公共方差 $t\ge0$，即 $A\mapsto A+t\mathbf1\mathbf1^{\mathsf T}$。
2. 将任意多个满足 (1) 的块独立直和，在精度矩阵的不同块之间加任意充分小的非负耦合。也允许每块内部同时作充分小的扰动。要求合并后精度仍满足上述条件，正边图连通。小量只依赖合并前的各块。对跨块边的正下界无要求。

任一单点正方差标记就是初始块。故可从任意小的稀疏边开始，交替施行这两步有限多次。此处尚不能把第二条的充分小条件取消。

## 第一条及单点

沿公共高斯流，$K=-T'$ 由[热方程的证明](tree-heat.md#热方程)中 $T$ 的方程微分得到
$$
     \dot K[W]=\mathcal L_1 K[W]+(f+2zf')K[W]
                 +2\ell\,K[\mathbf1,W]+2(N-1)z(G')^2 .             \tag{2}
$$
这里 $G=g_W,\ \ell=G+2zG'$。确实 $2 K[\mathbf1,W]=-\ell'-(N-1)G'$。各点的 $k_i,p_i=k_i+2zk_i'$ 满足 $k_i>0,\ p_i\ge0$。前者由正实位移的配对展开，后者可由
$$
     \dot p_i=\mathcal L p_i+(f+2z f')p_i+(N-1)(-k_i')
$$
及 $-k_i'\ge0$ 得到。这里的初值为
$p_i=\sum_j\chi^\parallel_{ij}u_j>0$。而 $k_i=1+g_{a_i}$，$g_{a_i}$ 的各简单实极点留数非负，由[根的梯度](../infrared/wave-root.md#根处公式)可知，重根时取极限。故 $-k_i'\ge0$。

由同样的 Hessian 演化及 $\dot a_i=\mathbf1$，物理协方差满足
$$
 \begin{aligned}
  \dot\chi^\parallel_{ij}
     &=\mathcal L\chi^\parallel_{ij}
       +\frac{N-1}{2z}(\chi^\perp_{ij}-\chi^\parallel_{ij})+p_i p_j,\\
  \dot\chi^\perp_{ij}
     &=\mathcal L\chi^\perp_{ij}
       +\frac1{2z}(\chi^\parallel_{ij}-\chi^\perp_{ij})+k_i k_j .
 \end{aligned}                                                       \tag{3}
$$
例如纵向的最后乘积展开为
$1+L_{a_i,\mathbf1}+L_{\mathbf1,a_j}+L_{a_i,\mathbf1}L_{\mathbf1,a_j}$，分别来自协方差本身、两列的导数以及对数热方程的二次项。在 $z>0$ 内两式相互作用系数非负。若共同最小值在 $z=0$，因两个分量在那里相同，记它们的右导数为 $l,s$，均非负。则两式中空间项连同差商的极限都为 $(l+(N-1)s)/2$。故可沿用首次接触论证。初始协方差两分量都有正下界，因为在无穷处趋于 $A_{ij}>0$。两式中的源项非负，故保持严格正性。

对 (2) 及[平方修正方程 (7)](tree-heat.md#平方修正) 使用同一矩阵最大值原理即可保持 $K,H_i$ 半正定。为保留**严格**正定，用下节给出的统一正下界，取
$$
      \beta=\begin{cases}2,&\alpha>1,\\3,&\alpha=1.\end{cases}
$$
把 $\delta e^{-C t}(1+z)^{-\beta} I$ 从相应二次型中减去。起始 $\delta>0$ 可足够小，$C$ 在任一有限时间区间可取得足够大，使减去后方程的源项仍正半定。确实线性项系数有界，且
$\mathcal L_1((1+z)^{-\beta})/(1+z)^{-\beta}$ 有界，用的是 $f=O((1+z)^{-1})$。先对 (2) 使用，再在 (7) 中保留原先的非负 $p_i K$。减后再加任意小的上升公共指数作首次接触，最后只把后一小项送至零，即得严格正性。

## 一致的无穷端

对连通的任一上述图，令 $a=a_i$。在 $z\to\infty$ 时有以下正定极限，
$$
 \begin{array}{c|cc}
   & z^\beta K & z^\beta H_i\\ \hline
  \alpha>1 &(\alpha-1)I &(\alpha-1)\operatorname{diag}(a)\\
  \alpha=1 &2A &\operatorname{diag}(a)A+A\operatorname{diag}(a)
                                                -aa^{\mathsf T}.
 \end{array}                                                         \tag{4}
$$
第二行末项与 $B$ 作合同，变成
$B\operatorname{diag}(a)+\operatorname{diag}(a)B-e_i e_i^{\mathsf T}$。
其非对角元非正，正边仍连通，行和为 $\operatorname{diag}(a) B\mathbf1\ge0$，至少一项严格正，故正定。

为核对 (4)，先把各位移写成独立的 $Y_j$，置 $z_j=|Y_j|^2/2$。按高斯配对次数，
$$
  \Lambda=\sum_j\log z_j+
        \alpha\sum_j A_{jj}/z_j+\sum_{j<l}
                   A_{jl}\frac{Y_j\cdot Y_l}{z_j z_l}+O(z^{-2}).
$$
余项指在 $Y_j/\sqrt{2z}$ 都靠近同一单位向量时成立，按这些归一化变量求固定次导数也成立。首项给 $T[W]$ 的主项
$(\alpha-1)\sum_j W_j^2/z_j$，在 $\alpha=1$ 恰好为零。此时 $Y_j/z_j$ 的各分量都是调和函数，Jacobi 矩阵为正交反射除以 $z_j$。故在同向的各 $Y_j$ 上，随后两项合起来给
$$
       T[W]=\sum_{j,l}\frac{A_{jl}W_jW_l}{z_j z_l}+O(z^{-3})
                                             \qquad(\alpha=1).
$$
分别沿共同及沿 $a$ 的纵向求导，再用
$b_i[W]=(a^{\mathsf T}W)z^{-2}+O(z^{-3})$，得到 (4)。这些展开系数关于 $A$ 解析，直接由配分多项式除去最高项后展开可见。

对单点 $A=(s)$，置 $a=s,\ \lambda=\alpha s$。有
$$
 K=\frac{(\alpha+1)\lambda+(\alpha-1)z}{(\lambda+z)^3},\quad
 H_1=s K-\frac{(2\alpha-1)z s^2}{(\lambda+z)^3(\lambda+z+s)}.
$$
因 $(\alpha+1)\alpha>2\alpha-1$，后式严格正。单点两个协方差也是严格正的普通方差。故初始块满足 (1)。

## 沿简单块路径的系数

现在证明第二条。令 $J_{ab}=-B_{ab}\ge0$ 为不同块之间的边，精度内部项先固定。用物理读数 $w$ 代替位移列，即 $W=A w$，并记
$$
     \mathcal D_i[w]=D_i[A w],\qquad
       \mathcal B_i[w]=b_i[A w],\qquad
       \mathcal S_i[w]=H_i[A w].
$$
对外场 $h_j=r(B\mathbf1)_j e$ 取重权期望后，令 $\partial_{i,e}$ 表示外场第 $i$ 行沿 $e$ 的导数，则
$$
     \mathcal D_i[w]=-\frac1{2r}\partial_{i,e}
                             \operatorname{tr}\operatorname{Cov}_h(X_w).
                                                                         \tag{5}
$$
$\mathcal B_i$ 是 $i,w$ 间物理横向与纵向协方差之差除以 $2z$。两式均由完成平方得到。因而对不同块的边作幂级数时，$\mathcal D_i$ 的矩阵元 $j,l$ 仅含把 $i,j,l$ 所属各块相连的项，$\mathcal B_i$ 的第 $j$ 项仅含连接 $i,j$ 两块的项。确实只须保留该单项式所见的边。若块图不连通，物理对数配分按分量相加。外场 $h$ 虽然也含 $J$，每条边对 $h$ 的改变只在其两个端点，故这个论证仍成立。$k_i$ 只见到 $i$ 的分量，因 $r k_i$ 就是该点的纵向均值。所以 $\mathcal S_i$ 的矩阵元仍有同一连通支撑。

以 $i$ 所在块为起块 $C_0$。固定一条简单块路径
$$
     C_0,C_1,\ldots,C_m,\qquad m\ge1,
$$
每步固定一条实际边 $b_{j-1}a_j$，其中 $b_{j-1}\in C_{j-1},\ a_j\in C_j$。以 $[\gamma]$ 表示取这些边各一次的系数，零次方处的独立块读数带上标 $0$。若 $w$ 只在末块非零，则
$$
     [\gamma]\mathcal S_i[w]=[\gamma]\mathcal D_i[w]
       =(\chi^\parallel_{i b_0})^0
           \left(\prod_{j=1}^{m-1}(\chi^\parallel_{a_j b_j})^0\right)
                                \mathcal D_{a_m}^{0}[w] .             \tag{6}
$$
第一个等号因为 $\mathcal B_i[w]^2$ 要两份跨路径，不可能只用各边一次。第二个等号先看对数配分按边求导时，来自 $h$ 变化的单点插入均不贡献。每条路径边都是桥，只要没有用到它的两点相互作用，则式 (5) 中两组外场导数所在的不同侧依然独立。

余下只在固定外场处对两点作用求导。和[简单路径公式](path-flow.md#简单路径的精确系数)一样，沿路径两端取各自均值，内部每块取其两个接入点间的协方差。可以直接在各边平方为零的商环中，按每个内部块的二次矩等于协方差加均值乘积分解，取对数只保留未断开的项。再对起始点作纵向导数，向量始终沿 $e$ 传输，至末端给纵向均值。对末块作 $w$ 的两次物理导数并取迹，交换微分后就是 (5)。这证明 (6)。同一计算对两端各作一次纵向或横向微分，则得到相应 $\chi_{ij}$ 的简单块路径系数，是各块该分量协方差的乘积。

## 一致余项及正性

以下所有估计对 $0\le z<\infty$ 一致。事实上
$$
       (1+z)^\beta\mathcal D_i,\quad
       (1+z)^\beta\mathcal S_i,\quad
       \chi^\parallel,\quad \chi^\perp
$$
在独立块点附近对精度矩阵元都有共同的复解析邻域和统一界。有限 $z$ 用完成平方后的配分多项式、非零分母及紧性即可，$z=\infty$ 则用 (4) 的解析展开。这也允许各内部块先作统一充分小的扰动，即使单个扰动块的精度行和暂时有负值。原块的 $\chi^\parallel,\chi^\perp$ 各元及归一后的 $\mathcal S_i$ 在紧化半轴上有严格正下界，所以扰动后仍保留。这些界及 (6) 给简单路径项的严格正下界。

对每个块 $C$，取从起块至 $C$ 的简单块路径边权之积的最大值 $W_C$，起块取一。正边图连通，故各 $W_C>0$。令 $\epsilon=\max J_{ab}$，只取跨块边。和[任意弱桥](path-flow.md#允许任意弱桥)中的估计相同，对某些与各跨块边量级无关的 $c_0,c_1>0$，
$$
 \begin{aligned}
  (1+z)^\beta(\mathcal S_i)_{CC}
        &\succeq (c_0-c_1\epsilon)\, W_C I_C,\\
  (1+z)^\beta\|(\mathcal S_i)_{CE}\|_{\rm op}
        &\le c_1\sqrt{\epsilon W_C W_E}\qquad(C\ne E).
 \end{aligned}
$$
首行用 (6)，其余连接两块的单项式至少多一个因子。第二行中连通支撑含起块及 $C,E$，在其中选出连接三者的极小子树。子树权的平方是三对路径权的乘积，第三对 $C,E$ 互异，故多出 $\epsilon$。若起块就是 $C,E$ 中之一，同样计算，空路权取一。余项统一可和来自刚才的公共解析邻域，取出的路径及子树边数都有固定上界。

将每块以 $\sqrt{W_C}$ 作归一，得到 $\mathcal S_i\succ0$，即 $H_i\succ0$。两分量的 $\chi$ 由简单路径主项为正及同一余项界给出逐项严格正。这证明第二条。

在此图族内，(1) 对实际精度行和方向的任意实场强度都成立。若只问零场下两个独立的非负窗口，把第一窗口作正对角合同归一后须重新核对图族条件，尤其不能把本页的小量视为对所有退化窗口一致。
