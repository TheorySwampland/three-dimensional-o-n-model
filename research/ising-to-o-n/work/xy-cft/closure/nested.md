# 两枚标记和一枚磁腿相碰时的递推

**原格推导，待复核。** 本页 C118 用 [C117](cost.md#留出的正幂) 的顺序、[C115](shell.md#换算) 的高带，$K$ 取充分大的普通收缩倍率，$b=\log K$。$W(s)=\bigoplus_{h\le D} W_h(s)$，$\lambda_s$ 为相应远壁行，$Q^\lambda=1-W(s)\lambda_s$。以下 $s$ 可为 $s_i=t+ib$ 及其固定步平移。为说明历史项，多取 $n_0=\lfloor\alpha L/(12b)\rfloor$ 步，必要时取 $2n_0$ 步，仍在 [C115 (2)](shell.md#单枚的整份系数) 区间。令
$$
 \begin{aligned}
        Z_s&=X_s-Y_s,\qquad z_s=\lambda_s Z_s,\qquad
        g_s=x_3(s)\otimes x_3(s),\\
        A_s&=\bigoplus_{h\le D} K^{3-h}T_h(s,b),\qquad
        B_s=\bigoplus_{h\le D} K^{\Delta-h}T_h(s,b)T_\Delta(s,b)^{-1},
        \qquad D_s=T_3(s,b)^{\otimes2}.
 \end{aligned}
$$
$T_\Delta$ 为首磁层的纯量换算。$z_s$ 是所有能级的列，其三次非磁投影为 $e(s)$。$g_s$ 使用**含磁块**的三次列，故 $g_{s+b}=D_s g_s$ 准确成立。

## 磁点附近的一只固定球

对 [C114 (3)](mark.md#恢复少量磁腿) 中任一展开分支，在一枚磁点周围取小径向截断 $\chi$，支撑在本环 $R_s$ 单位的给定小球内，在一只更小球上为一。$\theta$ 的支撑再小，取到使 $\chi$ 的一值球半径超过它的一百倍。各小球不碰其余网点或置环位置区域的边界。$\widehat W_\Delta(s)$ 是本层原格中心首磁点在固定半宽 $p d^{-2\xi}$ 壁的预测。环带标号的固定倍数在计算外测时另乘。按同层全平移平均，以 $\tau_k$ 记原格格点 $k$ 的平移，置
$$
        C_s(U)=e^{-3s}\sum_{k\in\mathbb Z^3}
                   \chi(e^{-s} k)\,\widehat W_\Delta(s)\,\tau_k U ,
                 \qquad P_s=C_s(Z_s),\qquad p_s=\lambda_s P_s .
                                                                    \tag{1}
$$
$\tau_k U$ 用以该处为字母中心的读数，需要的共同私有数先保持，最后在相应真壁积分。这里可以对每一项分别给原格条件均值，因为只有一处字母簇。$Z_s$ 已带 $R_s^3$，故 (1) 保留的是 $e^{-3s} R_s^3=p^{-3}$。特别 $\widehat W_\Delta(s+b)=K^\Delta T_\Delta(s,b)^{-1}\widehat W_\Delta(s)$，并没有移动其预测壁。

下面用 $O_*$ 表壁费用或有限系数上界 $C d^{2\gamma+\lambda/4}$。遇到单个必须乘 $d^{-C_Dy}$ 的位置可将 $\lambda/4$ 换为 $\lambda/8$。有界系数的变化总以同一 $d$、固定个数 $b$ 的平移来读。以下所有给定小球均留固定倍数的使用余量。

## 不碰磁点的一对

定义一份线性作用在双标签上的壳
$$
       G_s(u\otimes v)=\tfrac12\int
          (\theta(z/K)-\theta(z))\,W_3(s)u\,
                     \tau_{e^s z} W_3(s)v\,d^3 z .
$$
连续位置用多线性插值。由 [C115 (3)](shell.md#成对的壳)，在 $s+b$ 单位的任意适当外壁有
$$
 \begin{aligned}
   Z_{s+b}&=K^3 Z_s-K^3 G_s(g_s)+O_* ,\\
   z_{s+b}&=A_s z_s+N_s g_s+O_*,
                 \qquad N_s=-K^3\lambda_{s+b}G_s .
 \end{aligned}                                                       \tag{2}
$$
第一行用于其它地方还有足够正距的外测。确实离散和中的两只壁互离，应用 [C115 (2)](shell.md#单枚的整份系数)，再按固定几何的格差作 Riemann 和；代价 $O(d^{2\gamma+\kappa})+O(d^{2\gamma-o(1)}/R_s)$。$N_s$ 一致有界，固定平移差按 [C117 (1)](cost.md#放入有限带点) 至多 $C d^{\gamma+\eta/2}$。其三次实对称分量满足
$$
                    a^{-2}(N_t g_t)_3\longrightarrow
                              -2\pi b\,\mathcal C(v_*,v_*).          \tag{3}
$$

在 (2) 取 $Q^\lambda$ 后向早时刻求和，用 $g_{s-jb}=T_3(s,-jb)^{\otimes2}g_s$，得到
$$
 \begin{aligned}
          Z_s&=W(s)z_s+\mathcal U_s g_s+O_*,\\
          \mathcal U_s&=-\sum_{j=1}^{n_0}
                 K^{3j}Q^\lambda G_{s-jb}\,T_3(s,-jb)^{\otimes2}.
 \end{aligned}                                                       \tag{4}
$$
最内误差由 [C117 (4)](cost.md#长行与普通高带) 的普通高带衰减乘 $K^{3n_0}d^{\gamma-10\alpha}$，为 $o(d^{2\gamma+\lambda})$，用 $D>100(\gamma+2)/\alpha$。中途误差按同一衰减几何可和。$\mathcal U_s$ 的壁费用有固定上界，在带正距外测及准确行中满足 C117 的时间差。换算积与逆在这些步上逐步近一，比较时各步矩阵的差至多 $C d^{\gamma+\eta}$，逐个望远镜；普通高带隙足以支付计数和积的增长。只须对固定有限组标号，精度损失可在 $\eta/2$ 之外再放宽到 $\eta/3$。这里与下文的 $Q^\lambda$ 均为对**原始读数**的投影，因此加在某一时刻以后，初端以前的所有同一投影均可合并。

## 成对而与一枚磁点相碰

以 $\mathcal C_{\chi,K,s}(U)$ 表 (1) 中 $\chi(z)$ 改为 $\chi(z/K)$ 的式子，尚在 $s$ 的单位。$\mathcal J_s=\mathcal C_{\chi,K,s}-C_s$ 中，移位与磁点有固定正距，即使给 $Z_s$ 保留整只 $\theta$ 球也是如此。因此在 $s+b$ 单位
$$
 \begin{aligned}
   P_{s+b}&=K^\Delta T_\Delta(s,b)^{-1}
       \left(P_s+\mathcal J_s(Z_s)
                -\mathcal C_{\chi,K,s}(G_s^{\rm lat})\right),
                                                                    \tag{5}\\
   G_s^{\rm lat}&=\frac1{2R_s^3}\sum_{u\ne0}
           (\theta(u/(K R_s))-\theta(u/R_s))X_s(0)X_s(u).
 \end{aligned}
$$
这一步尚未将 $G_s^{\rm lat}$ 换成 (2) 的 $G_s(g_s)$，因为它有一枚点能碰到磁腿。原始等式逐项成立，特别 $K^3$ 与格体积完全抵消。

有一份双标签的线性图 $\mathcal I_s$，使
$$
         \mathcal C_{\chi,K,s}(G_s^{\rm lat})
                       =\mathcal I_s g_s+O_* .                     \tag{6}
$$
$\mathcal I_s$ 先按 (5) 把两枚 $X_s$ 换成两枚标号三的点，位移和相对位置都按体积积分，但删去任一枚点离本磁腿 $d^\lambda$ 以内的区域。其费用至多 $C d^{-C_D\lambda}$，带正距的外测及准确行上有 (1) 型时间差，允许把 $\eta/2$ 换为 $\eta/3$。

核实 (6)。两个字母位置之间相隔固定正距。若第一枚与磁腿在同一相对距离 $r$ 的二进环，$d^{-2\xi}/R_s\ll r\le C d^\lambda$，先把首磁点给半宽 $c r e^s$ 的小壁，逐值上盖 $C r^{-\beta_0}$，固定 $\beta_0<1$。再舍去这枚磁腿，因 $X_s$ 逐值非负，可以在两枚字母上以**固定比例**的壁作预测，互离切盒，总费用至多 $C d^{2\gamma-\kappa/5}$，更准确为 $C d^{2\gamma-\epsilon_0}$，$\epsilon_0$ 可小于 $\lambda/10$。后一精度直接用 [C115 (2)](shell.md#单枚的整份系数) 证明中 $\sigma,\xi$ 对三次项的原上盖 $d^{\gamma-2\sigma-2D\xi}$，其它各层更小。内至首磁点微壁以内取同一最小尺度上盖，因 $r_0=d^{-2\xi}/R_s$ 时它至多 $C r_0^{-\beta_0}$，不要求该壁与字母分离。对每个相对格位 $u$，平移 $k$ 的体积代价为 $O(r^3)$，最内取 $r_0^3$。故全部删区不超过 $C d^{2\gamma-\epsilon_0+(3-\beta_0)\lambda}$。另一端相同。

其余区域给每处半宽 $c d^\lambda e^s$ 的小壁，两个 $X_s$ 均可换为 $W_3(s)x_3(s)$。确实 (2) 的其余各项除误差外至多 $d^{\gamma+2\kappa-C_D\lambda}$，而直接取这只新壁时高带误差仍有 $d^{5\gamma+4}$。再用 [C117 的一阶格差 (1)](cost.md#放入有限带点) 作两个和的积分，代价至多 $C d^{2\gamma-\epsilon_0-C_D\lambda}/R_s$，光滑权及截球面边带均在这一估计内。单位还原后，$\mathcal I_s$ 的上盖和变化均由同一处 (1)、(4) 的读法。以上先按 $m$ 计费，不能只用给定外测的弱误差。

## 所得的有限递推

由 (4)–(6)，令
$$
             \mathcal F_s=\mathcal J_s W(s),\qquad
             \mathcal H_s=\mathcal J_s\mathcal U_s-\mathcal I_s .
$$
$\mathcal J_s$ 作用在这些式子上时，磁腿均可恢复为原点。格点和可改物理积分，因原格距比任意 $d$ 的幂都小；普通高带链的长度为 $O(L)$，完整展开付 $e^{C_F L}$ 亦足够。于是
$$
 \boxed{\begin{aligned}
    p_{s+b}&=B_s p_s+D_{1,s} z_s+D_{2,s} g_s+O_* ,\\
      D_{1,s}&=K^\Delta T_\Delta(s,b)^{-1}\lambda_{s+b}\mathcal F_s ,
          \qquad
      D_{2,s}=K^\Delta T_\Delta(s,b)^{-1}\lambda_{s+b}\mathcal H_s .
 \end{aligned}}                                                       \tag{7}
$$
$D_{1,s}$ 有界，$D_{2,s}$ 至多 $C d^{-C_D\lambda}$，两时刻的差至多 $C d^{\gamma+\eta/3}$。

在带固定余量的外壁上还有
$$
     \boxed{\qquad P_s=W(s)p_s+\mathcal V_s z_s+\mathcal W_s g_s+O_* .
                         \qquad}                                    \tag{8}
$$
$\mathcal V_s,\mathcal W_s$ 同样分别有固定界和 $C d^{-C_D\lambda}$ 的界，在外测中满足相同的时间差。证明是把 (5) 对 $Q^\lambda$ 迭代 $n_0$ 步。除去最内误差和中间余项，留下
$$
   \sum_{j=1}^{n_0} K^{\Delta j} T_\Delta(s,-jb)
        Q^\lambda\big(\mathcal F_{s-jb} z_{s-jb}
                                   +\mathcal H_{s-jb} g_{s-jb}\big).
$$
初端 $P_{s-n_0b}$ 的粗壁费用至多 $d^{\gamma-20\alpha}$，直接给首磁点用微壁上盖 $d^{-2\alpha}$，给 $Z$ 两项用 (1) 的体积和 [C114 的单点、双点估计](mark.md#计数和权) 即得。用 (2) 从 $s$ 向前逐步解出 $z_{s-jb}$ 关于 $z_s,g_s$ 的表达。$A_{s-jb}^{-1}$ 在任一 $j$ 步中至多合计 $C K^{(D-3+\epsilon)j}$，取 $\epsilon<1/4$，$g$ 只增长 $K^{\epsilon j}$。源项 $N$ 及换算的误差也只按这些有限矩阵逐项插入，至多多付 $O((1+j)^2)$。故 [高带链 (4)](cost.md#长行与普通高带) 给这份展开乘 $K^{\Delta j}$ 后仍有至少 $K^{-j}$ 的几何余量。初端误差按 (4) 处同样理由够小。读 $z_s$ 和 $g_s$ 的两份系数便是 (8) 所需的 $\mathcal V_s,\mathcal W_s$。$\mathcal H$ 内的另一条高带链按 (4) 另计，最多退到 $s-2n_0b$。所有这些式子只需解**有限**步，不要求实际列在更早的根部按三次幂延续。
