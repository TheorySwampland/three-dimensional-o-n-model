# 余模式取到收缩边界时的任意层主空间

**研究推导，待复核。** 取[逐点固定主磁参数](pinpoint.md)的三维最近邻零场单位球面、固定有限 $N\ge3$、偶周期磁化率端点的周期热力学极限、W 和可积二荷纪录及共同子列。以下去掉[任意临界主空间](subspace.md)中对余模收缩的严格性要求。还把[固定层数的临界报告](replica.md)推广到实数阶及确定的磁源参数。

## 一致的高斯包络

用[主模式局部极限 (1)](pinpoint.md#主模式局部极限)的记号。置 $h=u/\eta$，有
$$
       f_R(h)=\mathbb E e^{B+h\cdot(M+M')-|h|^2}
                            \lesssim e^{-c|u|^2}\qquad(u\in\mathbb R^N).
                                                                    \tag{1}
$$
确实[差模式估计 (4)](pinpoint.md#独立实场图的指数矩)给
$$
                f_R(h)\lesssim g_R(u):=
                     \mathbb E e^{W-|\overline M-u/\eta|^2/2}.
$$
$g_R$ 有一致的全空间上界和一阶导数上界。另有 $\int e^{a|u|^2}g_R(u)\,du\lesssim1$，其中 $a>0$ 固定充分小。先在 $e^W$ 律下给 $\eta\overline M$ 加独立的协方差 $\tau I$ 高斯即可，主模用[真正全耦合处的小指数矩](../onset/tail.md#用全耦合处理余尾)，归一用 $\eta^N\mathbb E e^W\lesssim1$。若 $g_R(u)=b>0$，半径 $c_1 b\le1$ 的球内 $g_R\ge b/2$，其中 $c_1$ 固定。于是 $b^{N+1}\lesssim e^{-a|u|^2/2}$，得到 (1)。

## 任意主模式二次型

用 $m\ge2$ 层，$M,X$ 分别是主模式和余模式的直和。允许实对称 $S$ 在各层之间作任意空间、颜色的混合，$S_{ii}=0,\ \|S\|\le1$。$T$ 为[余协方差夹心](fock.md#主模以外的任意收缩) $\mathcal K^{1/2} S\mathcal K^{1/2}$ 的平方范数极限。取固定实对称 $C\preceq I$ 作用在主空间，各层主坐标映射为 $\pi_i$。令 $V=\ker(I-C)$，$d=\dim V$，则
$$
 \boxed{\quad
    \lim_R\eta^d\mathbb E e^{(M^{\mathsf T} C M+X^{\mathsf T}S X)/2}
     =\frac{\det{}_{V^\perp}(I-C)^{-1/2}\det{}_2(I-T)^{-1/2}}
                   {(2\pi)^{d/2}}\int_V\prod_i\mathcal L(\pi_i u)\,du .
      \quad}                                                       \tag{2}
$$
这里不要求 $\pi_i V$ 的维数和满足任何等号，允许在每个点作有号收缩。主模与余模间未加交叉作用。

事实上，对任一 $A\prec I$ 和 $h=(h_i)$，取
$$
 J_A(h)=\mathbb E e^{h\cdot M-|h|^2/2+
                    ((M-h)^{\mathsf T} A(M-h)+X^{\mathsf T}S X)/2}.
$$
若 $A$ 在严格次临界紧集内，且 $A$、$\eta h$ 均有极限，分别仍记为 $A$ 和 $u$，则
$$
 \begin{aligned}
       J_A(h)&\lesssim e^{-c|\eta h|^2},\\
       J_A(h)&\longrightarrow
          \det(I-A)^{-1/2}\det{}_2(I-T)^{-1/2}\prod_i\mathcal L(\pi_i u).
 \end{aligned}                                                      \tag{3}
$$
取 $0<r<1,\ rI-A\succ0$，独立实高斯 $z,c$ 的协方差为 $rI,rI-A$，再取[联合圆复高斯](fock.md#一个有限维的复高斯估计) $Z$，使 $\mathbb E ZZ^{\mathsf T}=S,\ \mathbb E ZZ^*=I$，独立于 $z,c$。用[全纯报告 (4)](radial.md#单层全纯报告) $\Phi_{R,h_i,c_i}$，按[高斯积分](subspace.md#主模的任意临界子空间)有
$$
     J_A(h)=\mathbb E_{z,c,Z} e^{|z|^2/2+\mathrm i c\cdot z}
                              \prod_i\Phi_{R,h_i+z_i,c_i}(Z_i).
$$
每个报告在本层圆复高斯上的二次范数至多为 $f_R(h_i+z_i)^{1/2}$，且有[逐点强收敛](pinpoint.md#位置余量的完整报告)。逐层换成极限函数，费用用[联合高斯收缩 (2)](fock.md#一个有限维的复高斯估计)，不必给 $S$ 留出余量。(1) 与 $r<1$ 给可积上界和 (3) 第一行。用有限模式逼近，再作高斯积分如[原收缩计算](fock.md#同时收缩和求导)，得到 (3) 第二行。

(2) 取 $A=C-\Pi_V$，对 $\Pi_V M$ 的正平方直接用实高斯积分线性化。因为 $A$ 在 $V$ 为零，左端未取极限时就是 $(2\pi)^{-d/2}\int_V J_A(u/\eta)\,du$。由 (3) 即得所需等式。

特别，对任意[沿层边取正交旋转的网络](fock.md#旋转的错位)，$V$ 由各闭路旋转积的共同不动子空间决定。即使只有一根共同方向、每条边都不衰减且有任意多个独立环，(2) 也给精确主项。空间收缩只需双向保持 $v$，无需逐项非负。

## 趋向临界的主特征值

允许 $C=C_R\to C_*$，仍有 $C_R\preceq I$。取趋向一的全部特征值 $\lambda_j$，总数 $d$，相应正交单位列为 $p_j$。沿子列置
$$
       r_j=(1-\lambda_j+\tau)^{1/2},\qquad
       \eta/r_j\to a_j\in[0,1],\qquad p_j\to p_j^*,
              \qquad V_*=\ker(I-C_*).
$$
将 (2) 的归一系数换成 $\prod_{j=1}^d r_j$，右边行列式用 $C_*,V_*$，积分改成
$$
      \int_{\mathbb R^d}
          e^{-\sum_j(1-a_j^2)u_j^2/2}
           \prod_i\mathcal L\left(\pi_i\sum_j a_j p_j^* u_j\right)du .
                                                                    \tag{4}
$$
确实取 $A=C_R-\sum_j\lambda_j p_jp_j^{\mathsf T}$，对各正平方用高斯积分，令 $h=\sum_j(\sqrt{\lambda_j}/r_j)p_j u_j$，主积分就是 $J_A(h)$ 乘以
$(2\pi)^{-d/2}\exp\{-\sum_j(1-\lambda_j)u_j^2/(2 r_j^2)\}$。由 (3)，两项相乘后各方向有共同高斯尾，直接取极限。不需要各个临界方向以同一速率到达。

## 任意实数阶的报告

取实数 $2\le p<\infty$，$0<\lambda\le1/(p-1)$，$\beta\ge0$ 均固定。现只用单层，$h=u/\eta$。记 $w$ 为余模式的标准实高斯，律为 $\gamma$。有
$$
 \begin{aligned}
    F_R(u,w)&=\mathbb E\exp\big\{h\cdot M-|h|^2/2-\beta |M-h|^2/2
                         +\sqrt\lambda\, w\cdot X-\lambda\|X\|^2/2\big\},\\
    F_*(u,w)&=(1+\beta)^{-N/2}\mathcal L(u)L_{\lambda,\perp}(w).
 \end{aligned}
$$
则
$$
    \boxed{\quad
      \sup_{u\in\mathbb R^N}\|F_R(u,w)-F_*(u,w)\|_{L^p(d\gamma)}
         \ +\ \|F_R-F_*\|_{L^p(du\,d\gamma)}\longrightarrow0 .\quad}  \tag{5}
$$
$L_{\lambda,\perp}$ 用[余高斯乘积](replica.md#强收敛)。若 $\lambda=\beta=1/(p-1)$，$F_R$ 即[完全图报告](replica.md)中把 $m$ 换成 $p$ 后的函数。

确实 $F_R$ 是同一 $\beta$ 下取 $\lambda=1$ 的函数在 $w$ 上作用 Ornstein–Uhlenbeck 半群 $P_t$，$e^{-t}=\sqrt\lambda$。极限关系相同，先看有限前缀即可。高斯超收缩给 $\|P_t f\|_p\le\|f\|_2$。故用[逐点余报告 (5)](pinpoint.md#位置余量的完整报告)即得第一项，(1) 对 $\lambda=1$ 的报告给二次范数的高斯包络，故也得第二项。

为说明所用常数，有限维先取有正底的光滑有界正函数 $f$，导数有界。高斯分部积分给
$$
  \operatorname{Ent}_\gamma(g)=
     \int_0^\infty\!\int
                  \frac{|\nabla P_t g|^2}{P_t g}\,d\gamma\,dt
       \le\tfrac12\int\frac{|\nabla g|^2}{g}\,d\gamma .
$$
不等号由 $\nabla P_t=e^{-t}P_t\nabla$ 和 Cauchy。取 $v=P_t f,\ r=1+e^{2t}$。对 $\log\|v\|_r$ 求导再乘 $r^2\int v^r d\gamma$ 得到
$$
       r'\operatorname{Ent}_\gamma(v^r)
              -r^2(r-1)\int v^{r-2}|\nabla v|^2\,d\gamma\le0 .
$$
因此 $r(0)=2,\ r(t)\ge p$ 给所述超收缩。取模并在二次均值中逼近，就可用到任意二次可积函数及可数高斯列。
