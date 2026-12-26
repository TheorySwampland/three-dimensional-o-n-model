# 长度与体积之间的全部速度，以及真空压强的零区

**条件定理，研究推导待复核。** 采用[长度阶折线](polygon.md)的三维无序 XY 输入，特别是 $0<M=\mu<\infty$。不要求任一非零面密度的磁窗费用取等。先在同列取格距，随后 $L\to\infty$。记
$$
     Z_L(F)=X(F(\cdot/L)),\qquad
     d(F)=\inf_{\phi\in C_c^\infty}\|F+\nabla\phi\|_\infty,\qquad
            Q(F)=a_2\int|\operatorname{curl}F|^2 .
$$
本页 $Z_L$ 是流读数，带磁表的 $Z_L(P;F)$ 仍是[带标号的未归一指数积分](marked.md)。$P=\varnothing$ 时后者等于 $\mathbb E\exp Z_L(F)$。

## 中间速度

任取 $n_L\to\infty$，$n_L=o(L^2)$。真空 $Z_L/(n_L L)$ 在缓增分布弱、强拓扑均有速度 $n_L L$ 的完整好大偏差原理，率为
$$
 \boxed{\qquad
   J(T)=
     \begin{cases}
       \mu\|T\|_{\rm TV}, &T\text{ 为守恒有限向量测度},\\
       +\infty,&\text{其他}.
     \end{cases}
       \qquad}                                                       \tag{1}
$$
特别允许 $n_L$ 任意缓慢趋于无穷，也允许 $n_L/L^2$ 任意缓慢趋于零。

