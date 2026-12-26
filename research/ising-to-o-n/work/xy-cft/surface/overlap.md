# 线性荷段上任意多枚实重叠与一枚反对称导数

**条件引理，研究推导待复核。** 三维最近邻临界自由 XY，假定[全格距非零磁极限](../normalization.md)、分离磁核共形及磁径向每个有界能带有限维。复磁腿 $Z$ 取单位二点 $G(z,w)=|z-w|^{-q}$，$q=2h$。有
$$
             1<q<3/2,\qquad q<y=L_2\le3/2
$$
由[磁场指数](../endpoint/strict.md)及[二荷初级态](../primary.md)。不假设应力或内部流可见。有限维可由[正比例的好柱尺度](../screen/trace.md)给出。

反设有第一个 $k\ge2$ 使 $\delta_k=L_{k-1}+L_{k+1}-2L_k=0$。记 $P,M,T$ 为这三个荷的单位底层，能量依次为
$$
          p,\quad m=p+d,\quad t=m+d ,\qquad d\ge h>0 .
$$
由[最低层单重性](simple.md)及[同号融合的正性](positive.md)，它们是标量初级，两个相邻单磁腿转移都严格正。引入独立副本，以撇号区分。置
$$
 \begin{gathered}
       X=M\otimes M,\qquad W=(P\otimes T+T\otimes P)/\sqrt2,\\
       \mathcal N(B)=\langle X;B;X\rangle-\langle W;B;W\rangle,\\
       D(z,w)=Z(z)\bar Z'(w)+Z'(z)\bar Z(w),\qquad Q(z)=D(z,z)/2 .
 \end{gathered}
$$
两端在零和无穷远，后者复共轭。$D(z,w)$ 的两个普通腿分居独立副本，故在 $w=z$ 也光滑。这里双变量字母 $D$ 与径向能量靠自变量区分。

对任意有限个互异非零点 $u_i$，记 $\Phi=\prod_i Q(u_i)$，允许空乘积。在 $x$ 非零且与这些点互离时，有
$$
 \boxed{\qquad
       \mathcal N(\Phi)=0,\qquad
       \left.\nabla_z\mathcal N(D(z,w)\Phi)\right|_{z=w=x}=0 .
           \qquad}                                                \tag{1}
