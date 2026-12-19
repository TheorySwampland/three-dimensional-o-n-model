# 观测单分量后的块内方差

取任意有限零场铁磁 XY 图，允许取自由态的有限维边缘。观测窗有 $n$ 个点，写 $z=X+iY$、
$$
 G_{ij}=\mathbb E z_i\bar z_j,\qquad b=\|G\|_{\rm HS},\qquad
 e=n^{-1/2}\boldsymbol 1,\qquad V=e^\mathsf T G e .
$$
本页给出在方差一致的弱随机场下，一个磁窗趋于高斯的必要条件。条件只涉及块内波动的两个方差。并未证明这个条件在三维临界模型中不可能成立。

## 观测与结论

令 $P$ 是给定分块上的块内平均正交投影，$Q=I-P$。令 $Z$ 是独立标准实高斯向量，在上述零场样本上观测
$$
 O=\sqrt t\,Y+Z,\qquad t=\tau/b .
$$
给定 $O=o$，在观测窗内乘上
$$
 \exp\left(\sqrt t\,o^\mathsf T Y-\tfrac t2\|Y\|^2\right)
 \propto
 \exp\left(\sqrt t\,o^\mathsf T Y+\tfrac t2\|X\|^2\right).
$$
记
$$
 A(o)=\mathbb E[XX^\mathsf T\mid O=o]-\operatorname{Cov}(Y\mid O=o).
$$
因为 $X$ 仍有反射对称，第一项就是 $X$ 的条件协方差。每个矩阵元 $A_{ij}(o)\ge0$，用[任意有符号同轴背景下的比较](../ising-ii/signed.md)即可。为加上单点项 $tX_i^2/2$，每个 $i$ 接 $L$ 个独立新圆周自旋，每边只加 $\sqrt{2t/L}\,X_i X_j$，积分它们得到 $I_0(\sqrt{2t/L}\,X_i)^L\to e^{tX_i^2/2}$。在有限窗上这些操作也可经过自由局部极限。

**命题。** 对每个 $0<a\le1$，有只依赖 $a$ 的 $\epsilon,c,\tau_0>0$，使得下列条件
$$
 V\ge a b,\qquad \|QG\|_{\rm HS}\le\epsilon b,\qquad
 \frac{n}{\min_C|C|}\left(V^2-\tfrac12\mathbb E|e^\mathsf T z|^4\right)
 \le \epsilon b^2                                                     \tag{1}
$$
推出对所有 $0<\tau\le\tau_0$，
$$
 \boxed{\quad
 \Pr\{\operatorname{tr}(Q A(O))\le-c\tau b\}\ge c .
 \quad}                                                               \tag{2}
$$
最小值取遍分块。把 $O$ 换为标准高斯向量，结论仍成立。特别地，如果沿一列窗口有 $V/b$ 一致离零，而且每个固定精度所需的平均块大小可取到窗口体积的一个固定正比例，则单一磁窗的归一四阶亏损趋零会强制出现 (2)。这里块大小条件指存在满足第二式的分块，最小块也有此比例。

负迹具体是块内点对上的差方差之和
$$
 \operatorname{tr}(QA)
 =\sum_C\frac1{|C|}\sum_{i<j\in C}
 \left[\operatorname{Var}(X_i-X_j\mid O)-
       \operatorname{Var}(Y_i-Y_j\mid O)\right].
$$
所以逐点同轴比较仍允许所需的负号。下面的证明在所有图上一致，不交换小场导数和无穷体积极限。

## 零场张量

对称矩阵 $U,W$ 取
$$
 H(U,W)=\mathbb E[(z^\mathsf T U z)\overline{(z^\mathsf T W z)}],
 \quad J(U,W)=\operatorname{tr}(UGWG)-\tfrac12 H(U,W),\quad E=ee^\mathsf T .
$$
由[四点核](../embedding/gram.md)，$J$ 的四个坐标逐项非负，且
$$
 H(I,E)\le\|Ge\|^2,\quad H(I,I)\le b^2,\quad
 H(P,P)\le2b^2,\quad 0\le J(P,E)\le \epsilon b^2 .
$$
最后一步用 $P_{ij}\le n E_{ij}/\min_C|C|$ 和 (1)。于是
$$
 H(Q,E)\le-\|Ge\|^2+2\|QGe\|^2+2\epsilon b^2
 \le(-a^2+2\epsilon^2+2\epsilon)b^2 .                                \tag{3}