上界与指数紧性由[带端点闭集上界 (2)](polygon.md#带端点闭集上界和单段的唯一性)，在真空只用[磁隙内 Maxwell 主项](../insertion/interior.md)。开集下界已对任意有限批有理权闭折线成立。给出不限制方向的逼近。

对守恒有限向量测度先乘在半径 $R$ 内为一、$2R$ 外为零且梯度至多 $C/R$ 的光滑截断。新增散度为总量零的测度 $\omega$，全变差至多 $(C/R)|T|(\{|x|\ge R\})$。加上 $\int[0,x]\,d\omega(x)$ 即恢复守恒，所加全变差至多 $2R\|\omega\|_{\rm TV}\to0$。再卷紧支光滑概率核，得到紧支光滑无散流 $V$，不增加全变差。

在包含支撑的固定球内取常微分方程 $\dot x=V(x)$ 的流 $\Phi_t$，它保持体积，球壁附近不动。对每个初值 $x$ 取 $0\le t\le T_0$ 的轨道，再以直段返回 $x$。将所得闭路按 $dx/T_0$ 积分，开放部分恰为原场 $V$，其长度积分为 $\int|V|$。闭合部分全变差至多球的直径乘体积再除以 $T_0$。先取 $T_0$ 大，再对有限组目标测试和长度用初值的 Riemann 和逼近，每条光滑轨道作内接折线，最后把有限个正权换成有理数。如此可达原目标的任意弱邻域，所付总长度不超过全变差加任意小量。由指数紧性即得 (1) 的强开集下界。

这也补上[先长波再稀释](rarefy.md)中一般三维方向的开集下界。若该下界在一列 $\rho\downarrow0$ 失败，可每次选取足够大的 $L$ 保持严格失败且 $\rho L^2\to\infty$，以 $n_L=\rho L^2$ 代入 (1) 矛盾。这里比该页多用普通磁腿及一荷质量可见。

## 所有外区都有正的体积压强

对任意实光滑紧支一形式 $F$，
$$
 \boxed{\qquad
 \begin{aligned}
   d(F)\le\mu &\quad\Longrightarrow\quad
                   \lim_L L^{-3}\log\mathbb E e^{Z_L(F)}=0,\\
   d(F)>\mu &\quad\Longrightarrow\quad
                   \liminf_L L^{-3}\log\mathbb E e^{Z_L(F)}>0 .
 \end{aligned}\qquad}                                               \tag{2}
$$
第一行是[各向同性上界](../insertion/vector.md)和[化学势零区](../insertion/threshold.md)的结论。若梯度下确界未达，可先在严格内区对 $(1-\delta)F$ 使用，再以体积压强的凸性及 $2F$ 处有界性令 $\delta\downarrow0$。

第二行先选一条闭折线 $\gamma$，使
$$
                 \oint_\gamma F>\mu\,\operatorname{length}(\gamma).
$$
确实若不存在，对固定基点 $o$ 定义 $\phi(x)$ 为从 $o$ 到 $x$ 的折线路径中 $\int(\mu\,ds-F\cdot dx)$ 的下确界。用一条固定回路的返回段即知每一点下界有限。双向短线段表明 $\phi$ 是 Lipschitz 且 $|\nabla\phi+F|\le\mu$ 几乎处处。把 $\phi$ 在包住 $\operatorname{supp}F$ 的球外截到有界区间，截断值可取为大于球上全部绝对值的常数及其负值，仍有同一界。再乘半径趋于无穷的外截断使梯度误差任意小，最后卷光滑核，用 $F$ 一致连续，得到 $d(F)\le\mu$，矛盾。

由 (1) 的开集下界，任意允许的 $n_L$ 都有
$$
       \liminf_L\frac{\log\mathbb E e^{Z_L(F)}}{n_L L}
                          \ge \oint_\gamma F-\mu\|[\gamma]\|_{\rm TV}>0 .
$$
若一列 $p_L=L^{-3}\log\mathbb E e^{Z_L(F)}\to0$，在该列取
$n_L=L^2\max\{\sqrt{p_L},L^{-1}\}$ 即矛盾。这里没有断言外区的体积压强极限已存在。

## 固定端的长度阶实偏置

固定 $k$ 个起点 $a_i$ 和 $k$ 个终点 $b_i$，所有位置互异。物理位置 $L a_i,L b_i$ 各允许有界误差，各取一枚单位磁腿，起点为正。记 $\rho=\sum_i(\delta_{a_i}-\delta_{b_i})$。定义有向费用
$$
 c_F(a,b)=\inf_{\gamma:a\to b}
                    \int_\gamma(\mu\,ds-F\cdot dx),\qquad
      C_F(\rho)=\min_{\pi\in S_k}\sum_i c_F(a_i,b_{\pi(i)}),
$$
路径取折线即可。若 $d(F)<\mu$，则
$$
 \boxed{\qquad
         \lim_L L^{-1}\log Z_L(P;F)=Q(F)/2-C_F(\rho).
       \qquad}                                                       \tag{3}
$$
若 $d(F)>\mu$，同一左端趋于 $+\infty$。$d(F)=\mu$ 时只给右端的下界。无端点时 $C_F(0)=0$，约定用在 $d(F)\le\mu$。

先设 $d(F)\le\mu$。每条闭路费用非负，故每对的费用有限。由[整数折线及高斯平移 (1)](polygon.md#真空结论)在 $T+W$ 的开集下界，取 $T$ 为任意匹配的有向线流，$W=a_2\operatorname{curl}\operatorname{curl}F$，给出
$$
       \liminf_L L^{-1}\log Z_L(P;F)
           \ge Q(F)/2+\langle T,F\rangle-\mu\|T\|_{\rm TV}.
$$
逼近最优匹配的各费用即得下界。外区可在任一连接表外增加任意固定整数次上一节的正盈利回路，取 $W=0$，便得发散。

内区上界用精确 Ward 和[带端上盖 (1)](marked.md)，对任一 $\|F+\nabla\psi\|_\infty<\mu$ 的光滑紧支 $\psi$ 给出
$$
                     \limsup_L L^{-1}\log Z_L(P;F)
                                   \le Q(F)/2+\rho(\psi).
$$
说明 $\inf\rho(\psi)=-C_F(\rho)$。沿每条折线积分立即给 $\ge$。反向选一个最优排列，重排终点后视为恒等。取顶点为全部端点的有向完全图，权 $c_F(x,y)$，另加每条 $b_i\to a_i$ 权 $-c_F(a_i,b_i)$。不存在负环，因经过新增边时，把相邻新增边之间的开段按三角不等式缩短到单边，简单负环将给一个费用更低的循环改配。由最短路势得各点值 $\psi(y)-\psi(x)\le c_F(x,y)$，在匹配边上取等。以
$\min_i\{\psi(x_i)+c_F(x_i,x)\}$ 延至全空间，$x_i$ 遍历全部端点。双向短段仍给 $|\nabla\psi+F|\le\mu$。如上一节截断、平滑，并与任一给出严格余量的紧支光滑势作小比例凸组合，保住严格界且端点值误差任意小。得到 (3)。

特别，固定端点的实际归一偏置只需再加 $C_0(\rho)$。这里用的是一荷质量，不涉及多荷束缚态假设。对数矩的此极限本身没有给出长度阶任意非整数环流的开集下界。
