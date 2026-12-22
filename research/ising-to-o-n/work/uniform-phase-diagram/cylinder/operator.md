# 实势与多个化学势下的整层低能谱

取[固定荷首态](isolation.md)的有序长柱，$3\le N<\infty$，沿任何使整层均值过程收敛的偶宽子列。$A=L^2$，$m>0$，$b>0$ 是[球面布朗运动](rotor.md)的生成元系数。以下为研究推导，待复核。

## 定理

令 $P$ 为整层真空转移，在两两正交的平面取荷算子 $Q_j$，实参数表为 $u$。$V_L$ 是如下两类的任意固定有限和。

* $V_L(s)=W(M(s))$，$W$ 为闭单位球上的连续实函数。置 $V(n)=W(mn)$。
* $V_L$ 为任一固定有界连续实单层局部函数 $W$ 在该层全部平移的平均。置 $V(n)=\nu_n(W)$，其中 $\nu_n$ 为磁化 $mn$ 的齐次纯态。

$V$ 按同一方式求和。令球面上的 $\mathsf Q_j$ 按与层荷相同的正方向取值，令
$$
 \begin{aligned}
  T_L&=e^{V_L/(2A)}P e^{u\cdot Q/A}e^{V_L/(2A)},\\
  H&=b\Delta_{S^{N-1}}+u\cdot\mathsf Q+V(n),\qquad
  \lambda=\lambda_{\max}(H),\qquad g=b(N-1).
 \end{aligned}
$$
$T_L$ 正自伴，$H$ 取均匀球面概率上的自伴实现。则
$$
                   \boxed{\qquad A\log\|T_L\|\ \longrightarrow\ \lambda .
                          \qquad}                                    \tag{1}
$$
更一般地，对任一 $\gamma\in(\lambda-g,\lambda)$ 且 $\gamma\notin\operatorname{spec}H$，$A\log T_L$ 在 $\gamma$ 以上的本征值逐个计重收敛到 $H$ 在 $\gamma$ 以上的本征值，个数最终相同。

用 $n_L=M/|M|$，零值处任选。若 $f_1,\ldots,f_k$ 是 $H$ 顶端本征空间的正交归一基，则 $T_L$ 的每个单位首向量在 $L^2(\pi)$ 中到
$$
                   \operatorname{span}\{f_i(n_L):1\le i\le k\}
$$
的距离趋零。这里的 $\pi$ 仍是零场真空层概率。例如取 $V_L=h\cdot M$，对应每点实场 $h/A^2$，场可以位于活动旋转平面内；化学势为 $u_j/A$。这是先按面积时间读出的联合极限，和[先取体极限的方向公式](../../continuity/charge-direction.md)使用不同的极限次序。

## 一　任意固定能带

写 $D_L=-A\log P$，$B_C=\mathbf1_{\{D_L\le C\}}$。在本节 $C$ 固定，$f\in B_C L^2(\pi)$，$\|f\|_2=1$。则一致有
$$
 \begin{aligned}
        \pi\big[|f|^2(|M|-m)^2\big]&=o(1),\\
        \pi\big[|f|^2|V_L-V(n_L)|^2\big]&=o(1).                      \tag{2}
 \end{aligned}
