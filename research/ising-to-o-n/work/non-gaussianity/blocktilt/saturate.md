# 二点饱和时的条件二点和条件三点

**研究推导，待复核。** 采用[反向判别式](reverse.md)的三维最近邻零场单位球面、固定有限 $N\ge4$、偶周期磁化率端点及该温度的周期热力学极限。沿 W 和可积二荷纪录的共同子列取极限，磁核 $G$ 允许任意正 Yukawa 混合。额外假设整张二点核饱和
$$
        K=4\alpha^2G^2,\qquad K_0=2\alpha^2 G^2 .
$$
以下利用此时的**重根**。不把任一剂量下的不等式当作取等，也不要求倾斜以后的每份条件协方差集中。

## 结论

三根正交轴记作 $X,Y,Z$，余下的块为 $B$，记
$$
        U=YY^\top-ZZ^\top,\qquad S=YY^\top+ZZ^\top-2XX^\top .
$$
用 $\mathcal G_B$ 表全部空间中支在 $B$ 内的实对称无迹矩阵 $M$ 的余项 $E_M$ 生成的资料。下式按各位置分别配光滑紧支窗理解，$G_{xy}=G(x-y)$。有
$$
 \boxed{\begin{aligned}
   \mathbb E[E_U(x)E_U(y)\mid\mathcal G_B]&=\alpha^2 G_{xy}^2,\\
   \mathbb E[E_U(x)E_U(y)E_S(z)\mid\mathcal G_B]
                          &=2\alpha^3 G_{xy}G_{xz}G_{zy}.
 \end{aligned}}                                                      \tag{1}
$$
将 $E,\mathcal G_B$ 同时换成原张量 $D$ 及相应的 $D$ 资料，右边都乘二。特别，无条件下任意三个**对角无迹**方向 $M,L,H$ 都有
$$
     \mathbb E E_M(x)E_L(y)E_H(z)
                     =\alpha^3\operatorname{tr}(MLH)G_{xy}G_{xz}G_{zy}.
                                                                    \tag{2}
$$
当 $N=4$ 时 $B$ 只有一维，(1) 的条件为空。并未由 (2) 认定高阶矩也是一份磁平方。

## 初始重根

先令 $x,y$ 是严格负侧的互异点，给定正侧一座紧区中全部格点的 $B$ 块真自旋 $\mathcal C$。该区包含下文所有正侧窗及其一个邻域。取非负非零光滑紧支窗 $f$ 在正侧，$G(f,f)=1$，置 $p=G*f$。用 $tX(f)$ 换权，$X$ 也表该轴的磁场，记新律为 $\mathbb P_t$，$\nu_t$ 为给定 $\mathcal C$ 的条件期望。取
$$
       D=D_U+\mathrm i D_{YZ},\qquad
                 \mathcal E=E_U+\mathrm i E_{YZ}.
$$
$YZ$ 表两对称矩阵单位之和。先送热力学及格距，另送 $t\to\infty$。

