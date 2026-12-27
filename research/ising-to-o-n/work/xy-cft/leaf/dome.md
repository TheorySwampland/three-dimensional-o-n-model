# 三次正底的标记在半空间远端还保留多少信息

**研究推导，待复核。** 本页另走[三次非磁物理荷的临界体积](../pulse/cube.md)。沿用该处 (1) 的中心分位数条件和[长方体真壁](../pulse/shape.md)的全部极限。下文 $p$ 是原格真律，$\Pi=\{\tau=0\}$ 是整张格面，$\tau$ 为第三坐标，$t=8T/\kappa\to\infty$ 是共同的振幅单位，$\kappa$ 为欧氏单位球体积。此处 $t$ 不表示驻定参数。对每个固定长方体 $B$ 都用**一张完整壁** $S_B$ 上的检验
$$
             D_B=\{|F_B^\lambda/T-1|\le\epsilon\},
$$
见[两点分居壁的两侧 (4)](../pulse/shape.md#两点分居壁的两侧)。对固定图先取那里的共同极限，再令 $\lambda\uparrow1,\ \epsilon\downarrow0$。可取有限组检验，多重极限的次序见下文。

对负半空间中的严格内长方盒 $A$ 记
$$
       Z_A=\kappa^{-1}\int_A Z(x)\,d^3x,\qquad
       a=E_p[Z_A\mid\Pi],\qquad
       W_A=\kappa^{-1}\int_A\psi_x\,d^3x,\qquad d_A=W_A/W .
$$
真格每点用同一份正制备。按[整张面上的读法](../pulse/lower.md#负半空间中的小盒)，$[a]=W_A$，$a_*=a\wedge t$ 也是同一向量的代表。内积图与[单盒检验](../fixed/test.md#只用一份正向量)一致，物理角为 $x$，附加参数为 $r\in[0,1]$，$d\nu(x,r)=dq(x)d\lambda_x(r)$。位置和物理角在同一式出现时以 $z$ 表位置。$W>0$ 为保球权。记 $\mathbb M=a^2p$，不作归一，极限质量为 $\|W_A\|^2$。在此测度上 $a_*/t$ 的极限是 $r d_A$。可等价地用 $a_*^2p$，二者总变差趋零。

## 顶面贴着整面时

取轴向长方体 $B\subset\{\tau\le0\}$，顶面可以恰在 $\Pi$。置
$$
                 M_B=E_p[\mathbf1_{D_B}\mid\Pi].
$$
若顶面贴着 $\Pi$，$W_B$ 只按非负积分定义，$d_B=W_B/W\le1$，不用 $W_B$ 二阶可积。对任意 $f$ 在该荷中和任意真面强代表 $f'$，有
$$
  \boxed{\qquad
        \lim E_p[|f'|^2 M_B^k]
                      =\int |f(x)|^2 (r d_B(x))^k\,d\nu(x,r)
                        \qquad(k=1,2,\ldots).
       \qquad}                                                    \tag{1}
$$
允许再乘任意有限个其它盒的同类因子，右端用同一枚 $r$ 逐项代入。

先设 $B$ 距 $\Pi$ 有正隙。这时
$$
                             [t M_B]=W_B .                          \tag{2}
$$
确实 $F_B^\lambda=(\kappa/8)\lambda^{-3}E[Z_{B_\lambda}\mid S_B]$。在 $D_B$ 上，此式使 $\lambda^{-3} E[Z_{B_\lambda}\mid S_B]$ 属于 $(1\pm\epsilon)t$ 之间。将 $t\mathbf1_{D_B}$ 投到 $\Pi$ 时，可用同一上下界改成 $\lambda^{-3} Z_{B_\lambda}\mathbf1_{D_B}$ 的预测。去掉 $\mathbf1_{D_B}$ 的损失在二阶趋零。其平方用 $\Pi$ 反射，在一端保留 $\mathbf1_{D_B^c}$，另一端只用整个正体源，按[真壁命中 (4)](../pulse/shape.md#两点分居壁的两侧)为零。两点有共同正距，核有共同上盖，固定比例的边皮可按体积略去，内紧集用该处的位移估计。最后 $\lambda^{-3}E[Z_{B_\lambda}\mid\Pi]$ 在二阶趋于 $W_B$，故得 (2)。有限多只严格内盒时各强逼近可以按各自原顺序同时取。于是[附加参数的混合矩 (6)](../fixed/test.md#条件独立的多份试验)给 (1)，包括不同盒间的乘积。

再设 $B$ 贴面。先对 $k=1$，在真格把观察 $f'$ 平移到高度 $\delta>0$ 记作 $f'_\delta$。由[真实热步在有限能量上的作用](../modular/duality.md#全部有限能量)，
$$
      \lim E_p|f'_\delta-f'|^2
                =2\|f\|^2-2\operatorname{Re}\langle f,e^{-\delta H}f\rangle .
$$
这里和下文先对固定 $\delta$ 取极限，最后才送 $\delta\downarrow0$。故 $E_p[|f'|^2\mathbf1_{D_B}]$ 可换到 $f'_\delta$，误差在这个次序下趋零。共同平移以后使用 (2)，得到右端带 $d_{B-\delta e_3}$。原格可先取整高度，把整盒和顶面随之平移，仍使用该盒的共同制备和量纲。由对每个角的非负体积积分，$d_{B-\delta e_3}\to d_B$，有界收敛即得 $k=1$。

为处理所有矩，取 $C\Subset B^\circ$ 为严格内盒。取另一固定 $A$ 严格在负半空间，记 $\vartheta$ 为关于 $\Pi$ 的反射。则
$$
               \lim E_p[a^2\mathbf1_{D_C\setminus D_B}]=0 .        \tag{3}
$$
确实先用 $a_*^2\le t a$，再把 $a$ 还原为 $\vartheta Z_A$。两事件均读非正时间，故此步为真格条件平均。将 $t\mathbf1_{D_C}$ 换为不超过常数倍的内正体源 $Z_C$，可行因 $D_B$、$\vartheta Z_A$ 均只用 $C$ 外资料。余下按 $Z_C,\vartheta Z_A$ 的两点检验给 $D_B^c$ 即得。

式 (3) 对任何 $|f'|^2$ 也成立，先在 $K a$ 上截断，再用 $W_A>0$ 和[物理正部相容](../cofinal/polar.md#实正锥与乘法)送 $K\to\infty$。于是
$$
 \limsup E_p[|f'|^2|M_C-M_B|]
                   \le\int |f|^2r(d_B-d_C)\,d\nu .
$$
让 $C$ 从内穷竭 $B^\circ$ 即可用严格内盒代替每个因子，得 (1)。特别可以一个共同的 $r$ 读取所有 $M_B$，无须给定同一只点或对每个贴面盒另抽一个角参数。

上述证明中，(3) 的上界不以 $D_C$ 的阈值余量倒数计费，只须 $\epsilon_C<1/2,\lambda_C>1/2$，可直接去掉 $Z_{C_{\lambda_C}}$ 的区域限制。故可为每个固定内盒把两壁参数先按共同次序收紧，再放开内盒到贴面的极限。没有把壁间距离取成与格距同阶。

## 平面以外只加远处五个面

取 $A\Subset B^\circ$，$B$ 顶面在 $\Pi$ 上或其严格下方。定义
$$
        \Phi_{A,B}=E_p[Z_A\mid S_B]
                  =E_p[Z_A\mid\Pi,\ S_B\setminus\Pi].
$$
后一式由真格分隔。顶面贴着 $\Pi$ 时只增给另外五个面。这个变量在格上非负，不作截幅。任意一份非零源盒都有
$$
  \boxed{\qquad
       \liminf E_p[\Phi_{A,B}^2]
          \ \ge\ \int\frac{W_A^2}{r\,d_B}\,d\nu
          \ \ge\ \|W_A\|^2 .
        \qquad}                                                    \tag{4}
$$
零分母处按正无穷读。左边是在指定极限次序中的下极限，亦可取同一超滤的扩展实数极限。固定 $B$ 的侧面和底面离开 $A$ 只需正距离。

证明。由[长方体双点检验](../pulse/shape.md#两点分居壁的两侧)，
$$
      \lim E_p[a \Phi_{A,B}\mathbf1_{D_B^c}]
                      =\lim E_p[\vartheta Z_A\, Z_A\,\mathbf1_{D_B^c}]=0.
                                                                    \tag{5}
$$
另一方面 $E[\Phi_{A,B}\mid\Pi]=a$。对任一有界连续 $g:[0,1]\to[0,\infty)$，拿 $a g(M_B)\mathbf1_{D_B}$ 作二阶测试，逐格有
$$
 E_p\Phi_{A,B}^2\ge
        2 E_p[a g(M_B)\mathbf1_{D_B}\Phi_{A,B}]
             -E_p[a^2g(M_B)^2 M_B].
$$
首项用 (5) 去掉指标后取面预测，最后两项均可按 (1) 及多项式逼近取极限。令 $g(u)=\min(N,1/u)$，$g(0)=N$。因 $2g-u g^2$ 随 $N$ 单调增至 $1/u$，即得 (4)。同理，$\liminf E|\Phi_{A,B}-a|^2$ 至少为 (4) 第一积分减去 $\|W_A\|^2$，只用正交分解。

另有一阶后果。取 $B_R=[-R,R]^2\times[-R,0]$，则
$$
 \begin{aligned}
   \lim_{R\to\infty}\lim E_p[a\,Z_A(\mathbf1_{D_{B_R}}-M_{B_R})]
                      &=\int W_A^2(1-r)\,d\nu,\\
   \liminf_{R\to\infty}\liminf E_p[a\,|\Phi_{A,B_R}-a|]
                      &\ge 2\int W_A^2(1-r)\,d\nu .                 \tag{6}
 \end{aligned}
$$
第一式先用 (5) 和 (1)，再用 $d_{B_R}\uparrow1$。第二式因 $a(\Phi_{A,B_R}-a)$ 的均值为零，第一式左端可在取极限前改成这项乘 $\mathbf1_{D_{B_R}}$ 的期望。

所以只要有一只 $A$ 满足 (6) 第二项左边为零，就有[全部测试的平面截幅取等](../fixed/test.md#只用一份正向量)。更强地，若对某一 $A$ 有
$$
                  \liminf_{R\to\infty}\liminf E_p[\Phi_{A,B_R}^2]
                         \le\|W_A\|^2 ,
$$
则按 (4) 已有该结论。若任何一对这样的 $A,B$ 上左边二阶有界，立即有 $\lambda_x(\{0\})=0$ 几乎处处，因 $W_A>0$、$0<d_B\le1$。这排除[整面失档](../fixed/interval.md#在一张面上加权后向过去读)，还可进一步使用[正底矩判据](firstmoment.md)。未由单镜传递推出闭壁二阶上盖。