$$
首式沿用[低能向量的层均值 (2)](isolation.md#一任意低能向量下的整层均值)。其中移层用谱上界 $2(1-e^{-C|t|/A})$。在两个横向平均的指数估计中以 $P^{-1/2}f$ 试验，范数平方至多为 $e^{C/A}$，故原来的估计对非本征向量仍成立。

次式只须论证平移平均的情形。按 $|f|^2$ 乘权后横向均匀取根，固定窗的任何聚点仍为齐次纯态混合。把整层平均先写成边长 $r$ 方窗平均的全部平移的平均，用 Jensen 只须比较该窗均值与 $V(n_L)$。用连续延拓 $U$ 使 $U(mn)=\nu_n(W)$，先将后者换成 $U(M_r)$。误差的二阶均值在先送 $L$ 再送 $r$ 的极限趋零，因首式及 $\mathbb E_f|M-M_r|^2\le C'(1/r+C/A)$。剩余两项均是固定窗读数，送局部极限再放大 $r$，在每个纯态中由[平面混合](../../continuity/ergodic.md)有同一极限。各估计的统一性由任取向量列证明。

## 二　能带内的旋转类型

每一份 $B_C$ 只有有限秩。任一平面上的荷绝对值至多为某个固定 $J=J(C)$，因为[扇区下界 (4)](../../continuity/density-energy.md#一扇区和横截面的拼接)给
$$
          A E_q\ge A^2\sup_t[t |q|/A-\beta(\cosh t-1)] .
$$
右边在 $|q|\le A$ 时至少为 $c_\beta q^2$，其余至少为 $c_\beta A|q|$。因此任一单位向量的旋转轨道 $F(s)(k)=f(ks)$ 仍在[有限维群函数空间](isolation.md#二把整条旋转轨道降到球面)内，次数上限由该文的 $q$ 换成 $J$。$A\mathcal D(F)\le C$，由 (2) 及该文 (3) 得
$$
          \pi\|(1-\mathcal R(n_L))F\|^2=o(1).                          \tag{3}
$$

特别地，对充分大 $L$，带内的每个 $\mathrm{SO}(N)$ 不可约表示都同构于某个 $0\le l\le J$ 的球谐空间 $\mathcal H_l$。确实，若没有固定方向的稳定子不变向量，取其内任一单位函数，(3) 左边恰为一。若有这样的向量，则用它的矩阵系数把表示嵌入球面函数。球面各阶谐波恰为互不同构的不可约表示。可直接用围绕一点平均来验证，每阶不变函数由调和性递推只有一维，且评价向量的旋转张成全阶，故不可约；球面 Laplace 本征值不同故互不同构。最后 $\mathcal H_l$ 含平面荷 $l$，所以 $l\le J$。

对固定阶 $l$，取[单个首向量](isolation.md#结论)所在的球谐副本，记其投影为 $\Pi_{l,L}$。该副本也可由 $\mathcal H_l$ 中的 $Y(n_L)$ 作 $E_l$ 谱投影得到。事实上最高荷分量的投影范数趋于一，投影对全体正旋转交织，故在整个 $\mathcal H_l$ 上是同一常数倍的等距映射。除掉常数得到 $I_{l,L}$，满足
$$
        \|I_{l,L}Y-Y(n_L)\|_2=o(1)\|Y\|_2 .
$$
取 $l=0$ 时用真空。其余同型副本的能量至少为 $E_l^{(2)}$，因为与此副本正交，且每份不可约本征空间都含有第 $l$ 荷。由[首态隔离 (1)](isolation.md#结论)，将带内按旋转类型的分量记为 $f_l$，有
$$
        \langle f,D_L f\rangle\ge
          b\sum_l c_l\|f_l\|^2+
              g\sum_l\|(1-\Pi_{l,L}) f_l\|^2-o(1).                 \tag{4}
$$
若某阶首值在能带外，则该阶没有分量。这里允许每一阶的其它副本数依赖 $L$。

## 三　逐条轨道上读势

对每份 $f$，令
$$
   F_s(k)=f(ks),\qquad
   \big[\mathcal R(n_L)F_s\big](k)=w_s(k n_L).
$$
$w_s$ 是次数至多 $J$ 的球面函数。由 (3) 得 $\int\|w_s\|_2^2d\pi=1-o(1)$。左平移作用在 $k$ 上，与稳定子右平均对易。故左平移的各阶投影及各荷算子在 (3) 中都只付 $o(1)$ 的范数误差，因所在群函数空间固定有限维。由 Haar 不变性及 (2)，
$$
 \begin{aligned}
       \langle f,(u\cdot Q+V_L)f\rangle
           &=\int\langle w_s,(u\cdot\mathsf Q+V)w_s\rangle\,d\pi+o(1),\\
       \sum_l c_l\|f_l\|^2
           &=\int\langle w_s,-\Delta_S w_s\rangle\,d\pi+o(1).
 \end{aligned}
$$
这里先在 $F_s$ 上读左边各项，势乘子用 $V(kn_L)$，再作正交投影。$w_s$ 的均值 $\bar w=\int w_s\,d\pi$ 就是 $f$ 在球面函数 $Y(n_L)$ 上的投影系数所组成的函数，因为
$$
   \int\langle Y,w_s\rangle\,d\pi
            =\int\!\!\int \overline{Y(kn_L)} f(ks)\,dk\,d\pi(s)
            =\langle Y(n_L),f\rangle_\pi .
$$
因此 $\sum_l\|\Pi_{l,L} f_l\|^2=\|\bar w\|_2^2+o(1)$。代入 (4)，减去均值后对中心部分用 $H\le\lambda$，即得
$$
 \boxed{\quad
   \langle f,(-D_L+u\cdot Q+V_L)f\rangle
      \le\langle\bar w,H\bar w\rangle+
                         (\lambda-g)(1-\|\bar w\|^2)+o(1).
                 \quad}                                              \tag{5}
$$
在 $\bigoplus_l I_{l,L}\mathcal H_l$ 的任意固定有限阶上，左侧的型则直接趋于球面型。

## 四　去掉能带截断

为明确乘法顺序，用 $D_L$ 与全部 $Q_j$ 的共同谱，写
$$
        X_L=A\left(e^{(-D_L+u\cdot Q)/A}-1\right),\qquad
        R_L=e^{-V_L/A}.
$$
$A(T_L-1)$ 的 Rayleigh 商在变量 $v=e^{V_L/(2A)}f$ 下为
$$
           \frac{\langle v,[X_L+A(1-R_L)]v\rangle}
                       {\langle v,R_L v\rangle}.                     \tag{6}
$$
分母相对单位阵误差 $O(1/A)$，$A(1-R_L)=V_L+O(1/A)$ 于算子范数。由第二节的荷下界，对充分大 $A$ 有 $-D_L+u\cdot Q\le C_u-D_L/2$。故 $X_L$ 一致上有界，且在 $1-B_C$ 上至多为 $-C/4$，只须先固定充分大的 $C$ 再令 $L$ 足够大。在 $B_C$ 上
$$
                  X_L=-D_L+u\cdot Q+O_{C,u}(1/A).
$$
因此任一商不低于固定常数的单位 $v$ 均有 $\|(1-B_C)v\|\le C'/\sqrt C$，且 (6) 至多为 $B_C v$ 上的归一化商加 $O(1/\sqrt C)+o_L(1)$。后一个估计中仅有有界势贡献跨带项。上述误差常数可依赖于所取的商下界。

球面上 $H$ 的型域为一阶 Sobolev 空间。因为 $u\cdot\mathsf Q$ 在 $l$ 阶的范数至多为 $C_u l$，而 $c_l$ 二次增长，谱顶离散且球谐多项式为型核。在任意固定维球面试验空间先作球谐截断再用 $I_{l,L}$，极小极大原理给出各个从上往下的本征值下极限。反向若要界第 $j$ 个，在 (6) 的前 $j$ 维中选择 $v$ 使 $B_C v$ 的球面平均 $\bar w$ 正交于 $H$ 的前 $j-1$ 个本征向量。若第 $j$ 个商没有固定下界则已足够，否则由 (5) 及上一段，该商的上极限至多为
$$
                     \max\{\lambda_j(H),\lambda-g\}+O(1/\sqrt C).
$$
送 $C\to\infty$。在商有界时 $A(x-1)$ 和 $A\log x$ 在 $x=1+O(1/A)$ 处相差 $o(1)$，由此得到谱结论。

最后对首向量，(5) 右侧只有在 $\bar w$ 的范数趋一且到 $H$ 顶端空间距离趋零时才能趋于 $\lambda$，这里先送 $L$ 再送 $C$。由 $\bar w$ 是真实的球面投影系数，$B_C$ 内归一向量到 $\bar w(n_L)$ 的距离也趋零。去掉带外小量及 (6) 中的变量变换即得首向量断言。
