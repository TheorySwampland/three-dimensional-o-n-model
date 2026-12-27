# 改向时最先出现的是二阶无迹张量

**固定共形聚点上的推导，待复核。** 取[逐步离界的测试 (3)](depth.md#半空间内的测试)和[改变推进方向 (1)](../rayleigh/direction.md#极点变化)。在前者的测量深度上，对极点作一次切向微分，按表面幂次可以留下常量。真四形式的近闭性使这项成为全平移散度。将余量再除以缩小倍率，最先出现的是一枚无迹对称张量的局部响应。以下不要求整个标量端项与极点无关。

## 两个散度

沿用[相对四形式](../rayleigh/cartan.md#相对四形式)和[再次缩放 (1)](depth.md#同一份四形式再缩小)。$P_j,K_j,D$ 表原欧氏图的生成元，空间转动 $M_{ij}$ 的速度为 $x_i e_j-x_j e_i$。取
$$
 \mathcal P=P_1\wedge P_2\wedge P_3,\qquad
 \mathcal P_{\hat j}=P_1\wedge\cdots\widehat{P_j}\cdots\wedge P_3 .
$$
不带缩小的输入为 $\gamma$，定义
$$
 \begin{aligned}
       A&=\gamma(D,\mathcal P),\qquad
       W_i=\gamma(\mathcal P,K_i),\qquad
       G=-A/8-\tfrac1{16}\sum_j P_j W_j,\\
       E_{ij}&=(-1)^{j+1}\gamma(K_i,D,\mathcal P_{\hat j}),\\
       H_{ij}&=\tfrac18(E_{ij}-\tfrac12 K_i W_j),\qquad
       Z_{ijk}=(-1)^{k+1}\gamma(K_i,K_j,\mathcal P_{\hat k}) .
 \end{aligned}
$$
$H$ 是普通转动下的二阶张量。下列等式中的误差均明确来自 $d\gamma$。
$$
 \boxed{\begin{aligned}
    K_iG&=\sum_j P_j H_{ij}-\tfrac18(d\gamma)(K_i,D,\mathcal P),\\
    16(H_{ij}-H_{ji})&=-\sum_k P_k Z_{ijk}+(d\gamma)(K_i,K_j,\mathcal P).
 \end{aligned}}                                                     \tag{1}
$$

确实 $[K_i,P_j]=2\delta_{ij}D-2M_{ji}$，$[K_i,D]=K_i$，$[D,P_j]=P_j$。用相对性消掉含旋转槽的项，得
$$
   (d\gamma)(K_i,D,\mathcal P)
             =K_i A+(D-2)W_i+\sum_j P_j E_{ij}.
$$
这里 $[K_i,D]$ 的项是 $W_i$，另三项各为 $-W_i$。又 $W$ 按向量变换，
$\sum_j M_{ji}W_j=2 W_i$，故
$\sum_j[K_i,P_j]W_j=2(D-2)W_i$，代入 $K_i G$ 即可。第二式按
$$
   (d\gamma)(K_i,K_j,\mathcal P)
       =-K_i W_j+K_jW_i+2(E_{ij}-E_{ji})+\sum_k P_kZ_{ijk}
$$
收集。两次计算都没有对普通真场测试作球外投影。

## 平面零频上的等式

用[切向平移与伸缩的零频](../screening/zero.md#正平方)
$$
                         [Y]=Q(\psi,P^2Y).
$$
这里 $P=L_0+L_3$ 是赤道平图的法向平移。仍用 $P_j$ 表上节的物理平移，$B_j=(P_j-K_j)/2,\ L_j=(P_j+K_j)/2$。记 $U_\sigma=V_{D_\sigma}$，并写
$$
                g_\sigma=\sigma^{-3}U_\sigma(G+\sigma^2G'_\sigma).
$$
$G'_\sigma$ 是[缩小公式 (1)](depth.md#同一份四形式再缩小)的有界次多项式。对 $i=1,2$ 有
$$
 \boxed{\begin{aligned}
 [L_i g_\sigma]
      &=-\frac2\sigma[U_\sigma(H_{3i}+3H_{i3})]
            +\left[U_\sigma
                    \left(\sum_j K_j H_{ij}+K_iG'_\sigma\right)\right]\\
      &\hspace{8mm}
             -\frac1{8\sigma^2}[U_\sigma(d\gamma)(K_i,D,\mathcal P)] .
 \end{aligned}}                                                     \tag{2}
$$

为证此式，令 $N_i$ 为送 $e_3$ 至 $e_i$ 的无穷小转动。因 $B_i-N_i$ 是平图切向平移，$[B_iY]=[N_iY]$，且 $[B_3Y]=-[Y]$。故 $[L_i g_\sigma]=[K_i g_\sigma]$，用了 $N_i g_\sigma=0$。由
$$
         K_i U_\sigma=\sigma U_\sigma K_i,\qquad
         U_\sigma P_j=\sigma P_j U_\sigma
$$
及 (1) 首行，尚需处理 $\sigma^{-1}\sum_j[P_j U_\sigma H_{ij}]$。用 $P_j=2B_j+K_j$。两枚切向 $B_j$ 可换作 $N_j$，对第一指标合计给 $-H_{3i}$，对第二指标合计给 $-2H_{i3}$，而 $B_3$ 另给 $-H_{i3}$。这正是 (2)。

## 沿给定深度检测

用[高带测试](depth.md#半空间内的测试)的 $F$ 和 $F_u$，此处仅需 $F$ 在 $[0,D_0]$ 能带投影为零，$D_0>9$。把 $\psi=F_u$ 固定不动，令 $R_\nu^\sigma(F_u)$ 是用 $g_\sigma$ 在极点 $\nu$ 的端项。令
$$
       S_{ij}=(H_{ij}+H_{ji})/2-\tfrac13\delta_{ij}\operatorname{tr}H,\qquad
       A_Y(t)=\int_{\mathbb R^3}E[F V_{\tau_xD_t}Y]\,dx .
$$
给定 $B,m>0$ 和 $\varphi\in C_c^\infty((1,2))$，写 $\varphi_v(t)=v^{-1}\varphi(t/v)$。可取 $\sigma=N^{-C}$，$C=C(B,m)$ 充分大，使 $N^{-B}\le v\le N^B$ 时一致有
$$
 \boxed{\quad
 \frac1\sigma\int\varphi_v(t)
       \left.\partial_i R_\nu^\sigma(F_{t/(2\sigma)})\right|_{\nu=e_3}\,dt
          =-\frac{12}{\pi}\int\varphi_v''(t)A_{S_{i3}}(t)\,dt
                                         +O_{B,m}(N^{-m}),\quad i=1,2 .
 \quad}                                                             \tag{3}
$$
因 $F$ 未作三维转动平均，右侧不受标量选择律的直接限制。

证明时用[两次法向微分](../screening/zero.md#保球端项)，令 $\lambda=2\sigma$。对 (2) 的每份原图输入 $Y$，以 $[\,\cdot\,]_u$ 指明测试为 $F_u$，则
$$
 \begin{aligned}
 &\lambda^{-2}\int\varphi_v(t)[U_\sigma Y]_{t/\lambda}\,dt\\
 &\qquad=\int\varphi_v''(t)
        \int_{x_3>-t/\lambda}
          E[F V_{\tau_xD_{t+\lambda x_3}} V_{k_\sigma}Y]\,dx\,dt
               =\int\varphi_v''(t)A_Y(t)\,dt+O_{B,m}(N^{-m}).
 \end{aligned}
$$
第一步把 $P^2$ 移到 $F_u$，得到的 $s^2$ 与 $Q$ 的 $s^{-2}$ 抵消，再作两次分部。$k_\sigma$ 为[平图换元 (4)](depth.md#把法向平移移到检验参数)中的特殊共形变换。同处远近区截断直接给第二步，只须将 $v^{-3}$ 换成 $v^{-2}$。若 $Y$ 为 $d\gamma$ 分量，则用同一积分界保留指数小量。对其余各 $Y$，右侧为 $N$ 的固定幂以内，此幂可与 $C$ 无关。

由平移分部 $A_{P_jY}=0$。该分部的边界项可在固定 $t$ 先送半径到无穷，由 $F$ 的高带给 $O_t(N^C R^{2-D_0})$。故 (1) 第二式给 $A_{H_{3i}+3H_{i3}}=4A_{S_{i3}}$ 加指数小量。把上式用于 (2)，乘以[方向导数 (1)](../rayleigh/direction.md#极点变化)给的 $3/(8\pi\sigma)$，主系数为 $-3\lambda^2/(4\pi\sigma^2)$ 再乘四，即得 (3)。第二项有额外一幂 $\sigma$，最后一项至多增加 $\sigma^{-1}$ 的费用。

还可检验本式在精确外微分上的形式。若三形式 $\pi$ 只有 $\pi(\mathcal P)=u$，$u$ 是转动标量，且 $\gamma=d\pi$，则
$$
       A=(D-3)u,\qquad W_i=-K_i u,\qquad E_{ij}=0,\qquad
                        H_{ij}=\tfrac1{16}K_iK_j u .
$$
确实在 $E_{ij}$ 的原输入上删去一枚或用括号合并两枚后都不能留下三枚平移。这说明 (1) 消去反对称部分以后，对称无迹部分还涉及三形式所带的普通二阶导数。尚未证明该部分能独立给出维三系数的约束。
