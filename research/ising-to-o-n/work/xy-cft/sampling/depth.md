# 保球零次在逐步远离界面的测试上

**固定共形聚点上的推导，待复核。** 接[相对四形式](../rayleigh/cartan.md#相对四形式)和[零次临界项 (3)](../rayleigh/endpoint.md#从三次到零次)。现将测试放在半空间内与原读数同侧，读取任意一枚高带磁窗多项式。对原四形式另作一次缩放，在与所选倍率成反比的深度上，临界项给一枚局部响应的三次导数。其小参数端仍然看见所求的维三数，大参数端则为零。这两种尺度测试的差尚不能由外微分近闭消去。

## 同一份四形式再缩小

在[去掉旋转后的约定](../rayleigh/cartan.md#保球子群的四个分量)中，$\gamma$ 已经支在半径 $1/4$ 内，$\gamma$ 和所需任意固定阶生成元导数的某个 $L^p$ 范数至多为 $N$ 的固定幂，$p>1$。取普通期望居中，取手征及内部对称所需部分。固定 $\xi=D\wedge P_1\wedge P_2\wedge P_3$。用 $D_\sigma$ 表物理映射 $x\mapsto\sigma x$，令
$$
    \gamma^\sigma(X_1,\ldots,X_4)=
       V_{D_\sigma}\gamma(\operatorname{Ad}_{D_\sigma^{-1}}X_1,\ldots,
                                   \operatorname{Ad}_{D_\sigma^{-1}}X_4),
                            \qquad 0<\sigma\le 1/4 .
$$
$V_g$ 表 $F\mapsto F(\Phi^g)$。转动相对性保持。$\sigma$ 可取 $N$ 任意固定负幂，外微分仍指数小，且 $J(\gamma^\sigma(\xi))=J(\gamma(\xi))$。

取 $B_i=(P_i-K_i)/2,\ L_0=-D,\ L_i=(P_i+K_i)/2$，置
$$
     f_0=-\gamma^\sigma(B_1,B_2,B_3,L_0),\qquad
     f_i=\gamma^\sigma(B_1,B_2,B_3,L_i),\qquad
                  g_\sigma=f_0-\sum_i B_i f_i .
$$

把 $V_{D_\sigma}$ 提到外面，$\widetilde B_i=P_i-\sigma^2 K_i$，$\mathcal P=P_1\wedge P_2\wedge P_3$。则
$$
 \begin{aligned}
    g_\sigma
        &=\sigma^{-3}V_{D_\sigma}
          \left\{\tfrac18\gamma(\widetilde B_1,\widetilde B_2,
                                     \widetilde B_3,D)
                 -\tfrac1{16}\sum_i \widetilde B_i
                        \gamma(\widetilde B_1,\widetilde B_2,
                                     \widetilde B_3,K_i)\right\}\\
        &=\sigma^{-3} V_{D_\sigma}(G+\sigma^2 G_\sigma'),\\
    G&=-\tfrac18\gamma(\xi)
                 -\tfrac1{16}\sum_i P_i\gamma(\mathcal P,K_i).
 \end{aligned}                                                       \tag{1}
$$
确实 $\operatorname{Ad}_{D_\sigma^{-1}} B_i=\widetilde B_i/(2\sigma)$，而 $L_i=B_i+K_i$，含重复槽的项消失。因此 (1) 中的 $G_\sigma'$ 连同固定阶导数只需 $N$ 的固定幂上盖，与 $\sigma$ 无关。下文用到
$$
                       j_3^B G=-\tfrac18 j_3^B\gamma(\xi) ,        \tag{2}
$$
因为 $J$ 杀物理平移导数。$g_\sigma$ 及 $G$ 都按三维转动不变。

## 半空间内的测试

用[赤道点的半空间图](../rayleigh/endpoint.md#检测常数等于一枚赤道值)，坐标为
$$
        z=(y_1,y_2)/(1-y_3),\qquad \eta=y_0/(1-y_3),\qquad
                   (y_0,y_1,y_2,y_3)\in S^3 .
$$
北点在 $(0,1)$，北半球是 $\eta>0$。图上用归一化为欧氏二点的磁场，真场变换含物理尺度权。

取[能量三检测](../weakform/transition.md#检测测试)中使用的任一光滑紧支磁词 $F$，可作有限线性组合。用到的条件为某个 $D_0>9$ 以下全无能量投影，$N(F)=0$，且消去 $0<\lambda<3$ 的所需标量积分响应。令 $F_u$ 在半空间图上平移到 $(0,u)$，记 $\mathcal R_\sigma(u)$ 为[零次临界项 (3)](../rayleigh/endpoint.md#从三次到零次)对 $\psi=F_u,\ g=g_\sigma$ 的右侧。取 $\varphi\in C_c^\infty((1,2))$，$\int\varphi=1$，写 $\varphi_v(t)=v^{-1}\varphi(t/v)$。

定义
$$
          A_G(t)=\int_{\mathbb R^3}
                E[F(\Phi)\,G(\Phi^{\tau_x D_t})]\,dx,
                  \qquad t>0 .
$$
则对任意固定 $B>0$ 和任意预定 $m>0$，$\sigma\le N^{-C(B,m)}$ 充分小时，一致于 $N^{-B}\le v\le N^B$ 有
$$
    \boxed{\quad
         \int\varphi_v(t)\mathcal R_\sigma(t/(2\sigma))\,dt
                =\frac1\pi\int\varphi_v'''(t)A_G(t)\,dt
                                    +O_{B,m}(N^{-m}).
     \quad}                                                         \tag{3}
$$
所以三次导数只需按分布取。这里允许 $\sigma$ 是充分小的固定负幂。给定如此选取的 $\sigma$，(3) 中左侧所有测试都远离半空间边界，磁窗直径有固定上界。

## 把法向平移移到检验参数

原欧氏坐标按[保球图 (4)](../rayleigh/cartan.md#球外点态的记号)放在圆球面。在上述半空间图中，原图的 $\sigma y$ 位置是
$$
  \left(\frac{2\sigma(y_1,y_2)}{1-2\sigma y_3+\sigma^2|y|^2},
        \frac{1-\sigma^2|y|^2}{1-2\sigma y_3+\sigma^2|y|^2}\right)
        =(0,1)+\lambda\, k_\sigma y,\qquad \lambda=2\sigma .
$$
这里 $k_\sigma y=(y-\sigma |y|^2 e_3)/(1-2\sigma y_3+\sigma^2 |y|^2)$ 是特殊共形流。它在原支撑上与恒等相差 $O(\sigma)$。因此写 $G_\sigma=V_{k_\sigma}(G+\sigma^2G_\sigma')$，它支在一个固定球内，且
$$
             \|G_\sigma-G\|_p\le C N^C\sigma .
$$
这一步只对原输入作固定阶共形微分。两份 $G$ 均按相应的平直坐标读数。$G_\sigma$ 不要求保持空间转动不变。

在[端点积分](../rayleigh/endpoint.md#把推进端移到无穷远)取
$h_x:(z',\eta')\mapsto(z+s z',s\eta')$。因 $g_\sigma$ 在原图上转动不变，这与推进标架所得的被积函数相同。$dV=s^{-3}dz\,ds$，分母 $(x_0-x_3)^3=s^{-3}$。$L_p$ 在这张图上为 $\partial_\eta$ 方向平移。故
$$
       \mathcal R_\sigma(u)
         =-\frac{\sigma^{-3}}{8\pi}
             \int_{\mathbb R^2}\!\int_0^\infty
                E[(\partial_u^3 F_u)(\Phi)\,
                      G_\sigma(\Phi^{\tau_{(z,s)}D_{\lambda s}})]
                                                         \,ds\,dz .
$$

先将 $u=t/\lambda$，三次微分移到 $\varphi_v$ 上，再用平移保测令 $x=(z,s-t/\lambda)$。得到严格等式
$$
 \int\varphi_v(t)\mathcal R_\sigma(t/\lambda)\,dt
   =\frac1\pi\int\varphi_v'''(t)
       \int_{x_3>-t/\lambda}
             E[F(\Phi)\,G_\sigma(\Phi^{\tau_xD_{t+\lambda x_3}})]
                                                \,dx\,dt .           \tag{4}
$$
为说明收敛，将 $|x|\le M$ 以外先去掉，$M\ge C(1+v)$。在其余远处，报告半径至多 $C(t+\lambda |x|)\le |x|/2$，所以被积函数至多 $C N^C |x|^{-D_0}$，只需用 $F$ 的[固定高带以上的预测](../multiplication/weak.md#固定带以上的预测)。同一估计对平移微分后的 $F$ 仍成立，因有限低态在平移下只下降能量。严格作分部时可先限 $|z|+s$ 有界，分部后再用刚给的可积尾。因此 (4) 中两种内部积分，包括要换入的 $A_G$，合计远区费用为 $O(C N^C v^{-3}M^{3-D_0})$。

先取 $M$ 为 $N$ 的充分大固定幂。再取 $\lambda M<v/2$，则近区没有半空间限制。将 $G_\sigma$ 换为 $G$，再把 $t+\lambda x_3$ 换为 $t$。用尺度生成元的导数界，近区总误差至多
$$
                 C N^C M^3 v^{-3}
                            (\sigma+\lambda M/v).
$$
由此取得 (3)。在选择 $\sigma$ 时不必同时保证远区误差已压过 $\sigma^{-3}$，这因 (4) 的系数已经消掉这一幂。

## 两种深度

对充分大固定 $B$，令 $\sigma$ 如 (3) 取到足够小，有
$$
 \boxed{\quad
 \int\varphi_v(t)\mathcal R_\sigma(t/(2\sigma))\,dt
       =
       \begin{cases}
           \dfrac{3}{4\pi} I_{j_3^B\gamma(\xi)}(F)+o(1),
                                               &v=N^{-B},\\[4pt]
           o(1),                               &v=N^B .
       \end{cases}
       \quad}                                                      \tag{5}
$$
对小 $t$，[局部高带响应 (4)](../rayleigh/group.md#表和检测)给
$$
            t^{-3} A_G(t)=I_{j_3^B G}(F)+O(C N^C t^\eta),
                          \qquad \eta>0.
$$
在 (4) 所引的公式中令倍率为 $1/t$，位置变量换为 $x$。这里 $G$ 本身已转动不变。不必对这个展开作三次强微分。将 $\int t^3\varphi_v'''(t)dt=-6$ 及 (2) 代入 (3)，即得首项。

对大 $t$，有 $t^{-3}|A_G(t)|\le C N^C t^{-\eta'}$，用于 $t$ 超过 $N$ 的固定幂。给出这一步的条件。在本页使用的 $\gamma$ 来自[光滑四形式 (1)](../rayleigh/cartan.md#读数和支撑)经紧旋转平均、有限维槽变化和固定阶微分。故 $G$ 可用[球面小帽界 (4)](../screening/boost.md#有限表的常数)，任意中心删去半径 $\delta$ 的球帽，某个略低矩的误差至多 $C N^C \delta^{3-\Delta}$。在 $|x|\le C_2t$ 的积分内，从 $G(\Phi^{\tau_xD_t})$ 删去以零为心半径 $\sqrt t$ 的物理球，即对原 $G$ 删除半径 $1/\sqrt t$ 的小球。原支撑有界，欧氏小球代价由球帽上盖。余下测试与 $F$ 的配对按高带预测为 $O(C N^C t^{-D_0/2})$。在 $|x|>C_2t$ 的部分直接用 $O(CN^C |x|^{-D_0})$。积分即得大 $t$ 界及 (5) 次项。

还可取共同深度 $U=N^D$，$D$ 充分大，再把 $\sigma$ 分别取为 $N^{-B}/(2U)$ 和 $N^B/(2U)$。则 (5) 两端测的都是
$\int\varphi(a)\mathcal R_\sigma(Ua)\,da$。两次输入的 $\gamma^\sigma$ 相差一个真实球内三形式的外微分及指数小量，因沿伸缩段积分 Cartan 公式只付 $N$ 的固定幂。然而对一次给定的**精确外微分**，上面的检验尚无一致小量。特别是不能把 (5) 代入同一远处 $J$ 的不变性来消去两种深度的差。
