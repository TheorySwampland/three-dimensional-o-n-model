# 一般移心路径上的伸缩项

**固定共形聚点上的推导，待复核。** 用[去掉旋转方向](cartan.md)、[端项对外微分的公式 (5)](direction.md#外微分的两个来源)和[半空间深度测试](../sampling/depth.md)。若用共形群上另一条路径连接两档伸缩，可以逐点求出主项。在北半球内的任意这类路径上，旋转平均使两枚推进输入的无迹项消失。三枚推进输入的项给出一个全导数，恰好留下两档深度的差。不能仅靠把伸缩分解成平移、特殊共形等运动而消去它。

## 三形式的相对投影

用 $\mathfrak k$ 表固定原点及无穷远的转动，$M_i$ 为轴转动。取 $\mathfrak l=\operatorname{span}\{B_i,L_a\}$ 为水平，使用[保球分次](cartan.md#保球子群的四个分量)，$L_0=-D,\ L_i=C_i$。在[垂直分次](cartan.md#相对四形式)中写 $A^{[i]}$ 表恰好有 $i$ 枚旋转输入的部分，$\kappa$ 是限制在 $\mathfrak k$ 为单位体积 $\nu$ 的 Cartan 三形式。以下投影均先在右侧按 $K=SO(3)$ 平均。平均后仍用原来的字母。

把[四形式的线性操作](cartan.md#相对四形式)记为 $\mathcal P_4$，对未闭形式也沿用它。即先从 $A^{[3]}=\nu\wedge\theta$ 取 $\theta$，减去 $\kappa\wedge\theta$，再以垂直一次到二次的同构 $d_{\rm v}$ 对余项的垂直二次部分取逆，减去该逆的全外微分，最后只留水平部分。

三形式 $\pi$ 的相应投影 $\mathcal P_3$ 定义为先从 $\pi^{[3]}=q\nu$ 取标量 $q$，令
$$
          \mu=d_{\rm v}^{-1}(\pi-q\kappa)^{[2]},\qquad
      \mathcal P_3\pi=(\pi-q\kappa-d\mu)^{[0]} .
$$
有严格等式
$$
                      \mathcal P_4 d\pi=d\mathcal P_3\pi .          \tag{1}
$$
确实 $\pi=q\kappa+d\mu+b+\mathcal P_3\pi$，$b$ 只有一枚垂直输入。$d(q\kappa)=-\kappa\wedge dq$ 被第一步全部扣掉，$db$ 被第二步全部扣掉，$\mathcal P_3\pi$ 的外微分相对。这里没有对 $\pi$ 另加闭合条件。

置 $u=(\mathcal P_3\pi)(B_1,B_2,B_3)$，$\beta_{ia}=(\mathcal P_3\pi)(B_j,B_k,C_a)$，其中 $(i,j,k)$ 为正向循环，$a=1,2,3$。具体有
$$
 \begin{aligned}
          u&=\pi(B_1,B_2,B_3)-\sum_{\rm cyc}\pi(M_j,M_k,B_i),\\
     \beta_{ia}&=\pi(B_j,B_k,C_a)-\pi(M_j,M_k,C_a).
 \end{aligned}                                                       \tag{2}
$$
因为 $[\mathfrak k,\mathfrak k]\subset\mathfrak k$ 且 $\mathfrak k$ 与水平正交，$\kappa^{[2]}=0$。另外 $\kappa(B_1,B_2,B_3)=\kappa(B_j,B_k,C_a)=0$，可用 $[B_j,B_k]=-M_i$。纤维上作用为右不变形式的微分，所以 $\mu(M_i,X)=\pi(M_j,M_k,X)$ 对水平 $X$ 成立。在三个水平输入上 $d\mu$ 只取括号的垂直部分。两枚推进给 $-M_i$，一枚推进和一枚 $C_a$ 则没有垂直部分。由此得 (2)。

## 任意共形路径的首项

用[球面坐标](cartan.md#球外点态的记号) $y=(y_0,y')\in S^3$，北极 $o=(1,0,0,0)$，取 $h=h_\tau\in G$ 为一条光滑路，$V=\dot h h^{-1}$ 是当前速度的李代数元。记
$$
       c=h o=(c_0,c'),\qquad \lambda=\lambda_h(o),\qquad
               \ell=c_0/\lambda,\qquad \dot c=V(c).
$$
$\lambda$ 是圆度量下的长度比例。用[深度测试的缩小四形式](../sampling/depth.md#同一份四形式再缩小) $\gamma^\sigma$，$\gamma$ 对 $\mathfrak k$ 相对，$0<\sigma\le 1/4$。置
$$
     A_\tau(X)=V_h\gamma^\sigma(\operatorname{Ad}_{h^{-1}}X),
       \qquad \pi_\tau=\iota_V A_\tau,\qquad G_0=\gamma(\xi).
$$
这里写 $X$ 代表全组输入，$V_h$ 为真场作用。$G_0$ 是 $K$ 不变的局部标量。Cartan 公式和 (1) 给
$$
    \frac{d}{d\tau}\mathcal P_4 A_\tau
        =d\mathcal P_3\pi_\tau+\mathcal P_4\iota_V d A_\tau .        \tag{3}
$$
末项对下述多项式参数仍为指数小量。

先对 $\pi_\tau$ 按 (2) 取所列线性组合，暂不作 $K$ 平均，记所得为 $u^*,\beta^*$。记 $\phi=\operatorname{div}_{\rm round}V(c)/3=\dot\lambda/\lambda$。则
$$
 \boxed{\begin{aligned}
      u^*&=-\frac{\partial_\tau(\ell^3)}{24\sigma^3}
                          V_{hD_\sigma}G_0
                            +\sigma^{-2} V_{hD_\sigma}E,\\
     \beta^*_{ia}&=
          \frac{(c_0^2\phi-c_0\dot c_0)\delta_{ia}-\dot c_i c_a}
                           {8\sigma^3\lambda^3}
                          V_{hD_\sigma}G_0
                            +\sigma^{-2} V_{hD_\sigma}E_{ia}.
 \end{aligned}}                                                       \tag{4}
$$
$E,E_{ia}$ 为所需固定阶数下有多项式矩的原球内读数。允许 $h,h^{-1}$ 在有限维矩阵实现下的范数、$V$ 的大小和参数长度有 $N$ 的固定多项式界。常数在这样的上盖选定后只依赖原始界，与 $\sigma$ 的小幂选择无关。作右 $K$ 平均时，令 $h\mapsto k h,\ V\mapsto\operatorname{Ad}_k V$，$c,\dot c$ 的三维空间部分作相同转动，$\lambda$ 和 $\ell$ 不变。

证明从一个输入开始。先以 $h$ 拉回，取原点处的平移速度及对数长度导数。用 $\mathcal X$ 表该输入在球面上的速度，则平移速度是 $\mathcal X(c)$ 经定向等距标架后除以 $2\lambda$，因为原欧氏图在北点的长度比例为二。对数长度导数为 $\operatorname{div}_{\rm round}\mathcal X(c)/3$ 减去平移速度上的同一个线性泛函，用长度比例的乘法律即可。四枚输入计算行列式时，这个公共线性泛函不贡献。再以 $D_\sigma$ 拉回，平移乘 $\sigma^{-1}$，伸缩不变，转动被相对性消去，特殊共形乘 $\sigma$。有三枚平移和一枚伸缩的项正是 $\sigma^{-3}V_{hD_\sigma}G_0$ 乘上述行列式。其余项均可放入 (4) 的余项。

取 $c_0\ne0$，将公共线性泛函改为 $\mathcal X(c)_0/c_0$。则 $B_i$ 和 $M_i$ 的首行都为零，$C_a$ 的首行是 $c_a/c_0$，$V$ 的首行是 $\phi-\dot c_0/c_0$。确实
$$
       B_i(c)=e_i-c_i c,\qquad
       M_i(c)=(0,e_i\times c'),\qquad
       C_i(c)=c_0e_i-c_i e_0.
$$
切向体积用 $[X,Y,Z]=\det(c,X(c),Y(c),Z(c))$。对正向循环 $(i,j,k)$，
$$
 \begin{aligned}
   [B_1,B_2,B_3]&=c_0,\qquad
                        [M_j,M_k,B_i]=c_0 c_i^2,\\
   [B_j,B_k,C_a]-[M_j,M_k,C_a]&=c_0^2\delta_{ia},\\
       [V,B_j,B_k]-[V,M_j,M_k]&=c_0\dot c_i .
 \end{aligned}
$$
后两式中，对于任意切向向量 $X$，有 $[X,M_j,M_k]=-c_iX_0$，因为两个叉积的叉积为 $c_i c'$，且 $c'\cdot X'=-c_0X_0$。因此 (2) 对 $u$ 的组合留下
$$
        \frac{c_0^3}{8\lambda^3}
                         \left(\phi-\frac{\dot c_0}{c_0}\right)
                   =-\frac1{24}\partial_\tau(\ell^3).
$$
对 $\beta$ 的组合分别取 $V$ 和 $C_a$ 的首行，便得 (4) 第二式。结果对 $c_0=0$ 也由连续性成立。

特别地，若要求在整段路径上几何上消去 $u^*$ 的 $\sigma^{-3}$ 项，则 $\ell^3$ 必须恒定。此结论甚至允许中心经过赤道。从恒等走到倍率不同的正伸缩时，首尾 $c_0$ 都是一，$\lambda$ 不同，故不可能如此处理。

## 在深度测试上先平均转动

本节要求 $c_0\ge N^{-C}>0$。令 $F_u,\varphi_v(t)$ 为[同侧高带测试](../sampling/depth.md#半空间内的测试)，深度取 $u=t/(2\sigma)$。用[平移和伸缩零频](../screening/zero.md)定义线性泛函
$$
        [Y]_{\sigma,v}=-\frac1{8\pi}
            \int\varphi_v(t)\, Q(P F_{t/(2\sigma)},P^2Y)\,dt,
$$
$P=L_0+L_3$ 是赤道平图中的法向平移。$Y$ 不是转动标量时也使用这一定义。对相对四形式 $\omega$，从三次分量取[临界项的输入](endpoint.md#在原四形式上的取值) $g(\omega)$，记 $\mathcal R(\omega)=[g(\omega)]_{\sigma,v}$。本节的下标 $\sigma$ 始终用来固定测试，不随路径移动。对固定 $B,m>0$，只要把 $\sigma$ 选为 $N$ 的充分小固定负幂，一致于 $N^{-B}\le v\le N^B$ 有
$$
 \boxed{\quad
       \mathcal R(d\mathcal P_3\pi_\tau)
          =-\frac1{8\pi}\partial_\tau
                \left(\ell^3\int\varphi_v'''(t)
                                    A_{G_0}(t/\ell)\,dt\right)
                  +O(N^{-m}),
       \quad}                                                       \tag{5}
$$
其中
$$
         A_{G_0}(t)=\int_{\mathbb R^3}
                           E[F\,V_{\tau_xD_t}G_0]\,dx
$$
是[平直的局部积分](../sampling/depth.md#半空间内的测试)。还可先把 $m$ 加大固定量，以便在参数长度为多项式的整条路上积分。

先给所需的换元。在半空间图中，$c$ 的坐标记为 $z=(c_1,c_2)/(1-c_3),\ b=c_0/(1-c_3)$。将 $h$ 分解成
$$
                       h=h_{z,b}\,D_{1/\ell}\,O\,k_A ,
$$
其中 $h_{z,b}$ 是半空间中先伸缩 $b$ 再水平平移 $z$ 的保球运动，$O$ 是原图的正转动，$k_A$ 是原图中一枚特殊共形变换，固定原点且一阶为恒等。确实 $h_{z,b}$ 把北点送到 $c$，在北点的圆长度为 $c_0$。故 $h_{z,b}^{-1}h$ 固定原点，长度是 $1/\ell$。用反演共轭固定原点的群到固定无穷远的相似群便得所述分解。各参数及对 $h$ 施一次固定生成元微分后的导数均有多项式界，因为 $c_0,1-c_3,\lambda$ 的倒数均有此界。


由 $P^2V_{h_{z,b}}=b^{-2}V_{h_{z,b}}P^2$ 及[零频的变换 (3)](../screening/zero.md#正平方)，
$$
       [V_{hD_\sigma}Y]_{\sigma,v}
          = b^{-1}[V_{D_{\sigma/\ell}}V_{O k_{\sigma A}}Y]_{\sigma,v}.
                                                                    \tag{6}
$$
在原支撑上 $k_{\sigma A}$ 可换为恒等，给读数 $Y$ 及所需固定阶导数 $O(N^C\sigma)$ 的误差。对变换参数的一阶导数也一样。对任意支撑及固定阶导数有相同上盖的 $Y$，
$$
      \sigma^{-3}[V_{D_{\sigma/\ell}}Y]_{\sigma,v}
          =\frac1\pi\int\varphi_v'''(t) A_Y(t/\ell)\,dt+O(N^{-m}).
                                                                    \tag{7}
$$
此处只用[高带的分部积分 (4)](../sampling/depth.md#把法向平移移到检验参数)。具体说，把 $P^2$ 移回测试后，平图上的位置换元仍为 $x=(z',s-t/(2\sigma))$，此时内部局部倍率为 $(t+2\sigma x_3)/\ell$，原窗变换还含 $k_{\sigma e_3/\ell}$。先在 $|x|>M$ 用高带 $D_0>9$ 及 $O(|x|^{-D_0})$ 的上界，$M$ 为足以支付 $v,\ell,\ell^{-1}$ 各幂的固定大幂。近区用一阶导数将倍率换成 $t/\ell$ 并去掉 $k_{\sigma e_3/\ell}$。这样得到 (7)。这里没有用 $Y$ 的转动不变性。对 $h$ 一次微分时，由 (6) 只需对 $b,\ell$ 以及 $O k_{\sigma A}$ 微分。落到倍率上等于在输入施一次伸缩导数，再乘对数倍率的导数，仍是同一证明。故 (7) 及去掉 $k_{\sigma A}$ 的误差在这一阶下也可压到 $O(N^{-m})$，必要时先加大所取精度。

对 $G_0$，因其转动不变，(6)–(7) 给
$$
        \sigma^{-3}[V_{hD_\sigma}G_0]_{\sigma,v}
                   = w S(\ell)+O(N^{-m}),\quad
       w=\frac{1-c_3}{c_0},\quad
       S(\ell)=\frac1\pi\int \varphi_v'''(t) A_{G_0}(t/\ell)\,dt .
                                                                    \tag{8}
$$
(4) 中的余项只有 $\sigma^{-2}$，故经同一泛函后至多 $C N^C\sigma$，任意预定一阶移动也可如此估计。


现在对
$$
        \mathcal R(d\mathcal P_3\pi_\tau)
           =4[\operatorname{tr}\beta-3\beta_{33}]_{\sigma,v}
                            +[(L_0-3L_3)u]_{\sigma,v}
$$
用[外微分的两项 (5)](direction.md#外微分的两个来源)。在 (4) 右平均时，$w$ 换成 $(1-(kc')_3)/c_0$。第一项中纯迹立即消失，无迹部分只含
$$
   \int_K (1-(kc')_3)
       \big\{c'\cdot\dot c'-3(kc')_3(k\dot c')_3\big\}\,dk=0 .
$$
这由均匀二球方向的二阶矩及奇矩为零得到。

第二项中 $L=L_0-3L_3$ 只作用在真场读数上，故以 $h\mapsto\exp(zL)h$ 微分 (8)，不微分 (4) 的几何系数。在圆坐标有
$$
           Lc_0=1-c_0^2+3c_3,\qquad
           Lc_3=-c_0c_3-3c_0,\qquad L\log\lambda=-c_0 .
$$
从而
$$
  \begin{aligned}
         Lw&=3+c_3-
                 \frac{(1-c_3)(1-c_0^2+3c_3)}{c_0^2},\\
         wL\log\ell&=\frac{(1-c_3)(1+3c_3)}{c_0^2}.
  \end{aligned}
$$
用相同的转动平均，第一行给三，第二行给一。于是将 (4) 的 $u$ 槽代入，得到
$$
    -\frac{\partial_\tau(\ell^3)}{24}
                        \big(3 S(\ell)+\ell S'(\ell)\big)
                          =-\frac18\partial_\tau(\ell^3 S(\ell)).
$$
这就证明 (5)。

取路径两端都是正伸缩时，$\ell$ 分别为倍率的倒数。由 (3) 和上式，积分后只留下这两种倍率处的读数。与[两种深度的差](../sampling/depth.md#两种深度)一致，其中 $\gamma(\xi)$ 的平移导数在 $A$ 中不贡献。此处已经用到三枚推进输入以外的无迹项，但转动平均恰好将它的主项消去。因此在上述半球和多项式精度下，没有由选择不同运动路取得额外的零等式。若路径接触赤道，(4) 的几何组合仍成立，(6)–(8) 的半空间换元则没有给出一致余量。
