# 给定反侧的平面外资料以后作局部磁平移

**研究推导，待复核。** 三维最近邻零场单位球面，固定有限 $N\ge3$，取[偶周期磁化率端点](../../continuity/endpoint.md)及该温度下的周期热力学极限。假设 W 和可积二荷纪录，取[磁链](../tensor/apply.md#结论)的共同子列。取两根实色 $Y,Z$，置
$$
    P=(Y+\mathrm i Z)/\sqrt2,\quad
    U=YY^\top-ZZ^\top,\quad
    D=D_U+\mathrm iD_{YZ},\quad K=2\alpha^2 G^2+K_0 .
$$
$Y,Z$ 同时表轴和磁场，$YZ$ 表两个对称矩阵单位之和。格点上 $P=(s_Y+\mathrm i s_Z)/\sqrt{g_R}$，$D=(s_Y+\mathrm i s_Z)^2/b_R$。本文的 $K$ 未假定饱和。

## 条件判别式

关于一张坐标面作镜射 $\theta$。取严格正侧的两个互异点 $x,y$，以及格点逼近。给定严格负侧一座固定紧盒中全部格点的真实自旋向 $(Y,Z)^\perp$ 投影，记资料为 $\mathcal C_R$，条件期望为 $\nu_R$。令
$$
   H_R=\nu_R(P(x)\overline{P(y)}),\qquad
   K_R=\nu_R(D(x)\overline{D(y)}).
$$
两个读数均非负。体积先趋无穷再取格距极限，以下 $\limsup_R$ 包含这个次序。有
$$
 \boxed{\begin{aligned}
     \limsup_R\mathbb E(K_R-4\alpha^2 H_R^2)_+ &=0,\\
     \limsup_R\mathbb E(H_R-G_{xy})^2 &\le h_x h_y ,
 \end{aligned}}                                                      \tag{1}
$$
其中 $h_x=G(x-\theta x)$，$G_{xy}=G(x-y)$。**没有**要求 $H_R$ 集中在 $G_{xy}$，也没有给条件图假设 W。可取包含所用负侧窗的任意固定盒。

记 $\mu_R$ 为给出分面真实自旋以后的正侧期望，在有限偶周期图连同相对层一起给定。严正侧任一读数 $V$ 都有
$$
      \mathbb E|\nu_R(V)|^2
         \le\mathbb E|\mu_R(V)|^2=\mathbb E[V\,\overline{\theta V}].
                                                                    \tag{2}
$$
取 $V=P(x)\overline{P(y)}-G_{xy}$，反射右边按分离四点的高斯公式趋于 $h_xh_y$。取 $V=D(x)\overline{D(y)}$ 则按同一平面分离四点得 $K_R$ 一致二阶上界。

## 两组近点

给定整数 $d\ge2$ 和足够小的 $\epsilon>0$，在距 $x$ 恰 $\epsilon$ 的位置取 $d$ 个互异点 $x_l$，在 $y$ 同样取 $y_l$。两组均在严格正侧且互不相交。取各自格点逼近。考虑随机多项式
$$
  F_R(t)=\nu_R\!\left[
     D(x)\overline{D(y)}
       \prod_{l=1}^d
         \left(1+\frac{t\,\overline{P(x_l)}}{dG(\epsilon)}\right)
         \left(1+\frac{t\,P(y_l)}{dG(\epsilon)}\right)\right].         \tag{3}
$$
每份条件记录上它是偶实多项式，所有根在虚轴上，允许恒零。给定平面外真坐标可用相应的负平方势钉住，仍有[两荷锥的稳定逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)。先对 $x,y$ 各作两次相反荷的固定微分，再对另外各位置作[一次截取](../tensor/coarse.md#平面标签的根式交换)。直接沿用[每处的反向平移](translate.md#各点从反方向平移)所用两步即可。平面旋转给偶性，各系数非负由再给定其余所有平面外坐标后角展开得出。这也证明了 $H_R,K_R$ 非负。

对任意固定 $d$，在先取格距、后送 $\epsilon\downarrow0$ 的二阶范数下，有逐系数逼近
$$
       F_R(t)=K_R+4\alpha^2 H_R t^2
                        +\alpha^2(1-1/d)^2 t^4+o(1).               \tag{4}
$$
为证，把右边各项中的 $\nu_R$ 提出，与左边括号内的相应系数相减。对每次差用 (2)。固定 $\epsilon$ 的反射乘积只需**分离点**，可直接取磁链极限。于是每枚真二荷按 $\alpha P^2+E_{\mathbb C}$ 计算，磁腿按高斯缩并，余项不与磁腿缩并。

每组新增点的磁腿与同组腿荷相同，不能互配。它们连向另一组、另一枚原点或镜射半边的各处时，都有一份趋零的 $1/G(\epsilon)$。其它配对均有界，因为新增腿连到本组原点的相反荷时，协方差恰约去 $G(\epsilon)$，而原点、镜射点之间的距离有正下界。故在每半边，各组新增腿只能连到本组原点的磁平方，每处最多两根。固定 $t^{2k}$ 项中，先在 (3) 消去两组数目不等的项，其条件期望由平面旋转为零。两组各一根时，每处有两个选择并留一根原磁腿，合计正是 $4\alpha^2 P(x)\overline{P(y)}$。各两根时，两个指定原腿的指派数在每处均为 $d(d-1)$，给常数 $\alpha^2(1-1/d)^2$。更高项消失。因两半边各自均可这样替换，差的反射平方趋零。这证明 (4)。

在任一 $(K_R,H_R)$ 的分布聚点上，(4) 与实根性的封闭给出
$$
             K_*(1-1/d)^2\le4\alpha^2 H_*^2 .
$$
具体可先对固定 $d,\epsilon$ 取联合聚点，再对 $\epsilon\downarrow0$ 取限，仍保持 $(K_*,H_*)$ 的同一边缘律。多项式在系数极限中有非零四次项，关于 $t^2$ 的判别式必须非负。令 $d\to\infty$ 即得所需逐份界。由 $K_R$ 的二阶上界，正部一致可积，故有 (1)。

## 线性化

记 $\Delta_{xy}=4\alpha^2G_{xy}^2-K(x-y)\ge0$。对任一 $\mathcal C_R$ 上的 $0\le F_R\le1$，有
$$
 \boxed{\quad
  \limsup_R\left|
  \mathbb E F_R\left[
      D(x)\overline{D(y)}-K(x-y)
         -8\alpha^2G_{xy}\big(P(x)\overline{P(y)}-G_{xy}\big)
                    \right]\right|
       \le\Delta_{xy}+4\alpha^2h_xh_y .
 \quad}                                                             \tag{5}
$$
确实在中括号取条件期望，写成
$$
         K_R-4\alpha^2 H_R^2
                         +4\alpha^2(H_R-G_{xy})^2+\Delta_{xy}.
$$
用 (1) 即得上界。无条件均值趋零，把 $F_R$ 换成 $1-F_R$ 即得下界。实性仍由条件平面反射成立。后文[排除整核饱和](short.md)只在 $\Delta=0$ 时使用 (5)。
