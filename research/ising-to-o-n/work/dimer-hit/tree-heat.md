# 树上任意两源的有符号径向比较

固定整数 $N=2\alpha\ge2$。有限树上的中心高斯场 $X_i\in\mathbb R^N$ 各列独立，单列精度矩阵正定且非对角元非正，树外的非对角元为零。以任意多个标记 $|X_i|^2/2$ 的乘积重权并归一化，允许重复，记期望为 $\mathbb E_S$。取任意非负权 $u,v$ 和任意实权 $w$，记 $X_u=\sum u_i X_i$ 等。则
$$
 \boxed{\qquad
     \operatorname{Cov}_S(X_u\cdot X_v,|X_w|^2)
       \le\frac{2}{N}\mathbb E_S(X_u\cdot X_w)\,
                          \mathbb E_S(X_v\cdot X_w).
 \qquad}                                                             \tag{1}
$$
这去掉[路径压缩](compress.md)中两个源相邻的限制，也包含 $N=2$。本页的证明独立于加权星图的多项式检验。关键是实场迹协方差的方向导数，沿公共高斯热流从中减去一个横向与纵向差的平方。演化后的交叉项完全抵消。

取 $u=e_p,\ v=e_q$ 即可。用 $A$ 表示在标记行上取出的未重权协方差，取 $U_i=\operatorname{Cov}(X_i^1,X_p^1)$ 及 $V_i=\operatorname{Cov}(X_i^1,X_q^1)$，下标 $i$ 遍历各枚标记。由[混合二次型公式](leaf.md#对两键下界的含义)，只需证明
$$
       Q_A(U,V)\succeq0,\qquad
 Q_A(U,V)=\frac{M U V^{\mathsf T}M+M V U^{\mathsf T}M}{2\alpha}
                -\partial_{(UV^{\mathsf T}+VU^{\mathsf T})/2} M,
       \qquad M=\nabla\log\operatorname{per}_\alpha A .               \tag{2}
$$
此处按有向元求导再取对称值，测试列 $W$ 可任意变号。取 $W_i=\operatorname{Cov}(X_i^1,X_w^1)$ 时，(1) 右边减左边等于 $4W^{\mathsf T}Q_A(U,V)W$。先设所有树边都严格有作用，最后由连续性包括零边。按[树的归一化](compress.md#树的归一化)，从 $p$ 起根，逐点乘以正常数，使根的方差为一、每条边都只加独立的球对称高斯增量。此时 $U=\mathbf1$。正对角合同不改变所求半正定性，两列各自额外乘的正常数也不影响符号。

## 一组随公共方差演化的量

给 $n$ 个标记行取协方差 $A(t)=A_0+t\mathbf1\mathbf1^{\mathsf T}$，$t\ge0$。其中 $A_0$ 是有正独立叶方差的[层次树协方差](flow.md#直和与树)。取
$$
 \Lambda(Y,t)=\log\mathbb E\prod_{i=1}^n\frac{|X_i+Y_i|^2}{2}
$$
其中未重权高斯 $X$ 使用 $A(t)$。在 $Y_i=y$ 处记 $z=|y|^2/2$，$\Lambda=\log F(z,t)$，$f=\partial_z\log F$。各行的 $Y_i$ 在求导前保持独立。对任意实列 $W$，用 $\nabla_W$ 表示加上位移 $Y_i\mapsto Y_i+W_i v$ 后在 $v=0$ 的梯度。$\nabla=\nabla_{\mathbf1}$ 即对共同位移 $y$ 的梯度。取 $r=|y|,\ e=y/r$。由旋转不变性，定义
$$
  \nabla_W\Lambda=y\,g_W,\qquad
  \nabla_a\nabla_W\Lambda=
        R_{aW}(I-ee^{\mathsf T})+L_{aW}ee^{\mathsf T}.
$$
这些标量只依赖于 $z,t$ 及所标方向，$z=0$ 时均取连续延拓。以下撇表示 $\partial_z$，点表示 $\partial_t$。特别地，
$$
 G=g_W,\qquad R_{\mathbf1 W}=G,\qquad
       \ell=L_{\mathbf1 W}=G+2z G',\qquad c=-G' .
$$

固定一列 $a_0$，令 $a=a_0+t\mathbf1$。树的应用中它是各标记行对指定点 $q$ 的协方差列。置
$$
 \begin{gathered}
 k=1+g_a,\qquad h=-k',\qquad p_\parallel=k+2zk',\\
 d=N-1,\qquad b[W]=\frac{R_{aW}-L_{aW}}{2z},\qquad b[\mathbf1]=h,\\
 T[W]=\tfrac12\operatorname{tr}\nabla_W^2\Lambda,\quad
 K[W]=-T[W]',\quad
 D[W]=-\frac1r\, e\cdot\nabla_a
                   \big(\tfrac12\operatorname{tr}\nabla_W^2\Lambda\big).
 \end{gathered}                                                       \tag{3}
$$
$D$ 对应[弱边公式 (1)](leaf.md#一条边的一阶作用)的 $K_{-z,a}$，$K$ 对应 $K_{-z,\mathbf1}$。为核对，按高斯协方差微分，
$$
     T[W]=\partial_{W W^{\mathsf T}}\log F-zG^2,\qquad
     D[W]=L_{aW}G-\partial_{W W^{\mathsf T}}g_a .
$$
第二式须先在全部位移变量上求导，利用
$\tfrac12|\nabla_W\Lambda|^2$ 的导数。所有除法在 $z=0$ 都无奇点，因为对数配分的任意固定位移导数是实解析的，并有上述正交变换对称性。$D[X,W]$ 表示二次型 $D$ 的对称极化。

树上已有
$$
                           K[W]\ge0 .                                 \tag{4}
$$
具体地，由[谱分式](leaf.md#虚场下的等价读法)，在 $F$ 的根 $-r_j$ 各自简单时，
$$
    K[W]=\sum_j\frac{(\alpha+1)r_j+(\alpha-1)z}{(r_j+z)^3}
                      b_j[W]^2+
                  \sum_j\frac{E_j[W]}{(r_j+z)^2}.
$$
此处带下标的 $b_j$ 是谱线性型，区别于 (3) 中无下标的 $b$。该分式原在首根前的虚场处写出，作为有理恒等式可在整个实场 $z\ge0$ 使用。由[谱余项的全部前缀比较](flow.md#前缀保持)和分部求和得 (4)。重根由连续性处理。

另外当 $a$ 为上述树的协方差列时，
$$
                             k>0,\qquad p_\parallel\ge0.              \tag{5}
$$
给整组树从共同确定值 $y$ 开始加独立增量，设指定点的值为 $Z_q$。由高斯分部，
$\mathbb E_{S,y}Z_q=y+\nabla_a\Lambda=y k$，其中期望已按标记重权。因此 $k$ 和 $p_\parallel$ 分别是该均值对起始点的横向与纵向导数。由[沿路径逐次条件化](compress.md#树的归一化)，$r k$ 是 $r$ 的非负不减函数，故 $p_\parallel\ge0$。又 $g_a\ge0$，因为共同正实位移的配分及沿非负 $a$ 的一阶导数可按非负高斯配对展开，故 $k\ge1$。若根节点就是 $q$，把它也当作给定起始点后的第一点；零方差增量按连续性理解。

## 热方程

令
$$
  \mathcal L=z\partial_z^2+(\alpha+2z f)\partial_z,\qquad
                    \mathcal L_1=\mathcal L+\partial_z+f.
$$
则
$$
 \begin{aligned}
      \dot k&=\mathcal L_1 k,\\
      \dot b[W]&=\mathcal L_1 b[W]+b[W]'+f b[W]+p_\parallel c+hG,\\
      \dot D[W]&=\mathcal L_1 D[W]+2\ell\,D[\mathbf1,W]
                            +p_\parallel K[W]+2d z\, b[W]c .
 \end{aligned}                                                       \tag{6}
$$
以下在不致混淆处省略 $[W]$。

**证明 (6)。** 加入公共高斯给出
$$
       \dot\Lambda=\tfrac12\Delta\Lambda+
                              \tfrac12|\nabla\Lambda|^2,\qquad
       \mathcal H=\tfrac12\Delta+\nabla\Lambda\cdot\nabla ,
$$
其中 Laplace 算子取共同位移。$\mathcal H$ 在径向标量上就是 $\mathcal L$，作用于 $y u(z)$ 得到 $y\mathcal L_1 u$。对 $\nabla_a\Lambda$ 微分时，因 $\dot a=\mathbf1$ 还多出 $\nabla\Lambda$。故 $g_a$ 的导数为 $\mathcal L_1 g_a+f$，得到第一式。

对 $\nabla_a\nabla_W\Lambda$，除了 $\mathcal H$ 自身，右边还有
$(I+\nabla_a\nabla\Lambda)(\nabla\nabla_W\Lambda)$。第一个矩阵的纵横特征值为 $p_\parallel,k$，第二个为 $\ell,G$。取 $L=L_{aW}$ 和 $R=R_{aW}$。由
$\tfrac12\Delta(ee^{\mathsf T})=(I-Nee^{\mathsf T})/(2z)$，得
$$
          \dot L=\mathcal L L+d b+p_\parallel\ell,\qquad
          \dot R=\mathcal L R-b+kG .
$$
相减，用 $R-L=2zb$、$kG-p_\parallel\ell=2z(hG+p_\parallel c)$，得到 (6) 第二式。

对 $T$ 的方程为
$$
            \dot T=\mathcal H T+
                        \tfrac12\|\nabla\nabla_W\Lambda\|_{\rm HS}^2 ,
$$
此处尚未把各行位移限制为相同。经 $\nabla_a$ 微分再作限制，$\nabla_a T=-y D$，来自 $\dot a$ 及 $\mathcal H$ 漂移系数的额外项合计为
$(I+\nabla_a\nabla\Lambda)\nabla T=-y p_\parallel K$。最后一项的梯度沿 $y$，其沿 $e$ 的读数除以 $r$ 为
$$
                             \ell L' - d G b .
$$
事实上纵向元素 $e^{\mathsf T}(\nabla\nabla_W\Lambda)e$ 再沿 $a,e$ 微分，交换偏导后是 $\partial_r L=r L'$。对任一单位 $v\perp e$，横向元素 $v^{\mathsf T}(\nabla\nabla_W\Lambda)v$ 作同样微分，是 $e^{\mathsf T}(\nabla_a\nabla_W\Lambda)v$ 沿共同位移 $v$ 的导数，等于 $(L-R)/r=-r b$。同一计算给出
$$
                 2 D[\mathbf1,W]=-L'+d b .
$$
因此 $\dot D$ 方程中的最后贡献为
$-\ell L'+d G b=2\ell D[\mathbf1,W]+d(G-\ell)b$，得 (6)。

## 平方修正

在 (6) 中，$b[W]c$ 无先验符号。置
$$
             J[W]=\frac{z\,b[W]^2}{k},\qquad
                     H[W]=D[W]-d J[W].
$$
直接计算得
$$
 \boxed{\quad
   \dot H[W]=\mathcal L_1 H[W]+2\ell\,H[\mathbf1,W]
           +p_\parallel K[W]
           +\frac d k\left[
            \left(\alpha+\tfrac12\right)b^2+
             2\left(z(b'-b k'/k)+\tfrac b2\right)^2\right].
 \quad}                                                             \tag{7}
$$
确实，令 $\eta=b'-b k'/k$。二次比值 $b^2/k$ 的二阶链式项为 $2\eta^2/k$。利用 (6) 前两式，
$$
 \begin{aligned}
  (\partial_t-\mathcal L_1)J
    &=\frac{2zb}{k}\big(b'+fb+p_\parallel c+hG\big)
               -\frac{2z^2}{k}\eta^2
               -(\alpha+1+2zf)\frac{b^2}k-2z(b^2/k)',\\
  (\partial_t-\mathcal L_1)J-2\ell J[\mathbf1,W]
    &=2z b c-\frac{(\alpha+1)b^2+2z b\eta+2z^2\eta^2}{k}.
 \end{aligned}
$$
第二行用了 $J[\mathbf1,W]=zbh/k$，以及
$p_\parallel c+h(G-\ell)=(p_\parallel+2zh)c=kc$。这正好消去了 (6) 中 $b c$ 的全部贡献。最后配方即得 (7)。

## 保持半正定

若起始时 $H(z,0)\succeq0$ 对所有 $z\ge0$ 成立，且流中有 (4)、(5)，则 $H(z,t)\succeq0$ 对所有 $z,t\ge0$ 成立。这里只要在任意固定有限时间区间工作。由 (4)、(5)，(7) 末两项合成正半定二次型。中间项 $2\ell H[\mathbf1,W]$ 是一个线性型乘另一个线性型，当 $H\succeq0$ 且 $H[W]=0$ 时必为零。

具体地，$f$ 以及 $W\mapsto\ell$ 的范数在该时间区间及全部 $z\ge0$ 上有界，且 $H$ 在 $z\to\infty$ 时一致趋零。因为 $F$ 是首一多项式，在实场半轴严格正，各次位移导数使其关于 $y$ 的总次数至少相应降低，各项系数对时间连续。由此在 $r\to\infty$，$\Lambda$ 的第 $j\ge1$ 阶位移导数为 $O(r^{-j})$，再用 $k\ge1$ 即可。取
$$
                     H_\epsilon=H+\epsilon e^{C t} I.
$$
若 $C>\sup f+2\|\mathbf1\|\sup\|\ell\|$，则将等式 (7) 左边及前两项中的 $H$ 换成 $H_\epsilon$ 后，右侧源项严格正定。若首次失去严格正定，考察零方向 $W$，保持该方向不变。该点时间导数非正，$H_\epsilon[\mathbf1,W]=0$。空间若在 $z>0$，一阶导数为零、二阶导数非负。若在 $z=0$，二阶项系数为零，一阶项的系数 $\alpha+1$ 严格正，右导数非负。两种情况下 (7) 均迫使时间导数严格正，矛盾。无穷处的一致界保证每个固定 $\epsilon>0$ 的首次接触可在有界区间内考察。令 $\epsilon\downarrow0$ 即得所言。

## 从树叶到根

为每一枚标记附加方差 $\epsilon_i>0$ 的独立叶增量，把标记移至该叶，最后送 $\epsilon_i\downarrow0$。指定点 $q$ 仍为原顶点。在树中从叶子向根合并。每个节点先将子节点对应的标记行、附加的独立叶点作独立直和，然后加入本节点与父节点之间的增量方差。到根节点时加入方差一。该过程正产生整个标记行的协方差 $A$。

对从 $q$ 到根的各步，同时记录这些行与 $q$ 的协方差列 $a$，只保留迄今已加入的增量。进入 $q$ 时，尚未加入 $q$ 至父节点的公共增量，故 $a=0$，此时 $D=b=H=0$。每次在路径上增加公共方差时，$a$ 都正好增加 $t\mathbf1$，(7) 和半正定保持适用。遇到新的独立块时，$a$ 按零延拓。对数配分是各块对数配分之和，所以 $D$ 和 $b$ 只读原有含 $q$ 的块，$k$ 也不变。因此直和时 $H\succeq0$ 同样保持。于是对最后的整棵树和全部 $z\ge0$，
$$
                D[W]\ \ge\ (N-1)\,\frac{z\,b[W]^2}{k}\ \ge0 .        \tag{8}
$$
在 $z=0$，由[零处公式 (3)](leaf.md#零处的一个后果)，
$\alpha D[W]=\mathbf1^{\mathsf T}Q_A(W)\,a=Q_A(\mathbf1,a)[W]$。在末步 $a=V$，即得 (2)。移去附加的独立叶增量只需高斯多项式矩的连续性。最后对 $p,q$ 作非负线性组合，得到 (1)。

此处 (8) 在正实场半轴成立。若改为虚场，方程中的二阶空间项系数 $z$ 会变负，不能沿用最大值原理。对含回路的精度矩阵，也尚未将演化分解成这里需要的独立直和及公共增量。
