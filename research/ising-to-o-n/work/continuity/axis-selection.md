# 在磁化轴窗口以外读出高斯矩阵的主特征轴

取[有限窗口](axis-window.md)的模型与记号，任意固定有限整数 $N\ge2$，$L$ 为偶数，$V=L^3$，$\beta_L\to\beta>0$。假设 $m=m_*(\beta)>0$。对 $r=\sigma_L^2$，本页考虑
$$
              T=r\sqrt V\to\infty,\qquad Lr=O(1),\qquad
                    h_L=H_L\,r/\sqrt V,\qquad H_L\to H .              \tag{1}
$$
$H_L$ 是确定性向量。先前的有限窗口定理是在 $T$ 有界时作高斯替换。这里不用随 $T$ 指数增长的二阶似然估计。以下为研究推导，尚待复核。

## 结论

把环境写作 $N\times 3V$ 矩阵 $\eta$，每列为一条格边的高斯向量。对称矩阵内积记为 $A:C=\operatorname{Tr}(AC)$，无迹部分记为 $A^\circ$。把[有限窗口 (4)](axis-window.md#零噪声的输入)中纵向减横向的梯度协方差 $D$ 限在周期盒代表点起始的格边，记为 $D_L$，横向核同样限制得 $B_L$。令
$$
         Z_L=\frac1{2\sqrt V}(\eta D_L\eta^{\mathsf T})^\circ,
     \qquad \Phi(Z,H)=\max_{|e|=1}\{e^{\mathsf T}Ze+m H\cdot e\}.
$$
由该文的二次型极限，
$Z_L\Rightarrow Z=\sqrt{d_\beta}\,W^\circ/2$，$d_\beta>0$，$W$ 是同文的实对称高斯矩阵。这里直接使用产生自旋律的同一批噪声。

**定理。** 联合读出 $Z_L$ 与随机局部 Gibbs 律 $\nu_{L,\eta}$。

* 若 $H=0$，每个联合极限中，给定 $Z$，随机自旋律几乎必属于
$$
                  \{a\pi_u+(1-a)\pi_{-u}:0\le a\le1\},
 \qquad u\ \text{是 } Z\text{ 的最大特征值的单位特征向量}.             \tag{2}
$$
  这里尚未确定正反两向的比例。若 $h_L$ 恒为零，给定 $Z$ 后比例的律关于 $1/2$ 对称。
* 若 $H\ne0$，极限唯一，随机自旋律恰为 $\pi_u$，其中 $u$ 是 $\Phi(Z,H)$ 的唯一最大点，唯一性几乎必成立。此时也选定了正反方向。

将均匀场取 $H r/\sqrt V$ 的实际配分记为 $\mathcal Z_L(H)$。相对于同一环境的零均匀场，随机压强差满足
$$
 \boxed{\quad
 \frac{\log\mathcal Z_L(H)-\log\mathcal Z_L(0)}T
       -\Phi(Z_L,H)+\Phi(Z_L,0)\longrightarrow0
           \quad\text{依概率，在每个紧集上一致} .
 \quad}                                                              \tag{3}
$$
$Lr=O(1)$ 用来保证各处看到同一条轴。文末另给出一个可以跨过此限制的条件。

## 一　局部轴与全体积平均

以下先容许 $H_L$ 任意有界。沿任一收敛子列，记随机局部极限为 $\lambda$。写 $P$ 为周期格上逆温度 $\alpha_L=\beta_L-r$、同均匀场、无噪声的律，
$Q=\gamma_L(d\eta)\nu_{L,\eta}$，$\bar P$ 为其自旋边缘。由[梯度熵 (5)](../periodic-threshold/channel.md#一精确的熵及局部极限)，
$$
               \lambda=\int \pi_e\,d\theta_\lambda(e)
                        \quad\text{几乎必然}.
$$
在本节中实际上只需 $T\to\infty,\ r\downarrow0$，先不限制 $Lr$。有
$$
 d_L=V^{-1}D_{\rm KL}(\bar P\Vert P)=o(r^2),\qquad
                  ee^{\mathsf T}\ \text{在 }\theta_\lambda
                              \text{ 下几乎必为常矩阵}.               \tag{4}
$$
为核对所需窗口，按[弱场选态](../periodic-threshold/selection.md)的第一至三节。先由该文引用的四阶上界有 $d_L=O(r^2)$。在其 (6)–(8) 中把 $R$ 改为
$$
                 R=\lfloor \min(r^{-5/6},L/10)\rfloor .
$$
这使 $R^2 d_L\to0$ 且 $rR^{3/2}\to\infty$。那些估计只要 $R\le L/10$，并未要求 $R/L\to0$。故二阶环境分部积分仍辨认出同一个 $K_e$，且该文第三节的条件熵下界不变，得到 $d_L=o(r^2)$。由[纵向与横向梯度核之差](axis-window.md#零噪声的输入) $D\ne0$，相同的梯度协方差立即给出同一轴。这里没有用需要 $Rr\to\infty$ 的三次分部积分。

回到 (1)，于是 $L^2 d_L\to0$。记 $M=V^{-1}\sum_x s_x$，定义
$$
             p_L=\nu_{L,\eta}M,\qquad
             Q_L=m^{-2}\nu_{L,\eta}(MM^{\mathsf T}).
$$
用[弱场选态 (4)](../periodic-threshold/selection.md#一熵与两个不同窗口的自旋平均)给出的任意两局部均值的均方比较，得到
$$
               \bar P|M-S_l(0)|^2\le C_\beta(l^{-1}+L^2d_L)
                  \qquad (l\le L/10).
$$
这里 $S_l$ 是半径 $l$ 的盒平均。距离超过 $L/10$ 时可把位移分为有界段。先对每个固定 $l$ 传局部极限，再送 $l\to\infty$，所以 $(p_L,Q_L)$ 与 $\nu_{L,\eta}$ 联合取极限时必满足
$$
        p=m\int e\,d\theta_\lambda(e),\qquad
        Q_*=\int ee^{\mathsf T}\,d\theta_\lambda(e)=uu^{\mathsf T},
             \quad |u|=1,\qquad p\in[-mu,mu] .                     \tag{5}
$$
式末表示向量线段。此时还不知道 $u$ 与环境的关系。

## 二　梯度的均方响应

实向量化时约定 $(D_L\otimes A)\eta$ 的矩阵形式为 $A\eta D_L$。下文均用 Euclidean 或 Hilbert–Schmidt 范数。写
$$
      K_L(P')=B_L\otimes I_N+D_L\otimes P'
$$
对任意实对称 $P'$ 定义。则有
$$
       \frac1V\mathbb E
         \left|\frac{\nu_{L,\eta}G}{\sqrt r}- K_L(Q_L)\eta\right|^2
                                   \longrightarrow0 .               \tag{6}
$$
第一项平方除以 $V$ 后的上极限至多 $a_\beta$，见[梯度熵 (2)](../periodic-threshold/channel.md#约定与目标)。第二项平方的期望除以 $V$ 趋于 $a_\beta$。事实上 $Q_L$ 一致有界，确定矩阵 $B_L,D_L$ 算子范数一致有界，把二次型的高斯外积换成单位阵的误差，即使在 $Q_L$ 依赖环境时，仍为 $O(V^{-1/2})$。按 $Q_L$ 有限个条目展开后，每项用中心高斯二次型的方差界即可。再由 (5) 及归一化积迹极限得所述值。

对交叉项，先将 $B_L,D_L$ 截到起点距离至多固定 $k$。删去部分作用于 $\eta$ 后，其均方范数除以 $V$ 由无限矩阵的行平方尾控制，仍按 $Q_L$ 条目展开。对每个保留的 $i,j$，以 $C$ 表示常数一或 $Q_L$ 的任一条目，高斯分部积分给
$$
   \mathbb E\left[C\,\frac{\nu_{L,\eta}G_i}{\sqrt r}\eta_j\right]
       =\mathbb E\big[C\,\operatorname{Cov}_{\nu_{L,\eta}}(G_i,G_j)\big]
               + O(\sqrt r).
$$
原因是 $|\partial_{\eta_j} C|\le C_\beta\sqrt r$，而 $\mathbb E|\nu_{L,\eta}G_i|^2=O(r)$ 由均方界和平移不变性成立。按平移只用有限对边，边界比例误差 $O_k(1/L)$。第一项取极限，用 (5) 及 $\lambda G_i=0$，读到的条件核恰为 $K(Q_*)$。故交叉项的极限也为 $a_\beta$，证得 (6)。

## 三　只保留无迹二次型

令 $\mathcal S$ 为实对称无迹 $N$ 阶矩阵空间，
$$
 \begin{split}
   V_A(x)&=(D_L\otimes A)x/\sqrt V \quad (A\in\mathcal S),\\
   U(x)&=\frac1{2\sqrt V}
       \big[x^{\mathsf T}K_L(I_N/N)x-\operatorname{Tr}K_L(I_N/N)\big],\\
   F(x,H)&=T^{-1}\big(\log\mathcal Z_L(H;x)-
                 \mathbb E\log\mathcal Z_L(0;\eta)\big)-U(x).
 \end{split}
$$
这里 $x$ 是取代 $\eta$ 的边向量表。写 $Z(x)=(x D_L x^{\mathsf T})^\circ/(2\sqrt V)$，即 $Z(\eta)=Z_L$。$d=d_\beta>0$。记 $q(x,H)$ 为相应 $Q_L$ 的无迹部分。由 (6) 和 (5)，
$$
  \begin{gathered}
    \mathbb E|\nabla_x F(\eta,H)-V_{q(\eta,H)}(\eta)|^2\to0,\qquad
                \nabla_H F=p_L,\quad |\nabla_H F|\le1,\\
      \nabla_x(Z(x):A)=V_A(x),\qquad
       V_A(\eta)\cdot V_C(\eta)=d A:C+o_{L^2}(1)
                \quad (|A|,|C|\le1).
  \end{gathered}                                                     \tag{7}
$$
第一式用到 $T=r\sqrt V$，以及 $\operatorname{Tr} Q_L\to1$ 依概率。最后的误差允许在两个单位球上先取上确界，由固定维数、算子范数上界及 $\operatorname{Tr}D_L^2/V\to d$ 即得。第一式对任意有界确定 $H=H_L$ 成立。$F$ 关于 $(x,H)$ 是凸函数减去二次型 $U$，后者 Hessian 范数至多 $C/\sqrt V$。

下面给出一个将 (7) 转为取向最优化的论证。不能由梯度的均方接近直接断言 $F$ 只依赖 $Z$，因为 $q$ 本身可以随全部环境变化。对 $A\in\mathcal S$ 置
$$
          g_x(A,H)=F(x+V_{(A-Z(x))/d}(x),H).
$$
若 $\eta,\eta'$ 是两份独立标准高斯，则
$$
           \sup_{|A|,|H|\le C}|g_\eta(A,H)-g_{\eta'}(A,H)|
                  \longrightarrow0\quad\text{依概率}                 \tag{8}
$$
对任意固定 $C$ 成立。

**紧集上的连续性。** $F(\eta,0)$ 有界于二阶均值，因它中心化，梯度均方有界，可用高斯 Poincaré。对任意固定 $S\in\mathcal S$，$\eta+V_S(\eta)$ 相对于 $\eta$ 的密度二范数有界，在 $S$ 的固定紧集上一致。事实上线性变换是 $I+D_L\otimes S/\sqrt V$，其协方差各特征值 $\rho_j=1+O(V^{-1/2})$，密度二范数平方为 $\prod_j[\rho_j(2-\rho_j)]^{-1/2}=O(1)$。于是 $F(\eta+V_S(\eta),0)$ 在每个固定 $S$ 上紧。作为 $S$ 的函数，给它加上 $C'|\eta|^2 |S|^2/V^{3/2}$ 后成为凸函数。有限个大立方体顶点及原点的值控制较小立方体的上下界，再用一维割线控制更小立方体的 Lipschitz 常数。因 $F$ 在 $H$ 上一致 Lipschitz，值的上界可对有界 $H$ 同时使用，凸性校正也一致。$Z(\eta)$ 紧，故 $g_\eta$ 在每个固定紧集上的 Lipschitz 常数依概率有界。

**保持二次型的插值。** 取
$$
       x=x(s)=\eta\cos s+\eta'\sin s,\quad y=x'(s),
                 \qquad 0\le s\le\pi/2 .
$$
每个固定 $s$ 的 $x,y$ 是独立标准高斯。固定 $A,H$，沿这条曲线置 $S=(A-Z(x))/d$，$\xi=x+V_S(x)$。于是
$$
   \dot S=-\dot Z/d,\qquad \dot Z:C=V_C(x)\cdot y,\qquad
   \frac d{ds}g_x(A,H)
     =\nabla_x F(\xi,H)\cdot\big(y+V_S(y)+V_{\dot S}(x)\big).          \tag{9}
$$
关键是**对目标 $A$ 积分**。固定 $C$，在整条路径上限制 $|x|/\sqrt V$ 与 $|Z(x)|$ 不超过 $C_1$，其补事件的概率随 $C_1\to\infty$ 一致趋零。后者因三角多项式次数至多二，有限个系数有界于二阶均值。对 $|A|\le C$ 的积分以 $A=Z(x)+d S$ 换元，只须对 $S$ 的一个固定紧集和满足 $|x|\le C_1\sqrt V$ 的单时刻估计绝对值平均。此时可去掉对整个路径的事件限制。

对每个这样的确定 $S$，用 (7) 与刚证的密度二范数界，得
$$
        \mathbb E_x |\nabla_x F(\xi,H)-V_{q(\xi,H)}(x)|=o(1).
$$
把 $V_q(\xi)$ 换成 $V_q(x)$ 只付 $O(V^{-1/2})$。这条一阶误差在 (9) 中仍只付 $o(1)$，因为给定 $x,S$ 后括号是标准高斯 $y$ 的线性像，算子范数在 $|x|\le C_1\sqrt V$ 时一致有界。这里若直接乘 $|y|$ 会多出体积平方根。

把 (9) 第一因子换成 $V_q(x)$，简写 $q=q(\xi,H)$。与 $y$ 的内积是 $q:\dot Z$，与 $V_S(y)$ 的内积的平均绝对值为 $O(V^{-1/2})$。与最后一项的内积则由 (7) 是
$d q:\dot S+o_{L^1}(1)$，因 $q$ 有界而 $\dot S$ 的二阶矩有界。主项恰好抵消。误差在固定紧集上一致。对 $s,S$ 积分再移除事件限制，得到对固定 $H$ 的 (8) 左边先在 $A$ 上取一阶积分时依概率趋零。用紧集上的 Lipschitz 控制升为一致结论，再对 $H$ 取有限网即得 (8)。


## 四　同时旋转两个参数

对固定正交矩阵 $R$，有 $g_{R\eta}(RAR^{\mathsf T},RH)=g_\eta(A,H)$，因为自旋和环境共同旋转。给 (8) 的中间独立副本作一次这样的旋转，就得到
$$
                g_\eta(RAR^{\mathsf T},RH)-g_\eta(A,H)\to0
$$
依概率在紧集上一致。取 $A=Z_L$，此矩阵紧。按定义，左边是 $F(\eta+V_S(\eta),RH)-F(\eta,H)$，其中 $S=(RZ_L R^{\mathsf T}-Z_L)/d$。用 $\log\mathcal Z_L$ 的联合凸性、$U$ 的二次余项及 (7)，对有界的 $H=H_L$ 有
$$
 \begin{aligned}
 o_{\mathbb P}(1)
 &\ge \nabla_x F(\eta,H)\cdot V_S(\eta)
                  + p_L\cdot(RH-H)-C |V_S(\eta)|^2/\sqrt V\\
 &= Q_L:(R Z_L R^{\mathsf T}-Z_L)+p_L\cdot(RH-H)
                                    +o_{\mathbb P}(1).
 \end{aligned}                                                       \tag{10}
$$
在任意联合聚点中，先对可数稠密组再对全部 $R$，有
$$
           Q_*:Z+p\cdot H\ \ge\
                    Q_*:RZR^{\mathsf T}+p\cdot RH .                 \tag{11}
$$
$H=0$ 时由 (5)，$u$ 必为最大特征值的单位特征向量。$Z$ 的最大特征值几乎必为单根，故有 (2)。若各体积的均匀场都为零，环境反号不改 $Z_L$ 而反转全部磁化向量，给出所述对称性。

当 $|p|=m$ 时，(5) 使 $\lambda$ 为磁化方向 $p/m$ 的单个纯态。此时 (11) 表明 $p/m$ 是 $\Phi(Z,H)$ 的最大点。若 $H\ne0$，其在 $Z$ 的最大特征轴上几乎必有非零投影。于是存在唯一 $a>\lambda_{\max}(Z)$ 使
$$
                  u=\tfrac m2(aI-Z)^{-1}H,\qquad |u|=1 .
$$
这是 $\Phi$ 的唯一最大点，因为目标函数在 $u$ 与另一单位向量 $v$ 处的差为
$(v-u)^{\mathsf T}(aI-Z)(v-u)$。在这些参数上 $\Phi$ 关于 $H$ 的梯度为 $mu$。

## 五　非零方向的全参数极限

令 $b_L(H)=T^{-1}\log \mathcal Z_L(H)$。作为 $H$ 的函数，它是凸的，梯度为 $p_L$，Hessian 为 $T\operatorname{Cov}_{\nu_{L,\eta}}(M)$。固定 $C>0$，在 $[-C,C]^N$ 上逐坐标积分二阶对角导数得
$$
         \int_{[-C,C]^N}
               \mathbb E\operatorname{Tr}\operatorname{Cov}_{\nu_{L,\eta}}(M)
                       \,dH\le 2N(2C)^{N-1}/T .
$$
给任一子列，可再取使 $1/T$ 可和的子列。于是对 Lebesgue 几乎每个 $H$，条件方差的期望沿新列趋零。由 (5) 必有 $|p|=m$，故由 (11) 和上节的唯一性，
$$
         p_L(H)-\nabla_H\Phi(Z_L,H)\to0
                      \qquad\text{依概率，对几乎每个 }H .
$$
这里先作联合紧性取极限，再用最大点在唯一处连续。积分时可把不可微处的梯度任意补成模至多 $m$ 的向量。两个梯度模都有一致界，故在每个紧立方体上差的平均一范数趋零。两个函数之差由一阶 Poincaré 不等式在平均一范数中趋于随机常数，且有一致 Lipschitz 界，因而减去原点值后在紧集上依概率一致趋零。每个原子列均有此子列，得到 (3)。

最后给 $H_L\to H\ne0$。由 (3) 和联合凸性，取任意联合聚点，$p$ 几乎必属于 $\Phi(Z,\cdot)$ 在 $H$ 的次微分。具体地，将凸支撑不等式对所有有理测试点一起取极限即可。因为此处最大点唯一，次微分仅含 $mu$。再用 (5) 得单个纯态的全列结论。

## 对尺寸限制的说明

证明中，$Lr=O(1)$ 只在 (4) 后用来得到 $L^2d_L\to0$。若 $Lr$ 更大，只要对每一列有界 $H_L$ 有 $L^2d_L\to0$，以上结论仍成立。特别地，在固定极限逆温和给定趋近序列上，总可以用对角法使 $Lr\to\infty$ 充分慢而仍成立。具体地，先取 $r=k/L$，$k=1,2,\ldots$ 各自固定。由 (4) 的序列版本，对 $|H|\le k$ 一致有 $L^2d_L\to0$。逐段升高 $k$ 即可。

这给一个与[随机纯态选择](../periodic-threshold/selection.md)重叠的例子。零均匀场下沿上述慢增列，给定 $Z$ 的极限随机自旋律恰为以相同概率选取 $\pi_u$ 或 $\pi_{-u}$，因 (2) 中的混合已由三阶环境检验排除。没有由此得到每个 $Lr=O(1)$ 的正反比例，也没有在任意 $Lr\to\infty$ 上将局部磁化轴同全盒的 $Z_L$ 配对。
