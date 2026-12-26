# 指数二的普通桥时间矩仍有非负谱表示

**研究推导，待复核。** 采用[分离时间标记 (1)](angular.md)的高斯磁场子列及指数二近纪录，取 $X=\sqrt2\Re Z$，$D=\Re U$，$A=A_D$，$e=e_X$。原来的[紧算子证明](../../non-gaussianity/clock/laplace.md#一个紧自伴算子)只在指数严格小于二时直接给出全质量上的 Hilbert–Schmidt 界。在等号处先截断，每一步都以真实的普通桥时间矩校正。

## 要用的正性

取有界开球 $E\subset\mathbb R^3$，实光滑紧支 $f,g$ 及非负光滑紧支 $w$，支撑都在 $E$ 内。普通桥 $\Pi_{fg}$ 按[两端的磁单位](../../non-gaussianity/branch/chain.md#实际时间的幂)定标，即两端分别放 $f(x/R)/(R^3\sqrt{g(R)})$ 与 $g(x/R)/(R^3\sqrt{g(R)})$，按端点求和。变号窗按线性处理。令
$$
 M_j(f,g)=\frac1{j!}\lim_R\int
            \left(\sum_x w(x/R)\frac{T_x}{R^3 b(R)}\right)^j
                  d\Pi_{fg}\qquad (j\ge0).
$$
极限取[分离标记](angular.md)的共同子列。$M_0(f,g)=\langle f,Gg\rangle$。

记 $\mathcal R$ 为 $L^2(E;\mathcal K)$ 上按质量 $m$ 分别作用的 Yukawa 积分算子，核为 $Y_m(|x-y|)=e^{-m|x-y|}/|x-y|$。$A$ 只在质量空间作用。对 $0<\epsilon<1/2$ 取
$$
 \chi_\epsilon(m)=(1+\epsilon m)e^{-\epsilon m},\quad
 \mathcal R_\epsilon=\chi_\epsilon\mathcal R,\quad
 T_\epsilon=\mathcal R_\epsilon^{1/2}w A\mathcal R_\epsilon^{1/2},
 \quad\psi_f^\epsilon=\mathcal R_\epsilon^{1/2} e f .
$$
则
$$
 \boxed{\qquad
          M_j(f,g)=\lim_{\epsilon\downarrow0}
              \langle\psi_f^\epsilon,T_\epsilon^j\psi_g^\epsilon\rangle .
       \qquad}                                                      \tag{1}
$$
对任意固定有限多个窗 $f_i$，存在支在 $[0,\infty)$ 的正矩阵测度 $\Sigma$ 使
$$
 \boxed{\qquad
              M_j(f_i,f_l)=\int \lambda^j\,d\Sigma_{il}(\lambda)
                                      \qquad(j\ge0).
       \qquad}                                                      \tag{2}
$$
并不要求每个截断算子是正的。尤其对固定有限多项式组合
$\xi_\epsilon=\sum_i p_i(T_\epsilon)\psi_{f_i}^\epsilon$，若
$m_j=\lim\langle\xi_\epsilon,T_\epsilon^j\xi_\epsilon\rangle$，则
$m_j\ge0,\ m_2^2\le m_1m_3$。

## 时间矩的对角尾

先取 $f,g\ge0$。按[真实时间的分格](../../non-gaussianity/branch/chain.md#实际时间的幂)，在指数二时仍有定标占据测度在紧区内的全部固定阶矩上界。该处碰撞估计只用 $3-\rho>0$，固定奇整数 $q>5$ 时，边长 $h$ 格胞的 $q$ 阶时间矩之和为 $O_q(h^{q-5})$。此处先令格距趋零。取普通桥上含两端及在固定紧大盒内的空间占据的任一联合聚点，记位置为 $a,b$、占据为 $\zeta$，下文 $\int$ 对该有限测度积分。各阶的标记乘积测度在对角上没有质量，非对角密度是
$$
       f(a)g(b)\operatorname{cum}
                  (X(a),X(b),D(x_1),\ldots,D(x_j)).
                                                                    \tag{3}
$$
确实，分离窗上的[实际单链恒等式 (4)](../../non-gaussianity/branch/cumulant.md#先取两个分开盒内的窗口)允许指数二。碰撞用上面的固定阶估计及两端的 $G(x)\lesssim |x|^{-2}$ 去掉，不用对单条质量链取绝对值积分。由此 $M_j$ 的极限存在。占据的均值有密度，故格胞的边界可忽略。

还需让常数对 $j$ 有一条粗略的上界。设
$F_q(h)=\int \sum_C\zeta(C)^q$，对固定大盒内边长 $h$ 的二进格胞求和，取 $q\ge15$ 为奇数。取大的二进整数 $L$。在一个格胞内，$q$ 个标记间及到两端的距离都至少 $h/L$ 时，(3) 中的累积量绝对值至多
$$
                           (Cq)^{Cq}(L/h)^{2q+2}.
$$
这里不要求两个磁端互离。事实上[链式 (1)](angular.md#结论)中每一段都有长度至少 $h/L$。仅按所有质量的最大值所在的档 $[d,2d]$ 作二进分割，最低一档合并 $[0,1]$。指定达到该档的首个位置。每段乘子至多 $L/h$，至少一段还可乘 $C e^{-c d h/L}$。在整个 $[0,2d]$ 上取范数，两端向量合计付 $C d$，每个核用 Hilbert–Schmidt 范数付 $C d$。对最大档求和，再付位置选择和链次序数，即有上述界。

若给定占据和端点，从本胞归一占据独立取 $q$ 点后满足分离条件的概率低于一半，则某个边长 $h/L$ 子胞承载至少 $c q^{-2}$ 比例的本胞占据。因为逐对标记或标记与端点的邻域只碰有界个子胞。故
$$
        F_q(h)\le (Cq)^{Cq}L^{2q+2}h^{q-5}
                                 +(Cq^2)^q F_q(h/L).
$$
取 $L$ 为 $C' q^4$ 的上邻二进数，令 $(Cq^2)^q L^{-q+5}\le1/2$。用已知 $F_q(h)=O_q(h^{q-5})$ 消去无限迭代尾，得
$$
               F_q(h)\le (Cq)^{Cq} h^{q-5}.
$$
这也控制总时间的所有整数矩，上调到最近的奇数即可。于是 (3) 中任意两位置相距不超过 $\epsilon$ 的部分，合计质量至多
$$
                          (Cj)^{Cj}\epsilon^{1/2}\qquad (j\ge1).    \tag{4}
$$
一枚标记接近其它位置时用最大胞时间的二阶范数和余下总时间矩，前者由 $q=15$ 的界为 $O(\epsilon^{2/3})$。两端相近用其质量 $O(\epsilon)$ 和总时间高矩。这里及下文 $C$ 可依赖固定测试函数和大盒，但不依赖 $j,\epsilon$。

## 短距离截断改为正算子

将 (3) 乘 $\prod_i w(x_i)$，除以 $j!$ 并对全部位置积分。先只取全部点相距大于 $\epsilon$。按 (1) 所引的分离链公式，积分只须保留一种访问排列。现在去掉链上不相邻点的距离限制，仍保留每段距离大于 $\epsilon$。下一步再逐段把
$$
              Y_m(r)\mathbf1_{\{r>\epsilon\}}
               \quad\hbox{换成}\quad \chi_\epsilon(m)Y_m(r).
$$
这两步的总误差至多
$$
             (Cj)^{Cj}\epsilon^{1/2}
                       (1+|\log\epsilon|)^{j+1}.                   \tag{5}
$$
说明两项估计。将各质量分别按 $[0,1]$ 和 $[d_i,2d_i]$ 作二进分档，最低档也记 $d_i=1$。按链上各段的位移独立积分，长度上界取大盒直径。每段两种核的积分均至多
$$
                    C d_i^{-2} e^{-c\epsilon d_i}.
$$
两端向量各付 $C\sqrt{d_i}$，相邻质量间的核付 $C\max(d_i,d_{i+1})$。分配每一个相邻档的最大值给其中一档，得到每档额外幂次 $p_i$。内部档有 $p_i\le2$，两端有 $p_i\le3/2$。故求和每档至多付 $C(1+|\log\epsilon|)$。去掉非相邻限制产生的误差要求至少两个连续位移的和落在 $\epsilon$ 球内。在这些位移中至少有一档 $p_i\le3/2$，因为两个相邻内部档不能各得公共的因子。固定其余位移后，该档的积分可换成
$$
   C e^{-c\epsilon d_i}\min(d_i^{-2},\epsilon^2)
                  \le C e^{-c\epsilon d_i}\epsilon^{1/2} d_i^{-3/2}.
$$
这是径向递减上包络在平移小球上的积分。乘上 $d_i^{p_i}$ 后求和即有 (5) 的增益。

对逐段更换的误差，关键是两种核在全空间的积分相等于
$4\pi \chi_\epsilon(m)/m^2$，$m>0$。以其差记作 $D_{m,\epsilon}(r)$。对 $m\ge1$，
$$
         \int_{\mathbb R^3}|u|\,|D_{m,\epsilon}(|u|)|\,du
                      \le C\epsilon\,m^{-2}e^{-c\epsilon m}.        \tag{6}
$$
在 $\epsilon m\le1$ 时用 $1-\chi_\epsilon(m)\lesssim(\epsilon m)^2$ 和内球积分。其余按指数尾直接积分。先固定起点和其余位移，将所有位置权的乘积在当前位移取零处相减，费用至多 $C^{j+1}(j+1)$ 乘该位移模长。其余位移只需积分到大盒直径，因为它们两端的权仍支在大盒内。当前段用 (6)，$m\le1$ 时则直接在大盒内付 $C\epsilon^2$ 的绝对差积分，不用相减。这就证明 (5)。质量积分的这些估计可在每档将 $e,A$ 换成长度和 Hilbert–Schmidt 范数的标量核，再逐档作 Cauchy。相减只改变空间权，与质量槽无关。

## 谱的正半线

写 $d(m)=(1+m^2)^{-1/2}$。由 $\|\mathcal R_m\|\le C_E d(m)^2$ 和[质量壳界 (1)](angular.md#结论)，
$$
       \|T_\epsilon\| \lesssim
       \|d\chi_\epsilon^{1/2} A \chi_\epsilon^{1/2}d\|_{\rm HS}
                          \lesssim(1+|\log\epsilon|)^{1/2}.
                                                                    \tag{7}
$$
第二步仅按两质量的较大者分档。另有 $\|de\|<\infty$。故全部更换后的积分正是 (1) 的右侧极限前表达式。结合 (4)–(5) 得 (1)，零阶直接用支配收敛。

对 $f=g\ge0$，取 $\epsilon=\exp(-j^{3/2})$，则 (4)–(5) 的误差随 $j$ 趋零。(7) 给
$$
                0\le j! M_j(f,f)\le C^j j^{7j/4}
                                  \qquad(j\ge1).                    \tag{8}
$$
令 $\sigma$ 为 $T_\epsilon$ 在 $\psi_f^\epsilon$ 处的谱测度的任一弱聚点。由 (1) 的全部偶次矩，质量紧且任一固定次矩都可传递。若 $\lambda$ 用 $\sigma$ 计量，$Z$ 独立、取均值一的指数分布，则 $\lambda Z$ 的全部矩为 $j! M_j(f,f)$。同一份矩来自实际非负时间的极限测度 $\tau$。

这里需要允许另一份测度最初支在整个实线。由 (8)，$\tau$ 对 $e^{c\sqrt t}$ 可积。将 $(1+t^2)\tau(dt)$ 在 $\pm\sqrt t$ 对称平分，得具有指数矩的测度，其 $L^2$ 中多项式稠密。确实正交函数乘该测度的 Fourier 变换在一条开带解析，原点处所有导数为零即恒零。取偶部说明多项式在 $L^2((1+t^2)d\tau)$ 稠密。对每个非实 $z$ 以多项式 $p_n$ 逼近 $(t-z)^{-1}$，则
$\int |1-(t-z)p_n(t)|^2d\tau\to0$。对 $\lambda Z$ 的测度该积分相同，故其 Cauchy 变换与 $\tau$ 相同。于是它也支在非负半线，$\sigma$ 不可能有负部质量。

对有限多枚窗先写成非负光滑窗的线性组合，在所有非负窗上同时取矩阵谱测度的聚点。对角项支于非负半线，半正定性使全矩阵亦然。再取所需的线性组合即得 (2)。
