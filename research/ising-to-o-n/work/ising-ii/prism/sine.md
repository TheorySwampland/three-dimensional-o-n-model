# 双角递推的有向差与径向负方向

在三维最近邻零场 XY 模型上，固定 $\beta>0$ 且 $m_*=0$，允许 $\beta=\beta_{\rm ord}$。令 $\pi$ 是[平移不变纯态](../../continuity/state.md)，$\eta$ 是任意 Gibbs 态。固定根 $o$。以下由[正弦递推](../chirality.md#一个只含正边权的算子判据)得到一个二次型检验。它只需要看一个固定的、不依赖未知态的径向函数及其截断。

## 检验

采用[双角表示](replica.md)，给定随机律 $\nu$ 后，两个角场 $a,b$ 条件独立同律，$a-b\sim\pi,\ a+b\sim\eta$ 且这两份原自旋场独立。这里的实 Hilbert 内积为
$$
       [F,H]=2\mathbb E[\nu(F)\nu(H)]=2\mathbb E[F(a)H(b)] .
$$
可在半正定形式上直接计算，不需要令单点乘法作用在其零空间商上。写
$$
 u_j(a)=\sin(a_o-a_j),\qquad c_{jk}(a)=\cos(a_j-a_k).
$$
对有限支撑实系数 $w$，置 $v_j=w_j u_j$，
$$
 {\cal Q}(w)=\sum_j[v_j,v_j]
       +2\beta\sum_{j,k:\,k\sim j}
        \big([c_{jk}v_j,c_{jk}v_j]-[c_{jk}v_j,v_k]\big).             \tag{1}
$$
末和计两个方向。只用有限窗的原两态便能读出所有内积。

**命题。** 存在只依赖于 $\beta$ 的 $A\ge1$ 和 $p_*>0$。取任一 $0<p\le p_*$，令
$$
    H_j=A+|j-o|_2^2,\qquad h_j=H_j^{-p/2},\qquad
    w_j^{(R)}=h_j\psi((j-o)/R),
$$
其中 $0\le\psi\le1$ 是任一固定径向光滑截断，单位球内为一，两倍球外为零，沿半径不增。记
$$
 G_{jk}=\pi(\cos(\theta_j-\theta_k)),\qquad
 D_{jk}=G_{jk}-\eta(\cos(\theta_j-\theta_k)).
$$
则
$$
 \boxed{\quad
  \limsup_{R\to\infty}{\cal Q}(w^{(R)})
       \le -c_\beta p\sum_j H_j^{-1-p}D_{oj}.
 \quad}                                                              \tag{2}
$$
右端收敛。特别地只要 $\eta\ne\pi$，**每个**根在上述**每个**指数下，所有充分大截断都给严格负值。逆向若 $\eta=\pi$，则 (1) 恒为零。因此，要证明全体 Gibbs 态唯一，只须给所有 $\eta$ 及同一个根证明一次 $\limsup{\cal Q}(w^{(R)})\ge0$。本文没有证明此下界。

## 有向一步的精确值

简记 $G_j=G_{oj}$，$D_j=D_{oj}$，$g=G_{jk}$ 于最近邻边。$g$ 与边无关，$0<g<1$。由[双角 Gram 核](replica.md#电荷间的正定核)，$[u_j,u_j]=D_j$。对 $e=jk$ 有
$$
 \boxed{\quad M_{jk}:=2\beta[c_{jk}u_j,u_k]
      =\beta(D_k+gD_j-G_jD_{jk}).\quad}                                \tag{3}
$$
事实上 $2c_{jk}u_j=u_k+\sin(a_o-2a_j+a_k)$，与 $u_k$ 配对时，第二项的两电荷半和为 $o-j$，半差为 $k-j$，故内积为 $gD_j-G_jD_{jk}$。这里顶点字母表示单位荷。根作任一端点时 $M_{jk}=0$。

相应的行和为
$$
     \sum_{k\sim j}M_{jk}=[u_j,u_j]+
                 2\beta\sum_{k\sim j}[c_{jk}u_j,c_{jk}u_j].            \tag{4}
$$
当 $j=o$ 时两边为零。否则在 $a_j$ 积分，给定 $b$ 和其余 $a$，局部权正比于
$\exp(2\beta\sum_{k\sim j} c_{jk}(a)c_{jk}(b))$。这直接由两份原 Gibbs 条件权和逐点双覆盖得到。将 $-u_j''=u_j$ 的一次导数移到该权，用
$$
 u_j'(a)\,\partial_{a_j} c_{jk}(a)=u_k(a)-c_{jk}(a)u_j(a)
$$
并乘 $u_j(b)$，即得 (4)。右端第一项外都是非负平方。逐项有向系数 $M_{jk}$ 未作符号断言。

将 (4) 代入 (1)，令 $\nabla w=w_j-w_k$ 于无向边 $jk$，取向在每一项内一致。有
$$
 \begin{aligned}
 {\cal Q}(w)
    &=\sum_{j,k:\ k\sim j} w_j(w_j-w_k)M_{jk}\\
    &=\tfrac12\sum_{jk}(\nabla w)^2 (M_{jk}+M_{kj})\\
    &\quad-\tfrac\beta2\sum_{jk}\nabla(w^2)
            \big[(1-g)\nabla D+D_{jk}\nabla G\big].                  \tag{5}
 \end{aligned}
$$
后两和各边只计一次。第二行可由
$M_{jk}+M_{kj}\le\beta(1+g)(D_j+D_k)$
控制。末行第一项是对根到动点的亏损取梯度，第二项含动点附近的键亏损。若 $w\ge0$ 且随每一坐标的绝对距离不增，则后者连同负号非正，因为 $G$ 逐坐标不增，$D_{jk}\ge0$。所用两个比较见[同侧比较](../../infrared/scale.md#自由态与两个方向的反射)与[任意外角比较](../../continuity/order.md#正边界的极端性与四单位电荷)。

## 取缓变系数

记 $L$ 为格子正 Laplace 算子，$L f(j)=\sum_{k\sim j}(f_j-f_k)$。对 $0<p\le1/4$，取统一充分大的 $A$，有
$$
     L(H^{-p})(j)\ge c p H_j^{-1-p},\qquad
         \sum_{k\sim j}(h_j-h_k)^2\le C p^2 H_j^{-1-p}.               \tag{6}
$$
第二式由一阶导数上界。第一式的连续主项在 $x=j-o$ 处为
$$
 -\Delta(A+|x|^2)^{-p}
    =2p(A+|x|^2)^{-p-2}[3A+(1-2p)|x|^2].
$$
在单位邻域上四阶导数至多 $C p H_j^{-p-2}$，故中心二阶差分的 Taylor 余项可统一吸收。

由[二点上界](../../infrared/sharpness/extension.md#结论)有
$0\le D_j\le 2G_j\le C_\beta/(1+|j-o|_2)$。对 $w=w^{(R)}$，在 $|j-o|_2\le R-1$ 有 $L(w^2)(j)=L(H^{-p})(j)$。其余支撑及一层外邻上，
$$
       |L(w^2)(j)|+\sum_{k\sim j}(\nabla w)^2\le C R^{-2-2p}.
$$
乘 $D_j$ 求和总共只付 $O(R^{-2p})$。在 (5) 对 $\nabla D$ 作一次分部求和，使用 (6)，即得
$$
 {\cal Q}(w^{(R)})\le
    \beta\big(Cp^2-c(1-g)p\big)
         \sum_{|j-o|\le R-1}D_j H_j^{-1-p} +O(R^{-2p}).
$$
取 $p_*$ 足够小即得 (2)。由[单键的强零点传播](strict.md)，若 $\eta\ne\pi$，每个 $D_{oj}$ 在 $j\ne o$ 时都严格正。若 $\eta=\pi$，由 (3) 与 (5) 直接得零。

## 重数上的读法

在有限盒上第一份用零角边界，第二份用任意确定角度。取[正弦插入向量](../chirality.md#一个只含正边权的算子判据) $u_j(n)$，其在带编号重数归并后的平方范数就是两份二点的实部差。记
$$
        (B_e u)(n)=\sqrt{n_e+1}\,u(n+\mathbf1_e).
$$
在向量内乘一个 $c_e$ 等于在外施加 $(2\beta)^{-1/2} B_e$。对固定支撑的 $w$，让支撑及其全部邻点都在盒内。于是 (1) 在有限盒上是
$$
 \sum_j\|v_j\|^2+
     \sum_{j,k:\,k\sim j}
         \big(\|B_{jk}v_j\|^2-\sqrt{2\beta}
                            \langle B_{jk}v_j,v_k\rangle\big).        \tag{7}
$$
这里 $v_j(n)=w_j u_j(n)$。在内积中用原自旋期望表达，有限窗各项都连续，包括带 $B_e$ 的项。若第二份的边界按 $\eta$ 抽取，先平均 (7) 再送盒长至无穷，就得到 (1)。因此若 $\eta\ne\pi$，可先固定一个足够大的 $R$，随后在每个充分大盒上选定外角，使 (7) 以固定负量低于零。

## 允许梯度误差

对于任何固定 $C_0<\infty$，在 (2) 左侧加上
$$
         C_0\sum_{jk}(D_j+D_k)(w_j^{(R)}-w_k^{(R)})^2                  \tag{8}
$$
后，同一结论仍然成立，只需将 $p_*$ 取得足够小。确实这项也受 (6) 的第二式控制。特别地若能证明 (7) 有负的梯度平方误差下界，梯度项按实际插入范数平方加权，就足以证明唯一性。

## 不能只看一般重数向量

仅在具有相应奇偶性的向量上要求 (7) 非负会遇到以下例子。取充分大的三维偶周期格，置 $\gamma=1/\sqrt3$，
$$
     v_j(n)=\mathbf1_{\{\partial n=o+j\pmod 2\}}
                   \prod_e \frac{\gamma^{n_e}}{\sqrt{n_e!}},
$$
其中 $\partial n$ 表示度数的奇偶。于是 $B_{jk}v_j=\gamma v_k$。各点度数都是六，故 (7) 等于
$$
       (1+6\gamma^2-6\sqrt{2\beta}\gamma)\sum_j\|v_j\|^2 .
$$
$\beta>3/8$ 时系数严格负。把根向量及靠周期缝的所有向量都置为零，这个结论仍然成立。事实上 $\|v_j\|^2/\|v_o\|^2$ 恰是耦合 $\gamma^2$ 的零场 Ising 二点，由边幂展开可见。比值的全格均值有严格正下界，由[周期高斯支配](../../continuity/periodic.md#从等长到连续)对单点减全格平均使用，取 $N=1$ 及[格林值](../random.md#三维磁化起点在严格收缩区内) $G_0<0.2529<\gamma^2$ 即得。改变一组向量只影响它们接触的边，每个位置的代价至多为 $C_\beta\|v_o\|^2$，而改变的位置占比趋零。

具体地，取离缝至少两格的点支撑，沿缝的边仍保留在向量的坐标表中，但在 (7) 中所有含其算子的项都为零。对每个固定缝重数分片，去掉不参与的缝边得到自由盒上的二次型，边界处的奇偶按缝重数调整。至少有一个分片仍给出负值。这个例子未实现由角积分给出的正弦插入。

这里的参数范围包含 XY 磁化起点。为见 $\beta_\chi\ge2/5$，在有限零场图固定 $s_x=e_1$，删去 $x$ 后令 $h_z=J_{xz}$ 为余图收到的场。对 $y\ne x$，用共同旋转和[非负同向场的横向比较](../../embedding/association/logarithm.md#有限图中的非中心高斯上界)，有
$$
     G_{xy}=\sum_z h_z\langle Y_zY_y\rangle_h
        \le\tfrac12\sum_z J_{xz}G_{zy}^{\,\setminus x}.
$$
反复删点，自避路每步至多付 $\beta/2$，而第一步后每步至多五个选择。故 $\beta<2/5$ 时自由磁化率有界，得所称范围。
