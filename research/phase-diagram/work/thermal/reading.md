# 任意局部读数与一枚单腿的温度响应

三维最近邻单位球面，$N\ge2$，$J$ 为任意有序紧区间。取 $\beta\in J$，沿纵轴 $T$ 加正场 $h=R^{-2}$，用 $\mu_h$ 表示体量、$\nu_T$ 表示撤场选向态，$D=\partial_\beta$。$\alpha$ 表示一根标准内轴。沿用[局部全变差光滑性](restriction.md)，这里 $F$ 为固定有限支撑、任意绝对值至多一的实 Borel 函数。以下推导待复核。

## 结论

以 $F_x$ 表示平移。写
$$
    \Gamma_h(F,G;q)=\sum_x e^{\mathrm i q\cdot x}
                                      \operatorname{Cov}_h(F_0,G_x),
             \qquad L_{F,\alpha}(q)=h\Gamma_h(F,s^\alpha;q).
$$
取正交于 $T$ 的轴 $Y$，$\mathcal R_Y$ 是使 $T$ 方向转向 $Y$ 的全局旋转在测试上的导数，约定 $\mathcal R_Y Y_i=T_i$，$\mathcal R_Y T_i=-Y_i$。定义
$$
       c_{F,Y}(h)=\frac{\mu_h\mathcal R_Y F}{M},\qquad
       c_{F,Y}(0)=\frac{\nu_T\mathcal R_Y F}{m},\qquad
       c_{F,T}(h)=c_{F,T}(0)=0 .
$$
对可测函数，用推前律的旋转导数定义分子。则任取固定 $k\ge0$，$\epsilon>0$，在 $R|q|\le R^\delta$ 上，$\delta=\delta(k,\epsilon)>0$ 充分小，有
$$
 \boxed{\quad
       |D^k[L_{F,\alpha}(q)-c_{F,\alpha}(h) h Q_h(q)]|
                                   \le C_{k,\epsilon} R^{-1+\epsilon}.
 \quad}                                                            \tag{1}
$$
$Q_h$ 是一根横轴的二点谱。$x/R$ 属于不接触原点的固定紧集时，
$$
 \boxed{\quad
     D^k\operatorname{Cov}_h(F_0,s_x^\alpha)
          = R^{-1} D^k\big[c_{F,\alpha}(0) A Y_\lambda(x/R)\big]
                                     +O_\epsilon(R^{-2+\epsilon})
 \quad}                                                            \tag{2}
$$
其中 $A=m^2/\rho,\ \lambda=m/\rho$，$Y_\lambda(u)=e^{-\sqrt\lambda|u|}/(4\pi |u|)$。常数可依赖固定支撑，但不要求测试的光滑范数。

## 保留外部动量

