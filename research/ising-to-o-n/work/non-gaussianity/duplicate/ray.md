# 扣除一条真实桥后的角曲率差

**研究推导，待复核。** 有限铁磁 XY 图，确定半径，任意非负纵场。不需要临界假设。不同平面表可以在本页逐表使用。这里的两端同时保留在同一条实际桥上。四次量中的一个额外对称性来自交换两条有编号的路。

## 两端和一条路

用 $X_i=\sqrt2\,r_i\cos\theta_i,\ Y_i=\sqrt2\,r_i\sin\theta_i$，$0\le r_i<\infty$，内边作用为 $\beta_{ij}(X_iX_j+Y_iY_j)/2$，$\beta_{ij}\ge0$。固定非负窗 $f_i$，写 $X_h=\sum_i f_i h_i X_i$，$Y_h$ 同理。给实纵场 $m X_g$，$g_i>0,\ m>0$，记
$$
        M_a(h)=\langle X_h\rangle_a,\qquad
        T_a(h,k)=\langle Y_hY_k\rangle_a,
               \qquad T_a(g,h)=M_a(h)/m .
$$
$a_i=r_i^2$ 是起始表，最后一式来自同时转动。将场边按相位 $s\phi_i$ 扭转，负对数配分在 $s=0$ 的二次型为
$$
       \mathcal E_a(\phi)=m M_a(g\phi^2)
                                  -m^2 T_a(g\phi,g\phi).