$$
相对于[实色端的单边导数](color.md#从两枚重叠到一层的导数)，这里允许任意有限串实重叠。以下用 $2q<3$ 简化原格积分，不需在一般 $q$ 范围作开迹的尾截断。

## 端态与重叠平方

记
$$
         B_+=(Z+Z')/\sqrt2,\qquad B_-=(Z-Z')/(\mathrm i\sqrt2).
$$
先将 $\Phi$ 换成实多项式，变量为 $Q$ 在有限个光滑三维窗的积分。它们支撑在与两端保持正距的紧集内。则
$$
          \mathcal N(\Phi^2)\ge0,\qquad
          \mathcal N(B_\pm(z)\bar B_\pm(w)\Phi^2)\ge0               \tag{2}
$$
第二式只取 $z,w$ 互异且离窗和端点正距。

用[实色近对 (2)–(5)](color.md#实色近对代替重叠指数端)。总荷 $2k$ 的交换对称底层为 $X,W$ 两维，能量 $2m$。在此层上把一对 $\epsilon$ 间距的 $B_\pm\bar B_\pm$ 乘 $\epsilon^q$，压缩为
$$
            1\ \pm\ c\epsilon^q
                          \begin{pmatrix}0&1\\1&0\end{pmatrix}
                       +o(\epsilon^q),\qquad c>0 .
$$

故在每一端以两层完全相同的最内纯正词起步，嵌套同一符号的近对，取正倍数及迭代极限可得 $X\pm W$。一端取加、另一端取减，再平均两种次序即得 $\mathcal N$。在原格写两份角为 $\xi+\alpha,\xi-\alpha$，每个实色端都是 $e^{\mathrm i\xi}$ 乘余弦或正弦，实重叠为 $\cos2\alpha$，忽略正单位。对原格每个固定端近似，[局部偶次的分解](../pole/order.md#局部偶次的分解)给出 (2)。确实展开每条边的 $\exp(2J\cos(\xi_i-\xi_j)\cos(\alpha_i-\alpha_j))$，固定次数后 $\xi$ 积分是非负定向数的正倍数。给定全部 $\cos2\alpha$ 后，$\cos\alpha,\sin\alpha$ 的两个符号在先验下独立公平，余下的符号积分逐项非负。故重叠变量的任意实平方都允许。

给出这一步的极限次序。可先在径向图上取固定的两端近似，再把整张图作共同 Möbius 换元，使所有点都有限且远离换图的极点。若有积分窗，取在所需的有限个小盒中，换图极点避开这些盒。每枚普通腿按自身正权改写，混合两层的 $B_\pm$ 权一致。先在格上读相应的实窗，再送格距。由[普通二点正规变化](../normalization.md)，固定一个 $q<b_0<3/2$，在固定紧集的网格上定标二点至多 $C(|z-w|+a)^{-b_0}$，$a$ 为格距。每层 Wick 配对都不重用任何一个位置变量，积分两层乘积时取 Cauchy，用 $2b_0<3$ 即可删去全部碰撞并传到极限。此处常数可依赖固定的端。

在向 $X\pm W$ 取极限时，把普通腿和各窗放在有两侧正宽缓冲的一段固定径向区间。每层有限根普通腿给出转移算子范数上界
$$
               C\sum_\pi\prod_{ij\in\pi}(1+|x_i-x_j|^{-q}),        \tag{3}
$$
其中和遍及每点至多使用一次的部分配对。可在[同壳转移](simple.md#同壳转移)的反复反射证明中，先选每份内部的配对，其余只配到其它份。跨份的柱二点行和有统一上界，因两份之间总有正空隙。两端原词的有限多个伙伴只给反复次数的固定多项式及与这批端词有关的常数，取根后不影响 (3)。对 $Q$ 的窗变量仍用两层 Cauchy，故 (3) 的乘积可积。指定 $z,w$ 到窗有正距，短边 $z,w$ 在两层合计至多出现一次，因而 (2) 第二式有
$$
               0\le \mathcal N(B_\pm(z)\bar B_\pm(w)\Phi^2)
                           \le C_\Phi(1+|z-w|^{-q}) .               \tag{4}
$$
两端强极限可在这些配对和窗积分中使用。此后所有计算均在连续磁场中进行。

## 取一次导数

由 $\mathcal N(1)=0$ 和 (2) 第一式，任意实重叠多项式 $\Phi$ 均有 $\mathcal N(\Phi)=0$。先取互离小窗，再用分离解析性得到 (1) 第一式在各点成立。令
$$
               S(z,w)=Z(z)\bar Z(w)+Z'(z)\bar Z'(w).
$$
在 $r=|z-w|\downarrow0$ 时，按[两枚重叠的短边](color.md#从两枚重叠到一层的导数)，
$$
       0=4\mathcal N(Q(z)Q(w))
        =G(z,w)\,\mathcal N\big(S(z,w)+S(w,z)\big)+O(1).
$$

每份反号对扣掉真空后有界，同号对亦有界，真空的平方项因 $\mathcal N(1)=0$ 消失。由 (2) 在两个次序上分别用 $\Phi=1$，及 $S=B_+\bar B_++B_-\bar B_-$，有
$$
                       0\le \mathcal N(B_\pm(z)\bar B_\pm(w))
                                                 \le C r^q .
$$
对带这两枚固定腿的正平方泛函反复用 Cauchy。两幂 $j=2^a$ 取充分大，(4) 用于 $\Phi^j$，便有
$$
     \left|\mathcal N(B_\pm(z)\bar B_\pm(w)\Phi)\right|
        \le (C r^q)^{1-1/j}(C_{\Phi,j} r^{-q})^{1/j}
          =o(r).
$$
两符号相减得到 $\mathcal N(D(z,w)\Phi)=o(r)$。取 $\Phi$ 为分离小窗各一次的乘积，$D$ 的两点分属不同层，故该核在对角附近完全光滑，得到第一变量导数为零。将每窗收缩至一点即得 (1) 第二式。对同一互离区域的位置导数也可用实解析性。
