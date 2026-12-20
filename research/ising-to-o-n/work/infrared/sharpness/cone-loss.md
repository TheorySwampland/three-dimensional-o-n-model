# 球面锥管稳定性容许正的原点集中质量

取整数 $N\ge2$。给出局部两点和另一块 $n$ 个点，每一点都是单位球面自旋。例子满足完整的[外场锥管无零性](../../continuity/cone-source.md#实铁磁图)及多项式逼近，有共同 $O(N)$ 对称，并且零场权重对各点积有非负幂级数。另一块上的逐点正场趋于零时，局部极限仍有共同旋转不变性，但局部两点和的磁化率严格下降。

这个例子含有**额外的多项式权重**，没有给出指数中只有两体铁磁作用的图上的反例。其用途是检验仅依赖源多项式稳定性、球面长度和点积系数非负性的证明。

## 模型及结论

记两个局部自旋为 $\sigma_1,\sigma_2$，另一块为 $\tau_1,\ldots,\tau_n$。写
$$
 S=\sigma_1+\sigma_2,\qquad T=n^{-1/2}\sum_{k=1}^n\tau_k,
 \qquad A=N+|S|^2,\quad B=N+|T|^2.
$$
以各点均匀球面概率测度的乘积为参考，零场密度正比于
$$
       \exp\!\left(\frac{|S|^2+|T|^2}2\right)
       \underbrace{\left(1+A+B+\frac14 AB+S\cdot T\right)}_{W}.         \tag{1}
$$
因为 $|S\cdot T|\le (|S|^2+|T|^2)/2$，括号严格正。把 $|S|^2,|T|^2$ 展成常数项及异点点积，就得到上述系数性质。

取 $h_n>0$，要求 $h_n\to0$ 且 $\lambda_n=\sqrt n\,h_n\to\infty$。例如 $h_n=n^{-1/3}\log^2 n$。选一条单位轴 $e$，用 $X_U=e\cdot U$。以 $\langle\cdot\rangle_{x,y}$ 表示在 (1) 上加入指数 $x X_S+y X_T$。考察
$$
      F_n(r)=\frac{\langle X_S\rangle_{r,\lambda_n r}
                         -\langle X_S\rangle_{r,0}}r ,
$$
取零点连续值。有以下性质。

1. 每个 $F_n$ 都是实轴上的正定函数。
2. 在每个 $r\ne0$ 处，$F_n(r)$ 收敛到一个可解析延拓到原点的偶函数 $F(r)$，而 **$F(0)<0$**。对所有充分大的 $n$，径向核 $x\mapsto F_n(|x|)$ 在 $\mathbb R^2$ 上不正定。
3. 在实轴的分布意义下，
   $$
                           F_n\longrightarrow F+c\delta_0,\qquad c>0 . \tag{2}
   $$
   下面给出 $F(0)$ 和 $c$ 的闭式。
4. 对所有充分大的 $n$，存在非负同向场，使一个局部点和另一块中一个点的纵向协方差严格负。还存在一条场强射线使同一类纵向协方差在二维上不正定。

## 保持整个乘积锥的构造

所有复向量的点积均作双线性延拓。先看两个辅助源 $u,v$。置
$$
            P(u,v)=1+u^2+v^2+u\cdot v+\tfrac14 u^2 v^2 .             \tag{3}
$$
这里 $u^2=u\cdot u$。断言在
$\Re u_1>|\Im u'|,\ \Re v_1>|\Im v'|$ 时无零点。

取 $N-1$ 个 Hermite 矩阵 $\gamma_j$，满足
$\gamma_j\gamma_k+\gamma_k\gamma_j=2\delta_{jk} I$。例如在 $\mathbb C^{N-1}$ 的外代数上取与第 $j$ 个基向量作外乘的算子加其伴随。记阶数为 $d$，写
$$
        P_u=u_1 I+\mathrm i\sum_j u'_j\gamma_j,\qquad
        Q_u=u_1 I-\mathrm i\sum_j u'_j\gamma_j ,
$$
$v$ 同理。则
$$
 P_u Q_u=u^2 I,\qquad
 P_u Q_v+P_v Q_u=2(u\cdot v)I,\qquad
 (P_u Q_v)(P_v Q_u)=u^2v^2 I .
$$
令
$$
  \mathcal P=\operatorname{diag}(P_u,P_v),\qquad
  \mathcal Q=\operatorname{diag}(Q_u,Q_v),\qquad
  R=\begin{pmatrix}1&1/\sqrt 2\\1/\sqrt 2&1\end{pmatrix}\otimes I_d .
$$
有
$$
                  \det(I+\mathcal P R\mathcal Q R)=P(u,v)^d .          \tag{4}
$$
确实提出最右侧的 $R$，剩余矩阵的对角块为 $(2+u^2)I,(2+v^2)I$，两非对角块为 $(P_uQ_v-2I)/\sqrt 2,(P_vQ_u-2I)/\sqrt 2$。用上述关系计算两对角块的积减两非对角块的积，得到 $2P(u,v)I$，再乘 $\det R=2^{-d}$ 即为 (4)。

锥管内 $P_u,Q_u,P_v,Q_v$ 的 Hermite 部分都正定，因 $\sum_j y_j\gamma_j$ 在实 $y$ 时的平方为 $|y|^2 I$。故 $\mathcal P^{-1}+R\mathcal Q R$ 的 Hermite 部分也正定。这样 (4) 左侧不为零。

给每个真实球面点各自引入向量外场，写为 $a_i$ 和 $b_k$。将 (3) 乘以全部独立单点配分的积。对这个函数施行
$$
      \exp\!\left[
        \tfrac12\left(\nabla_u+\nabla_{a_1}+\nabla_{a_2}\right)^2+
        \tfrac12\left(\nabla_v+n^{-1/2}\sum_{k=1}^n\nabla_{b_k}\right)^2
          \right],                                                     \tag{5}
$$
最后置 $u=v=0$。所得函数有[波算子闭包](../../continuity/cone-heat.md#陈述)所给的多项式稳定逼近。具体地，把每个物理外场都写为 $(-\mathrm i x_0,x')$，以同一个 $s$ 作齐次化。此时 (3) 变成
$$
 s^4-s^2\big[Q(x)+Q(y)+x_0y_0-x'\cdot y'\big]+\tfrac14 Q(x)Q(y),
 \qquad Q(x)=x_0^2-|x'|^2 .
$$
$s\ne0$ 时的双曲性由刚才的无零点和实系数给出，$s=0$ 时由两个 Lorentz 二次型给出。在两个未来锥的乘积上最高项不消失。各真实球面点取[单点多项式](../../continuity/cone-source.md#单点逼近)。在 (5) 的指数里加上因子 $s^2$ 后，两个平方分别就是负波算子，方向是若干个相同向量的非负倍数直和，满足所引闭包的球条件。最后令 $s=1$，对两个辅助源作实边界特化。Hurwitz 定理排除零点，恒零的可能由下面的正密度排除。逼近的复紧收敛沿用[单点系数支配](../../continuity/cone-source.md#传到整个积分)，多乘的 (3) 及其全部偏导在紧集上有与逼近阶数无关的界。

为核对作用，先在全部真实点的球面积分内部做 (5)。源偏导 $\nabla_{a_i},\nabla_{b_k}$ 分别给相应自旋。故 (5) 产生指数 $\exp[(|S|^2+|T|^2)/2]$，另将 (3) 变为
$$
        \left.e^{(\Delta_u+\Delta_v)/2}P(u,v)\right|_{u=S,v=T}=W.
$$
这正是 (1)。因而该模型在任意点数下、对每个真实点单独改变向量场时，都有完整的乘积锥稳定性。

### 实轴正定

限制到第一轴后，所获实稳定逼近中的每个非零单项式都有偶数总次数。分别把两个局部点和另一块的时间变量专门化为窗口 $S$ 和 $\lambda_n T$ 的非负倍数。对每个固定 $0<t\le1$，取两个窗口为 $S,t\lambda_n T$，按[两窗口纵向正定核的行列式计算](../../dimer-hit/cubic/pencil-angle.md#纵向的正定核)，
$$
             r\longmapsto
          \operatorname{Cov}_{r,t\lambda_n r}(X_S,X_{t\lambda_n T})
$$
在实轴上正定。该计算只用两个时间变量的实稳定逼近及取实场时配分严格正。也可直接将逼近多项式按总次数齐次化，在正正交象限对角方向应用三元行列式表示，所得两个系数矩阵均半正定，和为单位阵。除以 $t$ 后在 $t\in(0,1)$ 上积分即得 $F_n$；除法后的函数在 $t=0$ 连续。

## 另一块的两种极限

令 $\mu$ 为两枚局部自旋按 $\exp(|S|^2/2)$ 单独重权后的概率律，$\nu_{n,y}$ 是另一块按 $\exp(|T|^2/2+yX_T)$ 单独重权后的概率律。写
$$
  m_n(y)=\nu_{n,y}(X_T),\qquad b_n(y)=\nu_{n,y}(B).
$$
在 $(x,y)$ 场下，局部两点律相对于 $\mu$ 的密度正比于
$$
    e^{x X_S}
        \left[(1+A)+b_n(y)(1+A/4)+m_n(y)X_S\right].                  \tag{6}
$$

在未重权的独立先验下，$T$ 弱收敛到协方差为 $I/N$ 的中心正态。对 $0\le v<N$，还有
$$
            \mathbb E e^{v|T|^2/2}\le(1-v/N)^{-N/2}.
$$
这是因为按球面偶矩逐项比较，$\mathbb E e^{w\cdot\tau_k}\le e^{|w|^2/(2N)}$。再用独立标准正态 $G$ 线性化，左侧等于 $\mathbb E e^{\sqrt v\,G\cdot T}$。所以对每个固定 $y$，可通过二次及线性重权，并有
$$
     m_n(y)\to\frac{y}{N-1},\qquad
     b_n(y)\to b_*+\frac{y^2}{(N-1)^2},\qquad b_*=N+\frac N{N-1}.      \tag{7}
$$

另一方面，对每个 $R<\infty$，所有充分大的 $n$ 和 $0\le y\le R\lambda_n$，
$$
                     m_n(y)\ge \sqrt n\, M_N(y/\sqrt n)\ge c_N y,       \tag{8}
$$
$M_N$ 是单个单位球面自旋的轴向均值。确实在只加 $yX_T$ 后，固定 $|T|=r$ 时 $X_T$ 的均值是 $r M_N(y r)$，关于 $r$ 不减。再按 $\exp(r^2/2)$ 重权只会增大总均值。第二个不等式由 $M_N'(0)=1/N$ 及 $R h_n\to0$ 得到。特别地，每个固定 $r\ne0$ 上 $b_n(\lambda_n r)\to\infty$，而 $|m_n|\le\sqrt{b_n}$。

## 磁化率下降

由 (6)–(8)，不施加另一块的场和施加 $\lambda_n r$ 这两种情况下，极限局部律分别是在下列两个旋转不变概率律上再按 $e^{r X_S}$ 重权，
$$
  \frac{d\mu_0}{d\mu}=\frac{1+A+b_*(1+A/4)}{C+D b_*},
  \qquad
  \frac{d\mu_\infty}{d\mu}=\frac{1+A/4}{D},
  \qquad C=1+\mu(A),\quad D=1+\mu(A)/4 .
$$
因此 $F(r)$ 是两者按 $r$ 倾斜后的 $X_S$ 均值之差除以 $r$，顺序为 $\infty$ 减 $0$。其在零点的延拓值为
$$
 \boxed{\quad
      F(0)=\mu_\infty(X_S^2)-\mu_0(X_S^2)
               =-\frac{3\operatorname{Var}_\mu(|S|^2)}
                        {4 N D(C+D b_*)}<0 .\quad}                    \tag{9}
$$
这里用了在旋转不变律下，固定 $|S|$ 时 $X_S^2$ 的条件均值为 $|S|^2/N$。这两个极限对每个固定点对读数的比较只涉及一个有限的局部重权。

若有无穷子列使 $F_n(|x|)$ 在平面正定，则对任意非负光滑紧支撑 $\phi$，
$$
      \iint_{\mathbb R^2\times\mathbb R^2}
        F_n(|x-y|)\phi(x)\phi(y)\,dx\,dy\ge0 .
$$
因为 $|F_n(r)|\le4/|r|$，可由支配收敛将 $F_n$ 换成 $F$，取支撑直径充分小的非零 $\phi$ 即与 (9) 矛盾。这也排除了每个更高维数的正定性。由实轴正定一节的积分表示，若每个被积函数都在平面径向正定，则积分也正定。故存在其中一条射线在平面不正定。另取固定且充分小的 $r>0$，由 $F_n(r)<0$ 得到某个 $t\in(0,1)$ 上的纵向协方差为负。每次都可利用两块各自的置换对称，从窗口改为一对点。

## 原点集中质量

令 $\sigma^2=\mu(X_S^2)$。由 (6)，局部场为零时
$$
        p_n(y):=\langle X_S\rangle_{0,y}
                 =\frac{\sigma^2 m_n(y)}{C+D b_n(y)}.
$$
因 $\partial_x\langle X_S\rangle_{x,y}\le4$，有
$$
             \left|F_n(r)-p_n(\lambda_n r)/r\right|\le8 .
$$
对 $r\ne0$ 减去的项趋于零，故有界余项作为分布收敛到 $F$。对任意紧支撑光滑试验 $\phi$，剩余项的积分为
$$
                \int_{\mathbb R}\phi(y/\lambda_n)
                                \frac{p_n(y)}{y}\,dy .
$$
若 $\operatorname{supp}\phi\subset[-R,R]$，由 (8) 及 $b_n\ge m_n^2$，在 $1\le |y|\le R\lambda_n$ 上 $|p_n(y)/y|\le C'/y^2$。在 $|y|\le1$ 上，这个商由 (7) 所用的一致指数矩和 $m_n(0)=0$ 一致有界。因此用 (7) 得到 (2) 中的质量
$$
    \boxed{\quad
       c=\int_{\mathbb R}\frac{\sigma^2}{N-1}
         \frac{dy}{C+D b_*+D y^2/(N-1)^2}
                =\frac{\pi \sigma^2}{\sqrt{D(C+D b_*)}}>0 .
           \quad}                                                     \tag{10}
$$

这样，正定性在一维确能与局部磁化率严格下降共存，即使每个真实点都具有单位球面长度、逐点锥管稳定性和完整内部转动对称。要从[普通中心的共端点判据](../../switch/spoke.md)排除这种情形，仍可利用真实模型的二体指数结构或格点条件。式 (1) 并不具有要求的二体指数形式。