$$
用 $\mu_a(u,v)$ 表两端分别取 $fu,fv$ 的[正场横向桥](../../xy-cft/arm/vacuum.md#记号与抽路)，总量为 $T_a(u,v)$。$u,v$ 可带号，按线性理解。路径 $\gamma$ 从 $x$ 到 $y$，扣量后表为 $b$，仍用原场 $m X_g$。记 $\Delta\phi=\phi(x)-\phi(y)$。桥的定向按两端次序。

定义逐路径增量
$$
 \begin{aligned}
   D_\gamma(h)&=m\big(M_a(h)-M_b(h)\big),\\
   J_\gamma(\phi)&=\mathcal E_a(\phi)-\mathcal E_b(\phi),\\
   I_a(\phi,\psi)&=\frac12\int J_\gamma(\phi)(\Delta\psi)^2\,d\mu_a(g,g).
 \end{aligned}
$$
$D_\gamma$ 对非负窗非负，因正场磁化随半径不减。$J_\gamma$ 对**所有实方向**非负，因扣量只削弱内部边和场边，使用[角曲率的 Rayleigh 单调性 (2)](../../lee/phase/rayleigh.md#任意偏移的比较)。将 $J_\gamma$ 和 $I_a$ 的二次槽作对称极化。则
$$
 \boxed{\begin{aligned}
   I_a(\phi,\psi)&= I_a(\psi,\phi)\ \ge0,\\
   I_a(\phi,\phi)&\le \tfrac16\int(\Delta\phi)^4\,d\mu_a(g,g).
 \end{aligned}}                                                      \tag{1}
$$

## 两份配对的方差

在该图上按纵场展开所有场路。以 $\sum_{\ell}$ 对这批实际路径求和，一条只计一次，两端按源腿标号，写
$$
     W(\phi,\psi)=\sum_\ell\Delta_\ell\phi\,\Delta_\ell\psi,\qquad
     W(\phi)=W(\phi,\phi).
$$
对场边扭角 $s\phi$ 后每条场路多出 $\cos(s\Delta_\ell\phi)$，因[实色配对](../../continuity/real-wick.md#被标记的一条路)沿整路只留下两端的方向内积。故 $\mathbb E W(\phi)=\mathcal E_a(\phi)$。于是有
$$
 \boxed{\quad I_a(\phi,\psi)=
       \frac12\int(\Delta\phi)^2(\Delta\psi)^2\,d\mu_a(g,g)
                     -m^{-2}\operatorname{Cov}(W(\phi),W(\psi)).
        \quad}                                                       \tag{2}
$$
事实上，在 $W(\phi)W(\psi)$ 中选定第二个和里的一条路，选路测度为 $(m^2/2)\mu_a(g,g)$，余下场路仍按同样展开但改在表 $b$ 上读，见[抽走一条的计数](../blocktilt/ghost.md#按一对源腿选出桥)。于是在第一个和中，该路给 $(\Delta\phi)^2$，余路均值是 $\mathcal E_b(\phi)$。扣去均值积即得 (2)，从而交换对称性成立。

以 $I^{\rm ang}_\phi$ 记场边整数流的 $\phi$ 读数。比较 $\log\mathbb E\prod_\ell\cos(s\Delta_\ell\phi)$ 和整数流特征函数的对数至四次，得
$$
 \begin{aligned}
       \kappa_4(I^{\rm ang}_\phi)
            &=3\operatorname{Var}W(\phi)
                    -2\mathbb E\sum_\ell(\Delta_\ell\phi)^4,\\
      m^{-2}\kappa_4(I^{\rm ang}_\phi)
            &=\tfrac12\int(\Delta\phi)^4\,d\mu_a(g,g)
                                           -3 I_a(\phi,\phi).
 \end{aligned}
$$
用[整数角流四阶正性 (2)](../../continuity/cumulant.md#四阶张量)即得 (1)。更一般地，置 $I_a(\phi_1,\phi_2;\psi_1,\psi_2)$ 为两槽极化，$Q$ 为 (2) 右端积分的相同极化，则在实对称张量平方上有
$$
         Q-I_a\succeq0,\qquad
         Q-3\operatorname{Sym}I_a\succeq0 .                            \tag{3}
$$
$\operatorname{Sym}$ 表对四个输入作全对称化。首式直接由 (2) 的协方差，次式由整数流四阶核按两两分组的半正定性。逐方向 $I_a(\phi,\psi)\ge0$ 只要求在两个秩一正型上测试，未声称 $I_a$ 在任意对称张量上都是正型。

## 一根真实端腿的边缘

记
$$
    B_a(w;h,k)=-\partial_w T_a(h,k),\qquad
    A_a(h,k;u,v)
       =m^2\int\big(T_a(h,k)-T_b(h,k)\big)d\mu_a(u,v).
$$
$\partial_w$ 只动纵窗 $g$，所有输入固定。直接有
$$
 \begin{aligned}
   \int D_\gamma(w)d\mu_a(h,k)&=B_a(w;h,k),\\
   A_a(h,k;u,v)&=A_a(u,v;h,k),\qquad
   A_a(g,w;h,k)= B_a(w;h,k),\\
   A_a(h,h;h,h)&=-m^2\kappa_4(Y_h)/3 .
 \end{aligned}                                                       \tag{4}
$$
第一行对桥测度中的配分比微分。第二行首式因 $\int T_b(h,k)d\mu_a(u,v)$ 恰是两条指定桥的总量，可交换读取，后式用转动。第三行三份实际配对有同一质量。于是对任意实窗 $w$，由路径反读及 (4)，
$$
 \boxed{\quad
      \int w(x) J_\gamma(\phi)\,d\mu_a(g,g)
          =B_a(g\phi^2;g,gw)-B_a(gw;g\phi,g\phi).
         \quad}                                                      \tag{5}
$$
还可把 (2) 改写为
$$
 \begin{aligned}
 I_a(\phi,\psi)
   ={}& B_a(g\phi^2;g,g\psi^2)- B_a(g\psi^2;g\phi,g\phi)\\
      &-B_a(g\phi^2;g\psi,g\psi)
                       + A_a(g\phi,g\phi;g\psi,g\psi).
 \end{aligned}                                                       \tag{6}
$$
以上有限图式允许内边为零、各点半径为零，取连续极限即可。它们不需对每个 $T_b$ 作相对于 $T_a$ 的逐项比较。

## 回到物理取表律

取任意有限铁磁零场单位球面图，$N\ge3$，另沿第一色加 $tX_1$ 场，$f$ 用上面的记法。按[旋转平面](lock.md#结论)任选 $0<c\le1$，将 $e_1$ 在 $e,e'$ 上正交分解，$e_1=\sqrt c\,e+\sqrt{1-c}\,e'$，读 $e,e_2$ 平面平方表 $a$。在条件图取 $m=\sqrt c\,t,\ g=1$，$Y$ 仍为第二色。令 $Z$ 沿与 $e_1,e_2$ 正交的另一根实轴，磁单位相同。则
$$
 \boxed{\quad
     \mathbb E_t A_a(h,k;u,v)=
        m^2\left\{\operatorname{Cov}_t\big(T_a(h,k),T_a(u,v)\big)
                 -\operatorname{Cov}_t(Y_hY_k,Z_uZ_v)\right\}.
           \quad}                                                    \tag{7}
$$
事实上
$$
      \mathbb E_t\int T_b(h,k)d\mu_a(u,v)
                                 =\mathbb E_t Y_hY_k Z_uZ_v .
$$
在条件 XY 图中，四枚 $Y$ 腿只按标明的两对读取，另有纵场，其端不能接到 $Y$。将余色积分与球面振幅积分恢复，仍是整图上四根 $Y$ 腿的这一指定配对。具体地，在 $e,e_2,e'$ 及补轴展开实色边重数。任一点若在平面中有 $p$ 对，平面外有 $q$ 对，平面表积分含矩
$$
        \frac{(1)_p((N-2)/2)_q}{(N/2)_{p+q}}.
$$
它与两组球面的配对分母相乘，恢复全图配对分母，保留了每一枚指定颜色的配对。再对未指定颜色求和，四根指定外腿的开路各给方向内积一。改成 $Y_h,Y_k,Z_u,Z_v$ 后，这两对是唯一允许的配对，因 $Z$ 也垂直于物理纵场，且不与 $Y$ 相接。这就证明等式，包括平面外也有纵场的情形。其余用 $\mathbb E_t T_a(h,k)=\mathbb E_t Y_hY_k$ 和物理横轴对称性即得 (7)。
