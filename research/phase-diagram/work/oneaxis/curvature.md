# 测地配对在短弧中点的矩阵导数估计

**研究推导，待复核。** [测地平方配对](geodesic.md)也有[欧氏读数](../centerstep/dissipation.md)所用的三阶导数预算。证明在两端的共同中点上进行。把同一中点密度写成两式，各用另一端的扩散作分部，相加时势的四阶导数只剩曲率交换子。两种逆矩阵都大时，这个交换子的主要部分有利。

## 结论及中点坐标

把[全部外接柱](../centerstep/dissipation.md#结论)的自旋保留在同一乘积流形 $\mathcal M$ 上。两图的密度 $e^{-V_\pm}$ 相对于均匀球面乘积，单点是单位 $S^{N-1}$，$N\ge3$。图的度数与边强一致有界，两图只有 $S$ 条边不同。以 $x_-,x_+$ 表从负端到正端的测地配对，两点在第 $i$ 个球面上距离 $2r_i$，置 $t_i=\tan r_i$。每点的对数密度梯度上界为常数，因而[测地分部 (2)](geodesic.md#分部权的抵消)给出
$$
                    r_i\le r_*<\pi/2
$$
且 $r_*$ 与图的大小无关。

令 $z$ 为逐点短弧中点，$p_i$ 为在 $z_i$ 指向 $x_{+,i}$、长度 $r_i$ 的向量。则 $x_\pm=\exp_z(\pm p)$，而且 $p=\nabla\psi$ 为光滑势的梯度。确实，由[中点插值](geodesic.md#交比)取全部 $\rho_i=0$，得从 $x_-$ 到 $z$ 是单射且微分可逆，故为光滑微分同胚。若负端对偶势为 $\phi$，取
$\psi(z)=\mathfrak c(x_-(z),z)-\phi(x_-(z))/2$。在 $x_-$ 处到中点的初速度是全弧初速度之半，所以求导时 $x_-$ 的导数项抵消。

各标架沿上述短弧平行移动。记 $B=\nabla p$ 为中点 Hessian，本页的 $B$ 不表示谱余项。令 $H,L$ 为逐点分块的正定矩阵，在径向与横向分别取
$$
           H_i=(1,r_i\cot r_i),\qquad L_i=(1,\sin r_i/r_i).
$$
在零处都取单位阵。由球面 Jacobi 场公式，置
$$
         E_\pm=H\pm B,\qquad C=H^{-1/2} B H^{-1/2},
                  \qquad D=4C^2(I-C^2)^{-1},
$$
则 $D_z x_\pm=L E_\pm$。为核对其与端点矩阵的关系，设
$D_0$ 为[端点混合 Hessian](geodesic.md#正则性与逐点微分)取负，在第 $i$ 点的径横值为 $1,2r_i/\sin(2r_i)$。有 $D_0^{1/2}L=H^{-1/2}$，故该处端点矩阵 $U$ 满足
$$
      U=D_0^{1/2}(D_z x_+)(D_z x_-)^{-1}D_0^{-1/2}
                  =(I+C)(I-C)^{-1}.
$$
所以 $C$ 就是端点的 Cayley 变换，$\|C\|_{\rm op}<1$，
$D=U+U^{-1}-2I$，$E_\pm\succ0$，且 $\|B\|_{\rm op}\le1$。写 $G_\pm=E_\pm^{-1}$，$\rho$ 为中点密度。以 $\mathbb E$ 表按 $\rho$ 平均。以下矩阵导数均为乘积流形的协变导数。

有与体积无关的常数 $c$，使
$$
  \boxed{\quad
   \mathbb E\sum_{a,b}(G_++G_-)^{ab}
                 \langle\nabla_a C,\nabla_b C\rangle_{\rm HS}
       \le c\,\mathbb E\big[\operatorname{Tr}D+|p|^2+S\big].
            \quad}                                                  \tag{1}
$$
此外 $\mathbb E\operatorname{Tr}D\le c(S+\mathbb E |p|^2)$，因为在不接改动边处[逐点分部 (3)](geodesic.md#分部权的抵消)原样适用，接改动边的 $O(S)$ 处则用有界场和有界 $t_i$。

## 两个分部算子

用 $\sigma=\pm1$ 标端点。对切向变量 $(z,p)$ 定义
$$
  F_\sigma(z,p)=\log\det L(p)-V_\sigma(\exp_z(\sigma p)).
$$
在 $F,H$ 的局部导数中，下标 $z$ 表保持 $p$ 平行的水平协变导数，下标 $p$ 为切空间内的普通导数。$H$ 的水平导数为零，因为每块只用 $p_i$ 和该球面的度量。记
$$
 \begin{split}
 q_\sigma&=F_\sigma(z,p(z))+\log\det E_\sigma=\log\rho,\\
 b_\sigma^k&=F_{\sigma,p_k}+\operatorname{Tr}(G_\sigma H_{p_k}),
 \qquad
 \mathscr L_\sigma f=G_\sigma^{ij}\nabla_{ij}f+
                                    \sigma b_\sigma^k\nabla_k f .
 \end{split}
$$
在坐标计算中重复指标求和，$i,j,k$ 在本节表示切空间标架指标。任意光滑实函数 $f$ 均有 $\mathbb E \mathscr L_\sigma f=0$。将 $\psi$ 变为 $\psi+\epsilon f$，则对应端点映射仍是微分同胚，只需固定有限图后取充分小的 $\epsilon$。端点密度拉回后的总量仍是一，而对数拉回密度的一阶导数就是 $\sigma\mathscr L_\sigma f$。取导即得。

置
$$
 \begin{gathered}
   \mathcal T=\sum_\sigma G_{-\sigma}^{ij}
    \operatorname{Tr}(G_\sigma\nabla_i E_\sigma G_\sigma\nabla_j E_\sigma),
    \qquad Z_{ijk}=\nabla_i B_{jk}-\nabla_k B_{ij},\\
   R_{\sigma,ij}
      =F_{\sigma,z_i z_j}+F_{\sigma,z_i p_k}B_{jk}
                +F_{\sigma,z_j p_k} B_{ik}
                +F_{\sigma,p_k p_l}B_{ik}B_{jl}.
 \end{gathered}
$$
$R_{\sigma,ij}$ 只需对称部分。于是
$$
                   \mathbb E\mathcal T
                      =\mathbb E(\mathcal R+\mathcal H),             \tag{2}
$$
其中
$$
 \begin{aligned}
 \mathcal R=\sum_\sigma\big[
       G_{-\sigma}^{ij}R_{\sigma,ij}
       +G_{-\sigma}^{ij}F_{\sigma,p_k}Z_{ijk}
       -\sigma b_{-\sigma}^k F_{\sigma,z_k}\big],\\
 \mathcal H=\sum_\sigma G_{-\sigma}^{ij}G_\sigma^{ab}
    \left[\sigma\nabla_{ij}B_{ab}
      +(H_{p_kp_l})_{ab}B_{ik}B_{jl}
      +(H_{p_k})_{ab} Z_{ijk}\right].
 \end{aligned}
$$
为核对，按 $\sum_\sigma\mathscr L_{-\sigma} q_\sigma$ 展开。一次微分为
$F_{\sigma,z_i}+b_\sigma^k B_{ik}+\sigma G_\sigma^{ab}\nabla_i B_{ab}$。
二次微分中，两个局部函数分别给 $R_\sigma$ 和 $H_{pp}$ 项，行列式给 $-\mathcal T$，余下为
$b_\sigma^k\nabla_i B_{jk}+\sigma G_\sigma^{ab}\nabla_{ij} B_{ab}$。
漂移项中含 $b_{-\sigma} B b_\sigma$ 的两项相消。含 $b_{-\sigma}\nabla B$ 的项把 $\sigma$ 交换后与前面的 $\nabla B$ 项并成 $G_{-\sigma}^{ij} b_\sigma^k Z_{ijk}$。没有交换两个不相同的水平导数；凡与 $G_{-\sigma}^{ij}$ 缩并者均可先取对称部分。

## 只含一份逆矩阵的项

有
$$
          \mathbb E\mathcal R
             \le c\,\mathbb E[\operatorname{Tr}D+|p|^2+S].           \tag{3}
$$
先从 $\mathcal R$ 中逐端减去
$$
           |\nabla V_\sigma(x_\sigma)|^2-\Delta V_\sigma(x_\sigma).
$$
每项均值为零。把 $\mathcal R$ 中的每份 $G_\sigma$ 替为 $I-\sigma B$，误差至多 $c(\operatorname{Tr}D+|p|^2)$。确实
$$
        G_\sigma=2I-E_\sigma+
                  (E_\sigma-I)G_\sigma(E_\sigma-I).
$$
$H-I$ 的迹范数至多 $c|p|^2$，最后正矩阵的迹也至多 $c(\operatorname{Tr}D+|p|^2)$。对含 $B$ 的平方项用
$\operatorname{Tr}(BG_\sigma B)\le c\operatorname{Tr}D$，这是由 $B=H^{1/2}C H^{1/2}$ 直接对角化 $C$ 得到。对含 $H-I$ 的平方项，用 $G_\sigma$ 在 $|C|\le1/2$ 部分经 $H^{-1/2}$ 合同后范数有界，在余下部分的迹至多 $c\operatorname{Tr}D$。所有被 $G_\sigma$ 缩并的系数矩阵算子范数一致有界，因为 $F_\sigma$ 是有界度邻边函数之和，$B$ 的算子范数至多一，$Z_{ijk}$ 和 $H_{p_k}$ 只在各指标属同一球面时可能非零且一致有界。

替换后只剩 $p,B$ 的光滑局部系数与若干至多三次的 $B$ 因子。详述其总误差。先把 $V_+$ 改为 $V_-$，包括前面减去的测试中相应的势。由有界度和只改 $S$ 条边，所用各阶局部导数的变化只在 $O(S)$ 个位置，故总变化至多 $c S$。即使有 $B$ 在左右相乘，局部变化矩阵的迹范数仍至多 $c S$。在两端势相同后，替换后的表达式对 $(p,B)\mapsto(-p,-B)$ 不变，因为两个端点交换。其常数项也为零，在 $p=B=0$ 处每一端都是 $-\Delta V+|\nabla V|^2$ 扣掉同一个值。

最后沿 $(\tau p,\tau B)$ 对 $0\le\tau\le1$ 作二阶 Taylor。对无显式 $B$ 的局部矩阵，零阶算子范数有界，一阶导数的 Hilbert–Schmidt 范数至多 $c|p|$，二阶导数的迹范数至多 $c|p|^2$。这是因为每条边只读两端，$r_i\le r_*<\pi/2$ 使所用有限阶导数一致有界，且每个位置只出现有界多次。$Z$ 与 $H_p$ 的单点缩并也满足这些界。对显式因子 $\tau B$，一次导数的 Hilbert–Schmidt 范数至多 $\|B\|_{\rm HS}$。在乘积迹中，把两次一阶导数用 Hilbert–Schmidt 配对，二阶导数用迹范数，其余因子用算子范数。因此全部余项至多
$c(|p|^2+\|B\|_{\rm HS}^2)\le c(|p|^2+\operatorname{Tr}D)$，得 (3)。

## 两份逆矩阵与球面曲率

下面证明逐点上界
$$
                   \mathcal H\le c(\operatorname{Tr}D+|p|^2).       \tag{4}
$$
取 $C$ 的正交归一特征向量 $e_a$，特征值 $\lambda_a\in(-1,1)$，令 $u_a=H^{-1/2}e_a$。则
$$
          Bu_a=\lambda_a H u_a,\qquad
          G_\sigma=\sum_a\frac{u_a u_a^{\mathsf T}}
                                  {1+\sigma\lambda_a}.
$$
在两项中分别将 $G_+$ 展开到 $u=u_a$，$G_-$ 展开到 $v=u_b$，权为
$[(1+\lambda_a)(1-\lambda_b)]^{-1}$。先算一个球面因子的贡献，以下在单点公式中 $u,v,p,H$ 指在该因子上的分量或分块，$Bu,Bv$ 则是先在全图作用再取该因子的分量。写
$$
 H_u(p)=u^{\mathsf T}H u,\qquad
 K(u)=|u|^2 p-(u\cdot p)u,\qquad
 A(u,v)=|v|^2 H_u(p)-(u\cdot v)\,v^{\mathsf T}H u .
$$
未乘权的单点贡献为
$$
 \begin{split}
    \Omega_{ab}={}&2[\lambda_a A(u,v)-\lambda_b A(v,u)]\\
        &+H_u''[Bv,Bv]+H_v''[Bu,Bu]\\
        &+\nabla_p H_u\cdot K(v)+\nabla_p H_v\cdot K(u).
 \end{split}                                                        \tag{5}
$$
这里的双撇号是关于 $p$ 的 Hessian。为核对曲率，取单位球惯例
$R(v,u)w=(u\cdot w)v-(v\cdot w)u$。在一张球面上直接对协向量 $p$ 计算
$$
   Z_{ijk}=[\nabla_i,\nabla_k]p_j
                  =\delta_{ij}p_k-\delta_{kj}p_i .
$$
所以 $v_i v_j Z_{ijk}$ 给 $K(v)$。两份四阶导数相减得到
$(\nabla_{vv}B)(u,u)-(\nabla_{uu}B)(v,v)$。先把内层导数和一个 Hessian 指标交换，例如
$(\nabla_v B)(u,u)=(\nabla_u B)(v,u)-|u|^2(v\cdot p)+(u\cdot v)(u\cdot p)$，
其中曲率项按各球面相加。再把剩下的两个导数作交换子。它在 $B$ 的两个指标上分别给
$-B(R(v,u)v,u)-B(v,R(v,u)u)$。合计为各球面上
$$
  2\big[|v|^2 u\cdot(Bu)-|u|^2 v\cdot(Bv)
       +(u\cdot v)\{u\cdot(Bv)-v\cdot(Bu)\}\big]
$$
之和。代入 $Bu=\lambda_a H u,\ Bv=\lambda_b H v$ 即得 (5)。

令 $r=|p|$，$\gamma(r)=(1-r\cot r)/r^2$。则
$$
 H_u=|u|^2-\gamma(r)\big(|u|^2r^2-(u\cdot p)^2\big),\qquad
       \gamma(r)=2\sum_{k\ge1}\frac1{\pi^2 k^2-r^2}.
$$
末式由正弦乘积取对数导数得到。因而 $\gamma,\gamma'\ge0$ 且 $H_u$ 关于 $p$ 凹。确实每个被减去的分式的分子是线性映射的范数平方，分母是正凹函数。将商写成 $2w\cdot Lp-|w|^2(\pi^2 k^2-|p|^2)$ 对 $w$ 的上确界，即见其凸性。因此 (5) 第二行非正。

第三行至多为 $-4\gamma K(u)\cdot K(v)$，因为 $\gamma'$ 项非正。由双二次齐性先取 $u,v$ 为单位向量。在线性无关时记它们的平面为 $\Pi$，夹角为 $\theta$。则
$$
 \begin{split}
       -4\gamma K(u)\cdot K(v)
           &\le\gamma|K(u)-K(v)|^2
             =\gamma\sin^2\theta\,|\operatorname{proj}_\Pi p|^2\\
           &\le\sin^2\theta\,\operatorname{Tr}_\Pi H
             = A(u,v)+A(v,u).
 \end{split}                                                        \tag{6}
$$
用到 $H=(r\cot r)I+\gamma pp^{\mathsf T}$。线性相关或有一个为零时直接连续延拓即可。特别，(5) 首行若用 $\lambda_a=-1,\lambda_b=1$，则首末两行之和非正。

现在恢复权和全部指标。单点量 $|A(u,v)|,|A(v,u)|$ 至多为 $c|u|^2|v|^2$。

* 若 $\lambda_a<-1/2,\lambda_b>1/2$，把首行与上述极端值比较，(5) 至多为
$c(1+\lambda_a+1-\lambda_b)|u|^2|v|^2$。乘回权后只剩两份单分母之和。
* 若至少一个特征值模长大于 $1/2$，且不在上一种情形，权已有一个因子至多二。由 (5)、(6) 即可按相同的单分母估计。
* 若两者模长都不超过 $1/2$，第三行按 $c |p|^2|u|^2|v|^2$ 上界。首行在交换 $a,b$ 后变号，权的差至多为 $c|\lambda_a-\lambda_b|$，故合计至多为 $c(\lambda_a^2+\lambda_b^2)|u|^2|v|^2$。

在前两种情形，单分母之和可用
$c[\lambda_a^2/(1-\lambda_a^2)+\lambda_b^2/(1-\lambda_b^2)]$
控制，因为至少一个特征值模长大于 $1/2$。每个球面处 $\sum_a |u_a|^2$ 按该球面分量计算至多是常数，固定 $a$ 时对各球面求全向量平方和也有固定上界。故以上估计对所有球面及 $a,b$ 求和给出 (4)。

## 回到导数

由 (2)–(4)，$\mathbb E\mathcal T\le c\,\mathbb E[\operatorname{Tr}D+|p|^2+S]$。两份 $G_\sigma$ 都有一致正下界，所以 $\mathcal T$ 控制两项
$\sum_{ij}G_{-\sigma}^{ij}\langle\nabla_i E_\sigma,\nabla_j E_\sigma\rangle_{\rm HS}$。
$H$ 及 $H^{-1/2}$ 的导数只由 $B=\nabla p$ 给出，它们在 $G_++G_-$ 下的导数平方均至多为
$c\operatorname{Tr}(B(G_++G_-)B)\le c\operatorname{Tr}D$。
再用 $B=\sigma(E_\sigma-H)$、$C=H^{-1/2} B H^{-1/2}$ 和 $\|B\|\le1$，即得 (1)。

## 球面上的有限谱段

取[随机分块](disperse.md#球面上可以直接使用的部分)的三维真格点图，包括两份图都保留的外接部分。记
$$
       X=S+\mathbb E\sum_i t_i^2,\qquad
       Y=S+\mathbb E\sum_i t_i^4 .
$$
对 $M\ge1$，有
$$
 \boxed{\quad
     \mathbb E\operatorname{Tr}
           \big[\mathbf1_{D\le M}\min(D^2,D)\big]
             \le c\min\{X,\ M^{3/5}X^{4/5}Y^{1/5}\}.
         \quad}                                                      \tag{7}
$$

只须补上[每行二次量 (3)](disperse.md#每行的二次量)的球面形式。令 $i$ 改指格点，$f_i=\sqrt{\operatorname{Tr}(C^2)_{ii}}$，即 $C$ 的第 $i$ 个切向块行的 Hilbert–Schmidt 范数。可以先光滑化为 $\sqrt{f_i^2+\epsilon^2}-\epsilon$。乘积联络保持各块，故由 (1)
$$
          \mathbb E\sum_i\langle\nabla f_i,(G_++G_-)\nabla f_i\rangle
                     \le cX.
$$
在[测地分部 (2)](geodesic.md#分部权的抵消)中取常权一，再乘 $f_i$。在两个端点都把 $f_i$ 视作经反向映射读到的同一个中点函数。对 $f_i$ 取导数时，因 $(D_z x_\sigma)^{-1}=G_\sigma L^{-1}$，$L$ 沿短弧径向为一，新增的项恰是
$$
      \tfrac12\mathbb E\,t_i\,
              \langle \nabla f_i,(G_+-G_-) e_i\rangle ,
$$
其中 $e_i$ 是只在该点非零、沿 $p_i$ 的单位向量，零位移处整项取零。两份新增项必须先相加。确实，
$$
    (G_+-G_-)(G_++G_-)^{-1}(G_+-G_-)
                        =\tfrac12 H^{-1/2}D H^{-1/2}.
$$
故新增项的绝对值求和至多为
$c\sqrt{X\,\mathbb E\sum_i t_i^2\operatorname{Tr}D_{ii}}\le c\sqrt{XY}$
，末步用[测地分部 (3)](geodesic.md#分部权的抵消)和改动处的有界量。原来的右侧在共同边上至多为 $c\sum_i\mathbb E f_i\sum_{j\sim i}(t_i^2+t_j^2)$，在改动附近只需再付 $c S$。由 Cauchy 及 $\sum_i f_i^2=\operatorname{Tr}C^2\le\operatorname{Tr}D$ 得
$$
       \mathbb E\sum_i f_i\operatorname{Tr}D_{ii}\le c\sqrt{XY}.
$$
于是[远段及谱截断](disperse.md#隔远的行列)按格点块求和，得 (7)。

如果 $Y=o(X)$ 而谱余项仍为二次量的固定比例，则对任意 $M=o((X/Y)^{1/3})$，在更大的 $D$ 特征值处必须保留二次量。本页未控制这个未截断的尾，也未给出 $Y$ 足够小的上界。