$$
令 $\Delta=X^\mathsf T Q X-Y^\mathsf T QY=\operatorname{Re}(z^\mathsf T Q z)$。由旋转对称性和上式，
$$
 \mathbb E\Delta=0,\qquad \|\Delta\|_2\le C b,\qquad
 \mathbb E[\Delta(e^\mathsf T Y)^2]=-H(Q,E)/4 .                      \tag{4}
$$
其中 $L^2$ 界只需 $I,P$ 分开估计。由[同分量 Wick 上界](../loop/overlap.md)有 $\mathbb E(e^\mathsf T Y)^8\le C b^4$。取 $\varphi(o)=\exp(-(e^\mathsf T o)^2/2)$，积分独立噪声得
$$
 \begin{aligned}
 \mathbb E[\varphi(O)\Delta]
 &=2^{-1/2}\mathbb E[e^{-t(e^\mathsf T Y)^2/4}\Delta]\\
 &=2^{-1/2}t H(Q,E)/16+O(t^2 b^3).
 \end{aligned}                                                       \tag{5}
$$

## 观测密度和条件均值

用 $\gamma$ 表示标准高斯测度，
$$
 L_o(Y)=e^{\sqrt t\,o^\mathsf T Y-t\|Y\|^2/2},\quad
 p(o)=\mathbb E L_o(Y),\quad N(o)=\mathbb E[Y L_o(Y)],\quad
 D(o)=\mathbb E[\Delta L_o(Y)] .
$$
$p\,d\gamma$ 是 $O$ 的分布。以下界在 $\tau$ 充分小时成立，常数绝对，
$$
 \|p-1\|_{L^2(\gamma)}\le C\tau,\qquad
 \|D\|_{L^2(\gamma)}\le C\tau b,\qquad
 \int\|QN\|^2d\gamma\le\tfrac t4\|QG\|_{\rm HS}^2+C\tau^3 b .          \tag{6}
$$

取独立自旋副本，$U=Y^\mathsf T Y'$。有 $\mathbb E e^{c|U|/b}\le C$。事实上将 $U^{2k}$ 展开，每项是同分量偶关联的平方，由 Wick 上界逐项压在协方差 $G/2$ 的高斯副本同阶矩之下。后者的矩母函数为 $\det(I-s^2 G^2/4)^{-1/2}$，$|s|\le1/b$ 时有绝对上界。这里用的同分量上界也可由[带标签的复形式](../loop/overlap.md#极点以内)展开 $Y=(z-\bar z)/(2i)$ 得到，平衡项的系数全正。

对 $o$ 作高斯积分，$\int L_o(Y)L_o(Y')d\gamma=e^{tU}$。故 $\|p-1\|_2^2=\mathbb E(e^{tU}-1-tU)=O(\tau^2)$。同理
$$
 \|D\|_2^2=\mathbb E[\Delta\Delta'(e^{tU}-1-tU)]\le C b^2\tau^2 ,
$$
常数项用均值零，一阶用反射，余项用 Cauchy 和 (4)。再将 $N$ 正交投影到 $o$ 的一次多项式，投影为 $\sqrt t\,Go/2$。余项的平方范数为
$$
 \int\|N\|^2d\gamma-t b^2/4
 =\mathbb E[U(e^{tU}-1-tU-(tU)^2/2)]\le C\tau^3 b ,
$$
因 $U$ 对称且 $\mathbb E U^2=b^2/4$。对余项用 $Q$ 收缩，得到 (6)。

## 负迹的概率

在 $S=\{|p-1|\le1/2\}$ 上有
$$
 p\operatorname{tr}(QA)=D+\frac{\|QN\|^2}{p}.
$$
由 (6)，$\gamma(S^c)\le C\tau^2$，$\int_{S^c}|D|d\gamma\le C\tau^2 b$。在 (5) 右侧使用 (3)，再用 (6)，得到
$$
 \int_S \varphi\, p\operatorname{tr}(QA)\,d\gamma
 \le-\frac{a^2}{16\sqrt2}\tau b+C(\epsilon+\tau)\tau b .
$$
先选 $\epsilon$ 再选 $\tau_0$，使右侧至多 $-c_a\tau b$。负部满足 $p(\operatorname{tr}(QA))_-\le |D|$。用 (6) 的二次矩界和 Cauchy，在迹低于 $-c_a\tau b/2$ 的部分才能产生足够的负贡献，其 $\gamma$ 测度至少为正的 $a$ 依赖常数。在 $S$ 上 $p\ge1/2$，故 $p\,d\gamma$ 亦然，证得 (2)。

未决的是能否在临界窗口内从空间结构排除这个负迹。单凭有符号纵横比较不能将其提升为矩阵序。[两点强耦合](../embedding/gram.md#局部读数与尺度)已有有符号四点核反例。
