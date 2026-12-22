# 三维有序相的纵向系数与 Wick 平方

三维最近邻单位球面铁磁，固定有限整数 $N\ge2$ 和固定有序逆温度 $\beta$。取纵轴 $T$，其余坐标组成 $z$，$M(h)$ 为沿 $T$ 加场 $h>0$ 的[体磁化](../../continuity/warm.md)，$m=M(0+)>0$，$\rho$ 为体刚度，$p$ 为每点体压强。置
$$
        A=m^2/\rho,\qquad \lambda=m/\rho,\qquad
                  d=\frac{N-1}{16\pi}\lambda^{3/2}.
$$
以下为研究证明，待复核。

## 结论

沿全体 $h\downarrow0$，
$$
 \boxed{\begin{aligned}
       M'(h)&\sim d/\sqrt h,\\
       M(h)-m&\sim 2d\sqrt h,\\
       p(h)-p(0)-mh&\sim (4d/3)h^{3/2}.
 \end{aligned}}                                                      \tag{1}
$$
特别地，[纵向下界 (4)](../../continuity/next-square.md#三齐次场的下界)取等。在 $h_R\ge0$、$R^2 h_R\to a\in[0,\infty)$ 时，$h_R=0$ 用磁化沿 $T$ 的纯态，有联合强 Schwartz 对偶依律收敛
$$
 \boxed{\begin{aligned}
   R^{-5/2}\sum_i z_i f(i/R)&\Longrightarrow \Phi(f),\\
   R^{-2}\sum_i(T_i-M(h_R))g(i/R)&\Longrightarrow
       -\frac1{2m}\sum_{\alpha=1}^{N-1}:\!(\Phi^\alpha)^2\!:(g).
 \end{aligned}}                                                      \tag{2}
$$
$\Phi$ 是独立同分量的中心高斯场，单分量协方差为 $A(-\Delta+\lambda a)^{-1}$。这里 $M(0)=m$。纵向没有额外独立场。

取 $a>0$，在 $x\ne0$ 的紧集局部一致还有
$$
    R^2\operatorname{Cov}_{h_R}(T_0,T_{\lfloor Rx\rfloor})
        \longrightarrow \frac{(N-1)\lambda^2}{32\pi^2}
                                 \frac{e^{-2\sqrt{\lambda a}|x|}}{|x|^2}.
                                                                    \tag{3}
$$
由 (1) 到 (2) 直接用[从正向指数矩回到零场 (4)](../../continuity/massless-square.md#结论)，因为其中的 $q_R(t)\to q_a(t)$ 对每个 $t>0$ 都成立。(3) 用[取等后的谱正则化](../../continuity/next-square.md#四取等与余项)，先在 $h^{-1/2}$ 处定标再换尺度。下面证明 (1)，只与一份二次测试配对，从而不需要在递增个数的块间传四点尾。

## 一　在每个小块扣掉横向平方

令 $R=h^{-1/2}$，固定 $0<\epsilon<1/4$，取 $n=\lfloor\epsilon R\rfloor\ge1$。对每个固定 $h$，取边长 $L$ 为 $n$ 倍数的环面，先令 $L\to\infty$。用边长 $n$ 的不交立方体 $B$ 铺满，写 $V=L^3$，$m(B)=\sum_B m_i$，$z(B)=\sum_B z_i$。在[平方根上界](goldstone.md)的证明中，将 $F=\mu(\sum_i T_i\mid z)$ 换成 $F-G$，其中
$$
                 G=-\frac1{2m}\sum_B\frac{|z(B)|^2}{|B|}.
$$
将证
$$
       \limsup_{h\downarrow0}\limsup_L
               \frac1{VR}\operatorname{Var}_\mu
                   \left(\sum_i T_i-G\right)\le C\epsilon.           \tag{4}
$$

确实在每个块上，$m_i\partial_{z_i}(F-G)=b_i+m_i\overline z_B/m$，其中 $\overline z_B=z(B)/|B|$。其块和为
$$
               b(B)+z(B)+\left(\frac{m(B)}{m|B|}-1\right)z(B).
$$
第一对之和的每个固定阶范数由[投影分部的抵消 (2)](force.md)至多为 $C_p n^2$。对第三项，条件 Jensen 给
$$
  \limsup_L\left\|\frac{m(B)}{|B|}-m\right\|_p
        \le C_p n^{-1/2}+|M(h)-m| .
$$
在环面先减全图平均用[高斯支配](torus.md#二块与全图之差)。固定正场时全图平均在各阶趋于 $M(h)$，由空间平移不变态唯一及经验 Gibbs 更新即可。由[平方根上界 (1)](goldstone.md)，右端至多 $C_p n^{-1/2}$。又 $\limsup_L\|z(B)\|_{2p}\le C_p n^{5/2}$。所以整个新块和的各阶范数上极限至多为 $C_p n^2$。

用[块常数的证明 (4)–(8)](goldstone.md#一分离块常数)，以 $n$ 作顶层。新好块系数 $\lambda_B$ 的各阶范数上极限至多 $C_p/n$。在好块内扣除 $m_i\lambda_B$ 后，所得零和源与原证明的零和源**完全相同**。故小块和、局部移动及电阻界全部沿用。坏块只多一个有界的 $m_i\overline z_B/m$，其概率至多 $Ce^{-cn}+Ch^{10P}n^3$，$P>1$。平均条件方差仍为 $O(V)$。合并得到
$$
     \limsup_L V^{-1}\operatorname{Var}_\mu\left(\sum_i T_i-G\right)
                   \le C(1+n+h^{-1}n^{-2})
$$
对固定 $\epsilon$ 和充分小 $h$ 成立，常数不依赖 $\epsilon$，即为 (4)。

## 二　只微分一份横向二点

由 (4)、Cauchy 和[有限尺寸方差上界 (2)](goldstone.md)，在 $\sqrt h M'(h)$ 中以 $G$ 替换两份总磁化中的一份，按所给极限次序的误差上极限至多 $C\sqrt\epsilon$。有限环面的磁化导数收敛由[正场压强的正规族](../../continuity/thermal-limit.md)得到，下面也给出局部读数的导数传递。

用一个横向坐标 $Y$，固定此处的 $B,n,R$，令
$$
           U_{R,L}(a)=R^{-5}\mu_{a/R^2}
                        \left[\left(\sum_{i\in B}Y_i\right)^2\right].
$$
由场微分，保持块及其大小不动，
$$
        \frac1{VR}\operatorname{Cov}_h\left(\sum_i T_i,G\right)
           =-\frac{N-1}{2m}\frac{R^6}{|B|^2}\,U_{R,L}'(1).            \tag{5}
$$

说明 $U_{R,L}$ 在 $a=1$ 的固定复邻域构成一致有界的全纯族。加场 $w/R^2$ 到 $B$ 中的 $Y$ 分量。在[两种荷源 (3)](../../continuity/cone-source.md#两个独立荷源及定向作用)取
$$
        p_i=(a-\mathrm i w\mathbf1_B(i))/(2R^2),\qquad
        q_i=(a+\mathrm i w\mathbf1_B(i))/(2R^2).
$$
在 $|a-1|+|w|<1/2$，每个 $\partial_{p_i}\log Z,\partial_{q_i}\log Z$ 的实部非负。事实上有限图有右半平面无零点的多项式逼近，每个单变量切片的对数导数为非负实部项之和，取极限即可。在 $(1,0)$，它们均为实且在 $[0,1]$ 内。沿复直线用半平面 Schwarz 界，在缩小的邻域内各导数模有统一上界。二者之差除以 $2\mathrm i$ 给 $Y_i$ 的均值，再对 $w$ 在零处取导数，得 $R^{-2}\sum_{j\in B}\mu_{a/R^2}(Y_iY_j)$ 的一致界。对 $i\in B$ 求和除以 $R^3$ 即可。同一论证用于齐次 $T$ 的均值给固定 $h$ 时磁化导数的传递。

故先在实 $a$ 的一个区间用局部收敛送 $L\to\infty$，再用[齐次弱场极限](../../continuity/crossover.md)或[位移概率律 (1)](../../continuity/warm.md)，两次都可传导数。实参数极限是
$$
    U_\epsilon(a)=\iint_{[0,\epsilon]^3\times[0,\epsilon]^3}
                \frac{A e^{-\sqrt{\lambda a}|x-y|}}{4\pi|x-y|}
                                                      \,dx\,dy .
$$
例如按位移概率求和，每个位移的配对数除以 $R^3$ 是两立方体交体积的一致逼近。

## 三　取出常数

由 (5) 及 $|B|/R^3\to\epsilon^3$，有
$$
  \limsup_{h\downarrow0}\left|\sqrt h M'(h)
                  +\frac{N-1}{2m}\epsilon^{-6} U_\epsilon'(1)\right|
                        \le C\sqrt\epsilon .
$$
对 $a$ 微分后核在 $x=y$ 处连续，$a=1$ 时为 $-A\sqrt\lambda\,e^{-\sqrt\lambda|x-y|}/(8\pi)$。令 $\epsilon\downarrow0$ 得
$$
        \lim_{h\downarrow0}\sqrt h M'(h)
                 =\frac{(N-1)A\sqrt\lambda}{16\pi m}=d .
$$
积分一次及两次分别给 (1) 的后两式。这里在固定有序点先取正场体极限，未交换有限图的零场与尺寸极限。