用[任意窗口](restriction.md#不变性以外的读数)的证明，将 $U_F$ 换成
$$
                         U_F(q)=\sum_x e^{-\mathrm i q\cdot x}F_x.
$$
场微分后只在所加动量之和为 $q$ 时读数。该文 (2)、(6)、(7) 同样成立，支撑固定时，去掉与窗口大小有关的常数，所有温度阶数上有
$$
 \begin{array}{c|ccc}
     \mathcal I & |(D^k C_{\mathcal I})_j|&
                |(D^k P_{\mathcal I})_j|& |(D^k Q_{\mathcal I})_j|\\ \hline
     U_F(q)\text{ 单独} & R^{3/2} & R^2 & R^{5/2}\\
     U_F(q)\text{ 加至少一枚 }X & R^{1/2} & R^2 & R^{5/2}
 \end{array}                                                        \tag{3}
$$
各行右侧均省去 $C_\epsilon R^\epsilon$，$j\ge0$。$C,P,Q$ 是[带单腿的有限盒归一化](velocity.md#加一枚或两枚自旋)，与横轴谱 $Q_h$ 区分。这里只需在该文的实矩估计中保留所用模一相位，传递时以总动量 $q$ 的仿射平面为频率域。也可把 $q$ 看成原表中一枚固定的额外动量，(1) 型微分方程只对其余场腿计数，原来的增长界传递仅用各个 $1-hQ_b/M$ 非负。求 $h$ 导数时 $q$ 固定。对频率插值仍用[相对位置估计](motion.md#体量与插值规则)。

令 $E^F(H;q)=\mu_H U_F(q)/V$。标量微分恒等式
$$
      \mathcal V E^F(H;q)
        =-\frac hV \kappa(U_F(q),H_l^\circ)
                        -h\sum_{n<l}\sqrt n\,F^F_{U_F(q),X_n}
$$
也保持不变。在 $l\asymp R^{1-\delta}$ 时取任意固定次场波和温度微分，第一项由[大块估计 (7)](restriction.md#取出大块并返回原阶)至多 $C_\epsilon h R^{4+\epsilon}l^{-3}$，末项由 (3) 至多 $C_\epsilon h R^{1/2+\epsilon}\sqrt l$。故可取
$$
                |(D^k(\mathcal V E^F))_j|
                                 \le C_\epsilon R^{-1+\epsilon}.
                                                                    \tag{4}
$$
这里通过缩小 $\delta$ 吸收 $3\delta$ 的损失。

对 $\alpha$ 方向 $q$ 频率的一枚场波，$E^F_1=L_{F,\alpha}(q)$，所以[均值方向微分 (1)](motion.md#单位长度给出的微分)给出
$$
       (h\partial_h-1+L_{s^\alpha,\alpha}(q)/M)L_{F,\alpha}(q)
                         = M^{-1}(\mathcal V E^F)_1 .
                                                                    \tag{5}
$$
由 (4) 及[有序光滑性](smoothness.md#结论)右边的每个固定阶温度导数都至多 $C_\epsilon R^{-1+\epsilon}$。

## 非光滑测试的旋转

任一固定窗的自旋密度在各处可由窗内重采样的 Gibbs 核作用在外顶点边界分布上得到。核对窗内坐标及温度、场强的固定阶导数一致有界，测度部分用[全变差估计 (1)](restriction.md#结论)。因此推前律的旋转导数也满足同一撤场估计。特别
$$
   |D^k(c_{F,Y}(h)-c_{F,Y}(0))|
            + |h\partial_h D^k c_{F,Y}(h)|
                         \le C_\epsilon R^{-1+\epsilon}.
                                                                    \tag{6}
$$
对纵向零频由同一局部估计有 $|D^k L_{F,T}(0)|\le C_\epsilon R^{-1+\epsilon}$。横向全体转动则给 $L_{F,Y}(0)=M c_{F,Y}(h)$。

## 一阶零点与场积分

若 $L(R,q)$ 服从
$$
            (h\partial_h-a(h,q))L(R,q)=S(R,q)
$$
且 $a\ge0$，$L(R,0)=0$，$|S(R,q)|\le C_\epsilon R^{-1+\epsilon}$，则 $|L(R,q)|\le C'_\epsilon R^{-1+2\epsilon}$，这里假定有[频率插值](motion.md#体量与插值规则)所用的粗导数界，固定起点 $R_0$ 处 $|L(R_0,q)|\le C|q|$。确实 $S(R,0)=0$，高阶差商给出 $|S(R,q)|\le C_\epsilon R^{-1+2\epsilon} R|q|$，在 $R|q|\le1$ 使用即可。保持 $q$ 积分，在 $R|q|\le1$ 时整个积分均在此范围；在 $1<R|q|\le R^\delta$ 时超出的部分再花 $C_\epsilon |q|^{1-2\epsilon}$，故总损失中按需再计入一个 $\delta$，可预先缩小。若零频只是 $O_\epsilon(R^{-1+\epsilon})$，可先从 $L$ 减去该零频，方程右边增加 $(a(h,q)-a(h,0))L(R,0)$ 并减去 $S(R,0)$，$a$ 有界时同样适用。

先看纵向。令 $L=L_{T,T}$。$0\le L\le M$ 由谱非负和[单轴比较](../../../ising-to-o-n/work/continuity/last-axis.md)。由 (5) 及零频界应用上段即得 $L=O_\epsilon(R^{-1+\epsilon})$。对更高阶 $D^k L$ 逐次微分该式，左侧系数 $a=1-2L/M$ 在 $R$ 大时至少为 $3/4$，右侧各项都有同一衰减，按 $k$ 归纳即可。此时即使不用零频消失，直接从固定起点积分也够，因为沿途有 $(r/R)^{3/2}$ 的因子。回到任意 $F$，(5) 的纵向系数 $1-L/M$ 同样有此余地，得到 (1) 的纵向部分。

再看横向。在 (5) 从 $L_{F,Y}$ 减去 $c_{F,Y}(h) L_{Y,Y}$，得到差的同一方程。右侧多出的显式微分由 (6) 控制。差在原点为零，系数 $1-hQ_h/M$ 非负。该系数各固定阶温度导数至多为 $C_\epsilon R^\epsilon$，由[谱的温度导数 (3)](smoothness.md#结论)。对差取任意次 $D$，由低阶界逐次使用上述一阶零点的场积分，便得 (1)。

在 (1) 用[低频谱 (3)](smoothness.md#结论)及 (6)，再用[点值的三方向平滑](endpoint.md#频率与空间)，得到 (2)。这一步只需把反射差分的一端改成固定有界的局部读数，在远离原点的区域仍有同阶高阶差界。

## 继续走步的读数

沿用[一个远点](point.md#结论)的
$$
        L_h(x)=\beta\sum_{y\sim x}\mu_h(Y_0Y_x T_y),\qquad
        b_0=\nu_T(T_0T_{\mathbf e_1}-Y_0Y_{\mathbf e_1}).
$$
在同一非零缩放位置紧集，任意固定 $k\ge0$ 有
$$
      \boxed{\qquad
         D^k\left[\frac{L_h(x)}{K_h(x)}
                         -\frac{6\beta b_0}m\right]
                              =O_\epsilon(R^{-1+\epsilon}).
      \qquad}                                                       \tag{7}
$$
这是因为 $F=Y_0T_{\mathbf e_1}$ 的横向旋转导数均值在零场恰为 $b_0$，同时 $R K_h(x)$ 一致离零且有任意固定阶温度导数的一致界。特别在实配对图对该点的终止和继续两种标记数分别归一后，全部普通边副本数的第 $k$ 阶累积量之差，先取体量再撤场，趋于 $(\beta D)^k\log(m/(6\beta b_0))$，$k\ge1$。这里只对 $N\ge3$ 用[同号开链的严格正性](dissipation.md#正性与单点等式)；平面情形用相同来源的单点谐波下界与标签搬运也有 $b_0>0$。尚未得出右端导数沿有序分支的积分上界。
