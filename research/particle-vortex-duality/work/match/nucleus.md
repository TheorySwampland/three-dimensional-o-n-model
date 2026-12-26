# 单点大磁荷的局部费用与球形接合

**研究推导，待复核。** 用[定层大点荷](../bound/macroscopic.md)和[同荷比的物理单位](../bound/core.md#物理单位的变分问题)。原齐次 GG，固定 $e,\kappa,d$，$\epsilon=d5^{-N}$，$t_N\to t$，$C=e^2/(4\pi^2)$。固定物理质量平方平移 $t$。用 $A_N,G_N$ 表物理密度代价与恒磁源压强，令
$$
       R_N(z)=A_N(z)-|z|^2/(2C),\qquad A(z)=\lim_N A_N(z).
$$
$R_N$ 非负，固定层有界且 Lipschitz。[全密度比较](../insertion/burden.md#结论)和[恒源唯一性](../convex/constant.md)给
$$
   0\le R_N(z)\le\eta |z|^2+D_\eta,\qquad
   A_N(z)\le D(|z|+|z|^2),\qquad
   \xi_N=\sup_z\frac{|A_N(z)-A(z)|}{1+|z|^2}\to0 .                 \tag{1}
$$
最后一式先取 $\eta$ 小，再分开大球内外。$A$ 为[旋转不变](../current/large.md#恒源压强的旋转)的函数。后文发送尺度到无穷，另假设
$$
                A(z)\sim a_* |z|^{3/2}\quad(z\to0),
                       \qquad 0<a_*<\infty .                        \tag{2}
$$
等价于[小源三次律](conformal.md#极限和命题)。这项关键模型条件未证。

## 不指定外球数据的点核

固定 $b\ne0$，置 $g(y)=b y/(4\pi|y|^3)$。定义
$$
  \begin{aligned}
    Q_{N,s}(w)&=\int_{B_s}
                \left(\frac{|w|^2}{2C}+R_N(g+w)\right),\\
    e_N(s)&=\min\{ Q_{N,s}(w):w\in L^2(B_s),\
                                   \operatorname{div}w=0\},\\
    d_N(s)&=e_N(s)-\frac{b^2}{8\pi C s},\\
    W(p,q)&=\int_{p<|y|<q} A(g(y))\,dy,\qquad 0<p<q .
  \end{aligned}
$$
省去 $b$ 指标，$d_N$ 与 $W$ 只依赖其绝对值。开球内取散度，边界自由。由 (1) 和逐层有界性，第一式强制、凸、连续，极小值可取。凸性可将点态函数写成 $A_N(g+w)$ 加仿射项后检查。$w$ 穿几乎每个球面总量零，故精确有
$$
 Q_{N,s}(w)-\frac{b^2}{8\pi Cs}
       =\lim_{\delta\downarrow0}
            \left[\int_{\delta<|y|<s}A_N(g+w)
                              -\frac{b^2}{8\pi C\delta}\right].     \tag{3}
$$
这里和下文先在固定层、固定荷密度 $b$ 做有限部分运算。

取 $T\to\infty$，$s=\sqrt T$。可以先 $N\to\infty$ 再 $T\to\infty$，下文给一个同时取限的充分条件
$$
                        T^6 \xi_N\longrightarrow0 .                 \tag{4}
$$
局部估计实际只需 $T^3\xi_N\to0$。则在 (2) 下有
$$
 \boxed{\begin{gathered}
  0\le
   \inf_{\substack{\operatorname{div}w=0,\ w\in L^2(B_s)\\
                          w=0\text{ 于球壁邻域}}}
                Q_{N,s}(w)-e_N(s)\longrightarrow0 ,\\
  Q_{N,s}(w)\le e_N(s)+M,\ M\ge0
    \quad\Longrightarrow\quad
       \int_{B_s}|g+w|\le C_b
          \left[1+M+s(1+M+\log T)^{2/3}\right].
 \end{gathered}}                                                   \tag{5}
$$
第二式同样限于球内无散的 $w$。第一式是这里要取到的精度。仅有不依赖于层的常数损失会留在最终多点核的首项中。

## 初始球及外环

在半径一使用[带权估计 (4)](../bound/core.md#单位球上的带权估计)。该处 $g_0$ 乘上任一固定 $b$，只使 $\||y|g\|_2$ 乘 $|b|$，故对 $\|a\|_\infty\le1$，将 $|w|^2$ 换成 $|w-a|^2$ 后的自由极小值与 $e_N(1)$ 相差 $O_b(1)$。

对给定 $w$ 取 $a=w/|w|$，在零处取零，得到
$$
                  \|w\|_{L^1(B_1)}
                           \le C_b+C[Q_{N,1}(w)-e_N(1)].           \tag{6}
$$
同处切口法给一份在单位球壁邻域为零的试场，多付 $O_b(1)$。向外延零，由 (1)、(3)
$$
                d_N(s)\le d_N(1)+W(1,s)+O_b(1).
$$
相反，对 (5) 第二式的任一 $w$，在 $1<|y|<s$ 所付 $\int A_N(g+w)$ 至多 $C_b+M+W(1,s)$。由于 (1) 的二次下界 $A_N(z)\ge |z|^2/(2C)$，
$$
  \int_{1<|y|<s} |A_N(g+w)-A(g+w)|
              \le C_b \xi_N(s^3+1+M+\log T) .
$$
这里 $W(1,s)=O_b(1+\log T)$ 依 (2) 即得。对几乎每个球面，$g+w$ 的平均径向分量与 $g$ 一致。由 $A$ 旋转不变和凸性，球面上 $A(g+w)$ 的积分至少为 $A(g)$ 的积分。因此
$$
 \begin{aligned}
     Q_{N,1}(w)-e_N(1)&\le C_b(1+M),\\
     0\le\int_{1<|y|<s}\big[A(g+w)-A(g)\big]&\le C_b(1+M).
 \end{aligned}                                                     \tag{7}
$$

$A(z)\ge c(|z|^{3/2}+|z|^2)$ 由 (1)、(2) 得到。故在外环用三半次积分的 Hölder，在单位球用 (6)，得 (5) 第二式。

## 找到一段接近纯径向的环

令 $w$ 为 $e_N(s)$ 的极小元。在 $T^{1/8}$ 至 $T^{3/8}$ 之间取互离的二进环。由 (7) 和各环积分差非负，有一环 $p<|y|<2p$ 满足
$$
     \int_{p<|y|<2p}\big[A(g+w)-A(g)\big]\longrightarrow0 .
$$
在单位环用 $z=y/p$，$V_p(z)=p^2(g+w)(pz)$，$a_p(v)=p^3 A(v/p^2)$。则
$$
    a_p\to a_*|\cdot|^{3/2}\quad\text{局部一致},\qquad
    a_p(v)\asymp |v|^{3/2}+p^{-1}|v|^2,\qquad
    \int a_p(V_p)\to a_*\int |g|^{3/2}.
$$
$g$ 在右侧取单位环坐标。取弱 $L^{3/2}$ 极限，保持每层通量的积分条件。以有界对偶测试作凸下界，极限费用至多是径向场的费用，故严格凸性迫使弱极限为 $g$。具体可用共轭 $p^3G(H/p)$ 的局部一致收敛。

在 $|V_p|\le p$ 的部分 $a_p$ 可一致相对换成三半次函数，删去集测度趋零故弱极限不变。下半连续性给删掉部分费用趋零，保留部分的三半次范数趋于极限范数。由一致凸性及 $p^{-1}|v|^2\le p^{-1/2}|v|^{3/2}$ 对 $|v|\le p$ 成立，
$$
     \|V_p-g\|_{3/2}\to0,\qquad p^{-1}\|V_p-g\|_2^2\to0 .            \tag{8}
$$

在这个环中将 $V_p-g$ 从内到外光滑截为零，再按[无散截断](../current/end.md#保持纯径向端的逼近)用球面的逆 Laplace 梯度修正。该算子对 $L^{3/2}$ 和 $L^2$ 都有界，单位环的雅可比有界，故 (8) 仍成立。改后的 $a_p$ 积分仍趋于同一值。确实用凸性将 $g+u$ 的费用从上比较到 $(1-\delta)a_p(g/(1-\delta))+\delta a_p(u/\delta)$，先固定 $\delta$ 用 (8) 再送 $\delta\downarrow0$。下界沿用球面通量。

改回原坐标，在 $2p<|y|<s$ 上径向场对 $A$ 的费用只减。用 (1) 换回 $A_N$ 在切换环及外区一共只付 $o(1)$。确实改前的平方积分为 $O_b(1+\log T)$，改后在切换环有 (8)，更外侧为径向场。内侧含原点的全部费用原样保留。在 (3) 中这便给出 (5) 首行。此证明允许 $e_N(1)$ 随 $N$ 发散，未将 $R_N(g)$ 在球心的积分假定为一致有界。
