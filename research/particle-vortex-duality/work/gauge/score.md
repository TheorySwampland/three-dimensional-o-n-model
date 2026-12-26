# 先积分标量后的局部角导数

**研究推导，待复核。** 沿用[低频观测](auxiliary.md)的一切符号，$m=\sqrt{2B}g$，$N_m=m^{-3}$。$X$ 为实角除以 $g$，$I\Subset D\Subset\Omega$。外部标量取零，标量律为 $\pi_X$，$J(v)=\partial_A V_1[v]$ 只取未加惩罚的作用并扣除纯 Maxwell 项。$X$ 的外部值可非零，逐键至多 $\ell^3$。以下以 $\mathbb E$ 表示 $\pi_X$ 积分。

## 结论

选任一实光滑紧支键窗 $\varphi$，取 $w(x)=\sqrt m\,\varphi(mx)$，原点距 $I$ 的边界有固定物理余量。置
$$
     S_w(X)=g\,\mathbb E J(w),\qquad
     W_x=\exp(c_0\sqrt{1+m^2|x|^2}).
$$
权在 $\Omega$ 及其固定倍扩大用上式，环面更远处可平滑截平，保持
$|\nabla\log W|\le Cc_0m,\ |\nabla^2\log W|\le C c_0m^2$。$c_0>0$ 固定充分小。对[空间范数 (1)](auxiliary.md#符号)及任意角方向 $v$，
$$
       \boxed{\qquad
          |\partial_X S_w[W v]|
                    \le C_\varphi g^2\sqrt{N_m}\,\|v\|_X .
            \qquad}                                                \tag{1}
$$
由此[给定低频源 $b$ 的角律](auxiliary.md#有低频观测的角积分)有
$$
 \boxed{\quad
     \int S_w^2\,d\nu_b
         \le C_\varphi g^4 N_m
                   (1+\|L^{-1/2} W^{-1} b\|^2)+o_B(g^4 N_m) .
 \quad}                                                            \tag{2}
$$
常数与 $B$ 无关。对真实低频源的平均将在[回到实际积分](defect.md)处理。$S_w$ 只在标量律中使用了额外的惩罚，未把惩罚本身的角导数算入观测。

## 梯度方程与加权源

分方向处理。可写 $w=\sqrt m F\chi$，$F$ 是乘 $\varphi_i(mx)$，$\chi=D_0\lambda$，$\lambda=x_i\zeta(mx)$，其中光滑紧支 $\zeta$ 在所需支撑的邻域为一。$\|\chi\|_\infty\le C_\varphi$，$\|\nabla\chi\|_\infty\le C_\varphi m$，$\|\nabla F\|_\infty\le C_\varphi m$，$\|\nabla^2 F\|_\infty\le C_\varphi m^2$。$F$ 在键上按起点取值。在以下证明中省略常数的 $\varphi$ 下标。

记 $\mathcal L$ 为标量 Neumann 正算子，$T$ 为[切向梯度方程 (4)](../convex/inverse.md#边界上的梯度方程)的算子，含边界型。置
$$
   u_\xi=\partial_Z\mathcal L^{-1}(J(\xi)-\mathbb E J(\xi)),
       \qquad T u_\xi=\mathcal G_\xi,\qquad
       \mathcal G_\xi=\partial_Z J(\xi).
$$
所有空间乘子按站点作用，保持切向条件。下文的空间 $\ell^2$、$X$、$X,*$ 范数加下标 $2,\pi$ 表示先取该范数再按 $\pi_X$ 取均方根。先证
$$
 \begin{aligned}
   \|W\mathcal G_\chi\|_{X,*,2,\pi}
                  &\le C\sqrt{N_m},\\
   \|H^{-1}W\mathcal G_\chi\|_{2,\pi}
                  &\le C\sqrt{N_m/m},\\
   \|W(\mathcal G_{F\chi}-F\mathcal G_\chi)\|_{X,*,2,\pi}
                  &\le C m\sqrt{N_m/m}.                            \tag{3}
 \end{aligned}
$$
第一式是[角源界 (6)](auxiliary.md#角方向的大小)用于 $W\chi$ 和逆权。对后二式在 $Z=0$ 提取 $\mathcal G_\chi$ 的线性核 $Q$，以及 $\mathcal G_{F\chi}-F\mathcal G_\chi$ 的线性核 $Q_1$。由[局部作用导数 (7)](../convex/action.md#局部导数与纯角项)，扣线性后至少多两枚 $gZ$，第二份核还带 $F_{b^-}-F_x$，其中 $b$ 为键槽，$x$ 为输出标量指标。故加权后的余项范数至多 $C g^2\ell^C\sqrt{N_m}$ 和 $C m g^2\ell^C\sqrt{N_m}$。权引起的指数增长被核衰减吸收。分别再乘 $C m^{-2}$ 和 $C m^{-1}$ 仍满足 (3)。

可将 $Q,Q_1$ 的两个空间指标都截在支撑的 $1/m$ 邻域 $E$，$|E|\le C N_m$，代价比任意幂小。由平坦系数消去，
$$
            \|W Q H^{-1/2}\|\le C,\qquad
                    \|W Q_1\|\le C m .                             \tag{4}
$$
确实 $Q$ 在两标量槽实对称。固定角方向 $i$ 先在平坦经典系数上消列和，将 $\chi_b z_x$ 换为 $\chi_b z_x-\chi_{y,i}z_y$，用 $\|\nabla z\|+m\|z\|$ 计费。含一枚 $g X$ 的误差按[平移后的型界 (3)](auxiliary.md#标量条件律)，含相互作用的 $O_B(g^2)$ 由质量支付，故 $\|Q z\|\le C\|z\|_X$。先对未截断的 $Q$ 做，再截断，避免投影在边缘的梯度代价。$W$ 在 $E$ 有界。第二式直接由多一枚 $F$ 差及两侧指数行和得到。

所需空间逆在 $E$ 有
$$
      \|\mathbf1_E H^{-1/2}\|_{\mathfrak S_4}^4\le C N_m/m,
                 \qquad
      \|H^{-1}\mathbf1_E\|_{\mathfrak S_2}^2\le C N_m/m .            \tag{5}
$$
第一式对任意有限 $E'$ 都有右侧 $C|E'|/m$，因 $H^{-1}\preceq C(-\Delta_D+m^2)^{-1}$，压缩后比较平方迹，Dirichlet 核的行平方和至多 $C/m$，见[三维迹计算 (5)](../convex/trace.md#线性源与三维迹)。第二式在输出端分半径 $1/m$ 的等宽环带 $E_l$，$|E_l|\le C(1+l)^2N_m$。用[带权实部下界](auxiliary.md#标量条件律)，
$W H^{-1} W^{-1}=H^{-1/2}B_1 H^{-1/2}$，$\|B_1\|\le C$。故
$$
   \|\mathbf1_{E_l} H^{-1}\mathbf1_E\|_{\mathfrak S_2}
    \le C e^{-c l}
          \|\mathbf1_{E_l} H^{-1/2}\|_{\mathfrak S_4}
          \|H^{-1/2}\mathbf1_E\|_{\mathfrak S_4}.
$$
求和即得。由 (2) 型强凸性，$\mathbb E ZZ^{\mathsf T}\preceq C H^{-1}$。所以第二式的线性部分用 (4) 第一项和 (5) 第二项。第三式的线性部分用
$$
          \|H^{-1/2}\mathbf1_E W Q_1\mathbf1_E H^{-1/2}\|_{\mathfrak S_2}
               \le C m\|\mathbf1_E H^{-1/2}\|_{\mathfrak S_4}^2 .
$$
这就证明 (3)。

## 一次交换所需的逆平方界

令 $u=W u_\chi$。由[切向方程](../convex/inverse.md#边界上的梯度方程)，$u$ 满足同一弱方程，源改为 $W\mathcal G_\chi$，$M$ 改为 $W M W^{-1}$。空间共轭只作用于这项。对称部分仍支配 $c\|\cdot\|_X^2$，故
$$
       \mathbb E(\|u\|_X^2+\|\partial_Z u\|_{\rm HS}^2)\le C N_m .
$$
并有 $\|u\|\le C_B g^{-C}$ 几乎处处。将弱方程的测试取为 $u\,\psi(\|u\|^2)$，$\psi$ 是非负不减的光滑有界函数，在阈值以下为零、导数紧支，额外的导数项非负。阈值可取 $(\sup_Z\|W\mathcal G_\chi\|/(c m^2))^2$，其为固定多项式界，由支撑及逐站指数尾得。这正是[梯度解的粗界](../convex/inverse.md#不随体积增长的粗界)，此处权向外增加。

以下证明
$$
                        \|u\|_{2,\pi}\le C\sqrt{N_m/m}.             \tag{6}
$$
记录空间交换估计。对 $B_F=[M,F]$ 或 $B_W=W M W^{-1}-M$ 有
$$
       |(z,B_*v)|\le C\varepsilon_* m\|z\|_X\|v\|,
         \qquad \varepsilon_F=1,\quad\varepsilon_W=c_0 .           \tag{7}
$$
对 $H$ 同样成立。对平坦全环面核，用[交换子的两项分离](../convex/trace.md#空间乘子的交换)。即将 $z_x$ 换为 $z_x-z_y$ 支付梯度，补回部分用反演对称配对二阶差，$F$ 给 $C m^2$，权比 $W_x/W_y$ 给 $C c_0m^2$，远处可另乘 $e^{C c_0m d(x,y)}$。先把变分延零再求平坦核的全和。非平坦经典项带一枚 $g X$ 时用 (3) 型平移界在 $z$ 上支付，其余行列一阶距离矩为 $O_B(g^2\ell^C)\le m$，包括块内 Hessian，角相关的标量对角势不贡献。对 $W[M,F]W^{-1}$ 仍有 $C m\|z\|_X\|v\|$，多出的权比减一可按二阶距离矩直接估。

令 $R_0=H^{-1}$。测试 $z=\xi R_0 u$，其中 $\xi$ 是所有内站 $|Z|\le\ell^3/2$ 处为一、在任何站靠近边界时为零的光滑乘积切口。此向量切向。空间逆与 $\partial_Z$ 交换，故梯度项中除切口导数外非负，边界项消失。切口导数按上述粗界、$\mathbb E\|\partial_Z u\|_{\rm HS}^2$ 及[条件尾 (5)](auxiliary.md#标量条件律)可忽略到任意幂，其余项可同时撤去切口。由 (7)，$W M W^{-1}-M$ 的代价至多 $C c_0\mathbb E\|u\|^2$，可吸收。

余下需估 $M-H$。在所有块 $z_Q\le S_0$ 时，
$$
   |(z,(M-H)v)|
      \le C g^2(\|z\|+\ell^C\|\nabla z\|)
                       (\|v\|+\ell^C\|\nabla v\|).                 \tag{8}
$$
经典与相互作用按标量反号及局部四阶导数，绝对二次型至多 $C g^2\sum_x [|Z|^2]_x|v_x|^2$，方括号为固定指数卷积。用块 Poincaré 及 $|Z|\le\ell^3$，再由极化给 (8)。$F$ 的块项在此事件上算子范数至多 $C g^2$，$G$ 项在差中消失。失败时用 (5) 型条件尾与粗界，误差小于任意幂。代入 $z=R_0u$、$v=u$，用 $\|R_0 u\|\le C m^{-2}\|u\|$、$\|\nabla R_0u\|\le C m^{-1}\|u\|$，得
$$
 \begin{aligned}
   \mathbb E\|u\|^2
     &\le C\sqrt{N_m/m}\|u\|_{2,\pi}
           + C(c_0+g^2/m^2)\mathbb E\|u\|^2\\
     &\quad + C(g^2/m^2)\ell^C\sqrt{N_m}\,\|u\|_{2,\pi}+o_B(1) .
 \end{aligned}
$$
第一项是 (3) 中 $R_0 W\mathcal G_\chi$ 的配对。先令 $c_0$ 小及 $B$ 大，固定对数幂小于 $m^{-1/2}$，得 (6)。因此没有把 $M-H$ 的最大逐站界 $O(g^2\ell^C)$ 直接同 $m^2$ 比较。

## 梯度角的消去

置 $q=u_{F\chi}-F u_\chi$。用 $T$ 与 $F$ 的交换仅来自 $M$，得
$$
            Tq=\mathcal G_{F\chi}-F\mathcal G_\chi-[M,F]u_\chi .
$$
用 (3)、(6)、(7) 及共轭后的强凸性，
$$
    \|W q\|_{X,2,\pi}\le C m\sqrt{N_m/m},\qquad
                    \|W u_{F\chi}\|_{2,\pi}\le C\sqrt{N_m/m}.        \tag{9}
$$
定义只沿 $V_1$ 求导的条件响应
$$
    K(v,v')=\mathbb E\,\partial_A^2 V_1[v,v']
                          -\operatorname{Cov}_{\pi_X}(J(v),J(v')) .
$$
在这里对 $X$ 的惩罚系数**固定不动**。标量圆盘、模长惩罚不随站相位改变，故[无折叠作用的规范不变性](../current/heavy.md#标量条件积分的-hessian)给 $K(\chi,v)=0$，因为 $\chi$ 是支于内区的梯度。于是从 $K(F\chi,Wv)$ 减去 $K(\chi,FWv)$。直接 Hessian 中留下 $F$ 的一次差，按逐站指数尾与 $\mathbb E|Z_x|^2\le C$，至多 $C m\sqrt{N_m}\|v\|$。协方差差精确为
$$
       \mathbb E(q,\mathcal G_{Wv})
               -\mathbb E(u_\chi,\mathcal G_{F Wv}-F\mathcal G_{Wv}).
$$
第一项用 (9) 及[角源界 (6)](auxiliary.md#角方向的大小)，至多 $C\sqrt{N_m/m}\|v\|_X$。第二项同样，因为
$$
      \|W^{-1}(\mathcal G_{F Wv}-F\mathcal G_{Wv})\|_{2,\pi}
                                    \le C m\|v\|.
$$
这一步只用多出的 $F$ 差、混合二阶局部界及条件二阶矩。最后真正求 $S_w$ 对 $X$ 的导数时补上惩罚，
$$
   \partial_X S_w[W v]
         =g^2\sqrt m\,K(F\chi,Wv)
                  -g\sqrt m\,\mathbb E(u_{F\chi},\mathcal P_{Wv}).
$$
第二项用 (9) 和[混合惩罚的普通范数界](auxiliary.md#角方向的大小)，得 (1)。

## 条件均值与方差

不带权的 (1) 和[角协方差 (7)](auxiliary.md#有低频观测的角积分)给 $\operatorname{Var}_{\nu_b} S_w\le C g^4 N_m$。沿低频源由零至 $b$，带权的同两式给
$$
         \left|\frac d{d\theta}\mathbb E_{\nu_{\theta b}} S_w\right|
                \le Cg^2\sqrt{N_m}\|L^{-1/2}W^{-1}b\| .
$$
因为 (1) 控制 $\|W\partial_X S_w\|_{X,*}$，而 $(v,Lv)\le\|v\|_X^2$。当 $b=0$ 时，将 $I$ 外给定的角表线性插值至零。外部变化方向 $v_{\rm out}$ 满足 $\|W^{-1}v_{\rm out}\|\le C g^{-C}e^{-c m/a}$，梯度范数用普通二阶范数的常数倍。观测本身的导数由 (1) 控制。变化的作用与观测的协方差，用[外部方向粗界 (8)](auxiliary.md#有低频观测的角积分)控制变化作用的加权内梯度，再以 (7) 配对，同样只付多项式乘 $e^{-c m/a}$。外部角全零且 $b=0$ 时，电荷共轭使 $S_w$ 均值零。这证明 (2)。
