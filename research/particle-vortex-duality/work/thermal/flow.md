# 临界净流在任意实长波测试下的压强与全空间大偏差

**条件定理，研究推导待复核。** 用[固定宽高比磁窗阵列](finiteplate.md)的临界 XY 假设，特别保留标准柱一致界、非零全格距非高斯共形磁律、单盒预测及[自由域的旋转夹逼](oblique.md#自由域的旋转夹逼)。最后一项可取旋转协变热形变加升温缩放质量无界。**这些输入尚非无条件结论。** 两种外荷都适用。

* 真空，取 $\rho=0$。
* 两排有固定正宽高比的相对磁窗方阵，$\rho=b(\delta_1-\delta_0)\otimes1_S d^2x$，具体定标同[总变分式](finiteplate.md#结论)。

用[有开端的正测度](sheet.md#带开端的正测度) $\Xi_L$，测量 $Y_L(F)=L^{-3}X(F(\cdot/L))$，$X$ 以净出量方向计。真空取无源流概率。每个 $L$ 先取联合格距极限。令 $I(u)=\kappa|u|^{3/2}$，$G(s)=c_*|s|^3$ 是该极限的化学势压强，$\kappa=2/(3\sqrt{3c_*})$。则对任意 $F\in C_c^\infty(\mathbb R^3;\mathbb R^3)$，
$$
 \boxed{\begin{aligned}
     P_\rho(F)&=\lim_{L\to\infty}\frac1{L^3}
                          \log\int e^{L^3 Y(F)}\,d\Xi_L(Y)\\
              &=\max_{\substack{V\in L^{3/2}\\ \operatorname{div}V=\rho}}
                       \left\{\int F\cdot V-\int I(|V|)\right\} \\
              &=\inf_{\psi\in C_c^\infty}
                           \left\{\rho(\psi)+\int G(|F+\nabla\psi|)\right\}.
 \end{aligned}}                                                      \tag{1}
$$
对归一带荷律，$Y_L$ 在弱和强缓增分布空间均有速度 $L^3$ 的好大偏差原理，率函数为
$$
              J_\rho(V)+P_\rho(0),\qquad
      J_\rho(V)=
           \begin{cases}
              \displaystyle\int I(|V|),
                       &V\in L^{3/2},\quad\operatorname{div}V=\rho,\\
              +\infty,&\text{其余}.
           \end{cases}                                             \tag{2}
$$
特别在真空，允许的目标包括任意 $L^{3/2}$ 无散度场。下界不再限于旋转对称的环流。这里的强拓扑取 Schwartz 空间的强对偶拓扑。

## 带荷的非归一增边

在有限图，记
$$
        Z_J(P;A)=\int e^{\mathrm i P\cdot\theta}
                   \exp\left(\sum_e J_e\cos(D_e\theta-\mathrm i A_e)\right)
                                  \,d\theta ,
       \qquad D_e\theta=\theta_{e^+}-\theta_{e^-}.
$$
$P$ 为整数外荷，$A$ 为任意实边表。以 $\mathcal W_J(P;A)=Z_J(P;A)/Z_J(0;0)$ 计，有
$$
                 \mathcal W_J(P;A)\ \text{对每个 }J_e\ge0
                          \text{ 不减}.                            \tag{3}
$$
[无荷证明](../../../ising-to-o-n/work/lee/potential.md#纯虚偏移的单调性)只需保留第一份角色。对 $\partial_{J_e}$ 的商式清分母，取 $\theta=u+v,\theta'=u-v$。余弦差给 $-2\sin(D_e u-\mathrm i A_e/2)\sin(D_e v-\mathrm i A_e/2)$ ，指数展开每项是非负实系数乘
$$
       -2\left[\int e^{\mathrm i P\cdot u}
            \sin(D_eu-\mathrm i A_e/2)
            \prod_b\cos(D_bu-\mathrm i A_b/2)^{m_b}\,du\right]^2.
$$
方括号按 $u\mapsto-u$ 为纯虚，因此 (3) 成立，含某个带荷积分为零的情况。按非负磁窗系数求和、再送自由体积都保留。以下用 $\mathcal W_{\mathcal D}(A)$ 表任一删边图上带所给磁窗的读数，分母始终为该图的无源无偏真空配分，支撑外的边表可任意延拓。

## 逐管取原函数

固定多面体常流 $V$，$\operatorname{div}V=\rho$，及[保留循环的铺管](circuit.md)的 $\epsilon,K_*,q,h$。用 $\mathcal D$ 表互离开管与闭管的并图；磁窗先限制到内区的小子窗。每条闭管只取指定绕数 $q$，开管的净通量由其端点决定。称此事件为 $\mathcal B$。取 $A$ 为 $F(x/L)$ 沿每一物理格边的线积分。

存在一份全空间的光滑紧支余表 $B_L$，满足
$$
     \|B_L\|_{C^2}\le C/L,\qquad
       \operatorname{supp} B_L\subset Q_{C L},
$$
且在所选事件的每个整数流样本上，写 $B$ 为其格边线积分，则
$$
           \left|(A-B)\cdot I_{\rm lat}
                       -\sum_\Gamma q_\Gamma
                                   \int_\Gamma F(x/L)\cdot dx\right|
                      \le C L^2 .                                  \tag{4}
$$
$I_{\rm lat}$ 表实际带荷净流。常数可依赖固定的铺管参数，在送 $L$ 时无影响。

说明构造。在每段中央直线 $a+t u$ 周围，令 $z\perp u$，用局部势
$$
    \phi(a+tu+z)
       =c+\int_0^t F((a+su)/L)\cdot u\,ds
                            + F((a+tu)/L)\cdot z .
$$
$F(\cdot/L)-\nabla\phi$ 及其前两阶导数均为 $O(1/L)$，因 $z$ 保持在固定宽度内。在每个固定接头取一个基点，用该处的常值向量作线性势，常数由沿中心线的积分递推。两种局部势在连接区只差 $O(1/L)$，连前三阶导数也如此，因连接区直径、短线长度均有统一上界。用固定余量内的光滑切口接成一个局部势。闭管沿一张短柱截面开缝，绕行后局部势只相差常数，恰为中心线的有向积分，因此梯度单值。若有侧枝接到同组多枚物理端点，在固定接头内直接用同一个线性势，端点量与指定代表的差至多固定常数。

各管互离，构造能在其固定小邻域内进行。对余表取固定距离截断再合并，支撑及光滑界如上。可先对管的小扩大取指标与光滑小球卷积，使切口在全部管边上恒一、导数只依赖公共余量。闭管净流与局部梯度的配对等于绕数乘势的周期，开管等于每个正端出的总量乘首尾势差，符号为末值减初值。固定端部的差只付每枚标签 $O(1)$，给出 (4)。同一条线路可能有很多接头，常数沿程递推的大小不影响任何梯度界。

## 实窗下盖

实偏移对每份带荷整数流都是正权。对任意 $0<\lambda<1$，用 Hölder 得
$$
  \log\mathcal W_{\mathcal D}(A)
        \ge \lambda^{-1}\log
                \mathcal W_{\mathcal D}^{\mathcal B}\big(\lambda(A-B)\big)
           - \frac{1-\lambda}{\lambda}\log
                \mathcal W_{\mathcal D}\big(-\lambda B/(1-\lambda)\big).
                                                                    \tag{5}
$$
左边按 (3) 可增至全格并恢复原来磁窗，最后一项的对数亦可用全格上界。在[联合磁流上盖 (4)](../insertion/interpolation.md#一次周期条件给任意重叠指数矩)中取二幂 $m\asymp R$，按单位物理胞分解。每个局部边表系数 $O_\lambda(L^{-1})$，有 $O(L^3)$ 个物理胞，故流的对数费用 $O_\lambda(L)$。各磁腿的二点范数有统一上界，磁项至多 $O(L^2\log L)$。上盖在固定铺管参数、固定 $\lambda$ 时一致于充分大 $L$ 和格距。

在 (5) 的第一项用 (4)。开管与闭管的选定读数各自独立，按[有隙轴柱的闭合 (2)](rod.md)支付正的零偏置质量。例外小荷管直接按[有限接头](join.md#几何和结论)处理。先送格距再送 $L$，记 (1) 首行左侧的下极限为 $P_-(F)$。由[线积分与长度 (1)](circuit.md#有向线积分)，
$$
 \begin{aligned}
     P_-(F)\ge{}&
        \int F\cdot V-C_{V,F}(\epsilon+h)\\
          &-\lambda^{-1}\sum_{P:b_P>0}
                      |P|\frac{b_P e_q(K_P)}{(1-2\epsilon)^2 q}
            -\lambda^{-1} C_{V,q,\epsilon}\,h .
 \end{aligned}                                                       \tag{6}
$$
总接头数只有 $O(L^2)$，即使个别管重复绕行也不会产生更大的前因子。依次送 $h\downarrow0$、沿所取严格凸点 $q\to\infty$，再令 $\epsilon\downarrow0,\lambda\uparrow1$。按[宽度与荷一起增长](planar.md#结论)，得
$$
                          P_-(F)\ge \int F\cdot V-\int I(|V|).
$$
任意有限费用场由[多面体逼近](finiteplate.md#多面体逼近)覆盖，真空时取 $V_0=0$ 即可。

## 对偶和全大偏差

[实窗上盖 (1)](sheet.md#上界)给出 (1) 最后一行。为直接看出它与第二行一致，取任一给定散度的 $W\in L^{3/2}$，在 $L^3$ 上置
$$
     H(A)=\int G(|A|),\quad
     Q(A)=H(A)-\int W\cdot A,\quad
     Q_0(A)=\inf_{Z\in\mathcal E}Q(A+Z),
       \qquad \mathcal E=\overline{\nabla C_c^\infty}^{L^3}.
$$
$Q_0$ 凸，受常数 $-\int I(|W|)$ 下夹，且不超过连续的 $Q$，故处处连续。其共轭在 $\mathcal E^\perp$ 上为 $\int I(|Y+W|)$，其余为无穷。由双共轭及 $\int W\cdot\nabla\psi=-\rho(\psi)$ 得 (1)。严格凸性及弱紧性给唯一极大场 $V_F$，且 $F_j\to F$ 于 $L^3$ 时 $V_{F_j}\to V_F$ 于 $L^{3/2}$。确实极大场范数有界，任一弱聚点必极大，目标值收敛又给 $L^{3/2}$ 范数收敛，从而强收敛。沿任意 $L^3$ 方向 $A$，
$$
                        P_\rho'(F;A)=\int V_F\cdot A .
$$

闭集上界及强指数紧性由[开端净流估计 (2)](sheet.md#上界)给出。对于光滑紧支 $F$，以 $e^{L^3 Y(F)}$ 倾斜再归一。对任一有限组光滑紧支测试，按 (1) 分别加减小固定倍数并用上式，得偏离 $V_F$ 的任一所给容差的概率指数小。在其弱分布邻域内另限 $Y(F)$ 接近极大场的配对，换回原测度，就有未归一的下界 $-J_\rho(V_F)$。

最后取任意有限率 $V$，令 $F=\nabla_V I(|V|)$，零点取零。该向量在 $L^3$ 中，且 $V$ 正是约束下的极大场。以紧支光滑 $F_j$ 逼近，$V_{F_j}\to V$ 在 $L^{3/2}$ 中，且 $J_\rho(V_{F_j})\to J_\rho(V)$。这给全部弱开集的下界。强开集只需先用指数紧性限制到损失率更大的强紧集并加入目标点，再在紧集上利用弱强拓扑相同。除以总质量即得 (2)。同理任一实光滑紧支 $F$ 倾斜后的好率为
$$
                      J_\rho(V)-\int F\cdot V+P_\rho(F).
$$