在[反向判别式 (8)](reverse.md#转动纵场)取零势，给定块按[可见块](visible.md#三个保留的条件)取。于是
$$
          F_t(u,0)=\nu_t\!\left[D(x)\bar D(y)e^{uY(f)}\right]
$$
任一随机全纯函数聚点的常数项都在 $[0,4\alpha^2 G_{xy}^2]$ 内，一致可积且均值为右端。故极限几乎处处为确定函数
$$
       F(u,0)=e^{u^2/2}\alpha^2
                     \left(2G_{xy}+\tfrac{u^2}2p(x)p(y)\right)^2 .
                                                                    \tag{3}
$$
在常数项配任一非负有界的 $\mathcal C$ 测试 $\Psi$，先只读正侧有限个 $B$ 方向余项的有界连续函数。它可用 $B$ 自旋的真张量和局部磁平方逼近，先固定 $t$ 后去掉逼近。由[磁平方独立分解](../frequency/residual.md#等式)及 $B$ 与所取三轴正交，在固定 $t$ 的极限中配对给
$$
   \mathbb E[\Psi\,\mathcal E(x)\overline{\mathcal E(y)}]
                          =2\alpha^2 G_{xy}^2\,\mathbb E\Psi .       \tag{4}
$$
这里及下文带余项的跨面点值可先平滑，再在各自一侧撤去平滑，见[两点移动](mirror.md)。因 $Y,Z$ 旋转，换成两枚 $E_U$ 时除以二。

## 一种只需单侧的变化

令 $v\ge0$ 为正侧光滑紧支势。取对角无迹矩阵 $M$，在 $Y,Z$ 上同为 $a$，在 $X$ 上为 $b$。在原格点单位中放
$$
   J_{M,t}=D_M(v)-\alpha t b X(vp)
                              +\frac{\alpha t^2 b}2\int v p^2 ,
   \qquad
   F_t(u,\lambda)=\nu_t\!\left[D(x)\bar D(y)
                               e^{uY(f)-\lambda J_{M,t}}\right].
                                                                    \tag{5}
$$
在 $\lambda$ 实且 $\lambda(b-a)\ge0$ 时，给定 $\mathcal C$ 后 $J_{M,t}$ 的二次部分只余 $(b-a)$ 乘 $X$ 轴真平方和及常数。一次项仍为平面外实场。因此对每份记录，$F_t(\cdot,\lambda)$ 为实系数偶整函数，零点只能在虚轴，或恒零。用[两荷锥](../../continuity/cone-source.md#两个独立荷源及定向作用)在 $x,y$ 分别微分两枚反向荷，给定的坐标仍可用负二次项钉住。反射 $Y$ 及 $Z$ 或平面角展开给偶性和实系数。

以下可在 $u$ 的任意固定复盘和 $\lambda$ 的充分小复盘同时取函数极限，并对 (5) 和其一次导数取均值。说明所需的紧性和一致可积性。$J_{M,t}$ 在每个固定 $t$ 的格距极限中恰还原成零场 $D_M(v)$，由高斯平移 $X\mapsto X+tp$ 及张量平移可见。格点上有[小剂量的真指数矩 (2)](../radiallaw/charge.md#结论)，固定窗用有限盒覆盖和 Hölder 即可。因此先选充分小的 $\lambda$ 盘，再对固定 $t$ 用磁指数界和真指数界取极限，得到
$$
 \sup_{t\ge1}\limsup_R
    \mathbb E_t \exp\big(C|Y(f)|+c|J_{M,t}|\big)<\infty
$$
对任意固定 $C$ 和充分小的 $c>0$ 成立。固定 $t$ 时换回零场的二阶密度上界也成立，常数此时可依赖 $t$。

以正侧全部自旋和分面的资料先对点积取预测。[两点移动 (1)](mirror.md#归一后的点值)中取 $d=d'=0$，上面的正指数包络归一化后即为该处所需密度，分母至少一。故 (5) 在上述复盘上按上确界范数，可以一致地在一次均值中用两份固定平滑的张量替换，误差随平滑尺度趋零。取定平滑时，$Y,Z$ 张量的各固定阶矩在格距极限中与 $t$ 无关，再用条件 Jensen 和上述指数界可得略高于一次的矩上界。于是紧盘上的上确界一致可积，Cauchy 估计及紧集上的正规族给所称结论。所用的格距上极限只须固定平滑后再送 $t$，取实现迭代极限的对角列时可保留所需的可数批平滑和矩界。

令
$$
                    q=2\sqrt{G_{xy}/(p(x)p(y))}.
$$
在任一聚点中 (3) 在 $u=\mathrm i q$ 处有二重根。对允许的实 $\lambda$，无虚轴外零点的性质由 Hurwitz 定理保留，先用可数稠密剂量再取连续极限。实函数 $s\mapsto F(\mathrm i s,0)$ 在 $q$ 有非退化极小值零。因此
$$
 \begin{cases}
             \partial_\lambda F(\mathrm i q,0)\le0,& b>a,\\
             \partial_\lambda F(\mathrm i q,0)=0,& b=a,\\
             \partial_\lambda F(\mathrm i q,0)\ge0,& b<a .
 \end{cases}                                                        \tag{6}
$$
确实在 $q$ 的小圆盘里恰有两个零点计重数，允许的实剂量充分小时两点仍须为实 $s$。若在允许方向的一阶变化严格向上，则由 Taylor 公式和正的二阶导数，整个实小区间内函数严格正，矛盾。

## 算出一阶变化

以 (4) 的 $\Psi$ 配 (6)，在任一共同极限中有
$$
 \begin{split}
 e^{q^2/2}\mathbb E[\Psi\,\partial_\lambda F(\mathrm i q,0)]
       ={}&4\alpha^3 a\, G_{xy}(GvG)(x,y)\,\mathbb E\Psi\\
         &-\mathbb E\!\left[\Psi\left(
              \mathcal E(x)\overline{\mathcal E(y)}
                             -2\alpha^2G_{xy}^2\right) E_M(v)\right].
 \end{split}                                                        \tag{7}
$$
这里 $\Psi$ 在逼近时用实际的 $\mathcal C$ 资料。因其一致有界，上一节的一致可积性允许同时取限。

为证，配 $\Psi$ 后在 (5) 中撤去条件平均。固定平滑后先取格距，作纵场平移。$J_{M,t}$ 变为零场 $D_M(v)$，其它各项只用未动的 $Y,Z$ 和余项。再去平滑，右边的点值可用真面反射平方定义。设
$$
      H_\lambda=G(I+\lambda\alpha a v G)^{-1},\qquad
      P_\lambda=(H_\lambda f)(x)(H_\lambda f)(y).
$$
高斯二次型换权后，撇开共同的磁配分及横磁一次源的指数，(5) 配 $\Psi$ 的积分就是
$$
 \begin{split}
  &\alpha^2
    \left(2H_\lambda(x,y)^2+2u^2 H_\lambda(x,y)P_\lambda
                                       +\tfrac{u^4}4 P_\lambda^2\right)
                                  \mathbb E[\Psi e^{-\lambda E_M(v)}]\\
  &\hspace{22mm}+
            \mathbb E[\Psi\,\mathcal E(x)\overline{\mathcal E(y)}
                                                   e^{-\lambda E_M(v)}].
 \end{split}
$$
磁平方和一枚余项的混合项为零，由未倾斜的 $Y,Z$ 颜色对称性作用在余项上即可。代 $u=\mathrm i q$，(4) 使此和在零剂量为零。故共同因子只须取零剂量值 $e^{-q^2/2}$。第一行括号在零剂量为 $-2G_{xy}^2$，对 $P_\lambda$ 的偏导数为零，对 $H_\lambda(x,y)$ 的偏导数为 $-4 G_{xy}$。用 $H'_0=-\alpha a GvG$ 即为 (7)。

先选 $M$ 在三根轴上均为一，在 $B$ 上为常数，取 $\Psi=1$。由 (6) 等号和 (7)，得
$$
          \mathbb E E_U(x)E_U(y)E_M(v)
                            =2\alpha^3 G_{xy}(GvG)(x,y).
$$
对角无迹矩阵的三线性颜色式只能是 $\operatorname{tr}(MLH)$ 乘一份核。这可按三个对角指标相等与否分类，同时置换基底不改变系数，三个迹为零即得。现有 $\operatorname{tr}(U^2 M)=2$，故得 (2)，先在所述隔面支撑成立。

再取 $M=S$。此时 $a=1,b=-2$。由 (6) 导数非负，而 (2) 使 (7) 在 $\Psi=1$ 时为零。因此导数几乎处处为零。对一般 $\Psi$，$\mathbb E[\Psi E_S(v)]=0$，只用三轴内旋转。由 (7) 得第二个条件等式，限于 $v$ 与 $\Psi$ 同在正侧。此处单侧变分有效的原因是无条件三点已由另一份允许双向变化的矩阵固定。

## 解除支撑限制

先对正侧有限个被动余项窗的多项式取 $\Psi$，用高矩截断放开。由[任意颜色的分离核](../polar/all.md#双平滑恒等式)，每个固定阶的张量全矩在互异位置构形上实解析，磁平方也如此，独立性逐阶相减给出余项的同一性质。因此从具有正间隙的开集延拓至三维全部互异构形。重合面没有附加项，用该页的小格去对角及磁平方的同一估计即可，$G^2$ 局部可积。于是 (2) 及 (1) 的多项式配对在任意支撑上成立。各固定表有近零指数矩，由唯一性可改用任意有界可测测试，再按有限表生成的资料延拓。

最后 $Q_U,Q_S$ 仅使用三根主动轴的高斯磁场，与被动磁场及整组余项独立。它们的二点和三点由 Wick 缩并各给出 (1) 的右端，单点均值为零，$\mathbb E[Q_U Q_S]=0$。故与 $E$ 相加后得到所称 $D$ 版本。
