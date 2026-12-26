# 镜像两端在弱报告下必须付出同一份四阶积分

**研究推导，待复核。** 使用[薄带复原 (1)](noisy.md#平方误差及导数)的原模型、选态、W、$3/2<\rho<2$ 宽纪录。可以取 $d=\lfloor R/\log R\rfloor$，$A,M\to\infty$ 任意慢，$t=A/d\to0$。本页有一份精确的四阶判据，不需要估计高阶余项，也不要求对带内信号的协方差取无权逆阵。

## 有限维的定义

$S$ 上的 $\mathbf X=\sqrt2 s$ 看作向量 $q\in\mathbb R^n$，$n=N|S|$。用单位时间和总剂量参数分开表示，每个坐标 $\ell$ 读
$$
     dY_\ell(s)=\sqrt{\lambda_\ell(s)}q_\ell ds+dB_\ell(s)
                         \qquad(0\le s\le t).
$$
噪声是与原自旋独立的标准布朗运动。各 $\lambda_\ell\ge0$ 确定有界，$\int_0^t\lambda_\ell(s)ds=t$。允许不同的报告次序，常速时 $\lambda_\ell=1$。终时全部资料对原图的后验等于给出[一份高斯报告](noisy.md#平方误差及导数)的后验，因为充分统计量为 $t^{-1/2}\int_0^t\sqrt{\lambda_\ell}\,dY_\ell$。任意中间时刻也只需有限个变量。

记 $\mathbb E_s$ 为后验。$\Pi_{j,s}$ 为到 $q$ 的总次数至多 $j$ 的多项式的条件正交投影。记
$$
 R_{j,s}(U)=U-\Pi_{j,s}U,\qquad Q=q-\mathbb E_s q,\qquad
 B_{j,s}=(1-\Pi_{j-1,s})Q^{\otimes j},\qquad
 D_{j,s}=\mathbb E_s B_{j,s}B_{j,s}^{\mathsf T}
$$
其中 $j=1,2$，有序张量摊为向量。令 $\dagger$ 为 Moore–Penrose 逆。定义
$$
 \begin{aligned}
    W^{U}_{j,\ell}(s)
       &=(D_{j,s}^\dagger)^{1/2}
          \left[\operatorname{cum}_s
                  (R_{j,s}(U),q_\ell,q_{a_1},\ldots,q_{a_j})\right]_{a_1,\ldots,a_j},\\
    \mathscr I_j(U,V)
       &=\int_0^t\mathbb E\sum_\ell \lambda_\ell(s)
                    \big\langle W^U_{j,\ell}(s),W^V_{j,\ell}(s)\big\rangle\,ds .
 \end{aligned}
$$
$U,V$ 在本页为两枚随机量，$V$ 不再表示协方差。$\mathscr I_1$ 用三阶，$\mathscr I_2$ 用四阶。后一式的四个变量中，第一变量已在当前报告下扣去最佳二次预测，不要求它对未报告自旋线性。

## 镜像结论

对[正高度单层窗](noisy.md) $U=X(f)$，$U'=X(\theta f)$，有
$$
 \boxed{\quad
       \mathscr I_j(U,U),\quad \mathscr I_j(U',U'),\quad
                 \mathscr I_j(U,U')\ \longrightarrow\ \mathcal B-\mathcal L
                          \qquad(j=1,2).
       \quad}                                                       \tag{1}
$$
收敛对报告次序一致。特别是两端的 $W_{j,\ell}$ 不仅总平方相同，其差的积分平方还趋于零。取不同的固定正高度及切向窗时，任一对之间的积分内积仍是两份[扣去线性的真面预测](noisy.md#同时消去带内任意线性读数)的极限内积，可独立选择任一端的镜像。若临界反设给[非牛顿回归](recurrent.md)，四阶积分的极限 Gram 矩阵可以有任意大的秩。

### 从回归差取等

有限图或热力学态下给定固定 $S$，直接有
$$
   \mathscr I_j(U,V)=
      \mathbb E[(\Pi_{j,t}U)(\Pi_{j,t}V)]-
      \mathbb E[(\Pi_{j,0}U)(\Pi_{j,0}V)] .                         \tag{2}
$$
事实上[多项式回归漂移 (3)](../positive/regression.md#回归的漂移与噪声)的漂移用 $\Pi_{j,s}(Q_\ell R_{j,s}(U))$ 的平方。它与次数小于 $j$ 的所有多项式正交，投影时只用 $B_{j,s}$ 的坐标张成。与这些坐标的内积正是上面的累积量。因 $R_{j,s}$ 中心化且与每个 $Q_a$ 正交，四阶累积量的三个配对全为零。故投影内积是白化后的向量内积。固定 $R$ 时 $U,V$ 有界，后验与初始律等价，可先按最小正特征值局部化。漂移非负时单调收敛，停止的回归能量有界，最后极化给出 (2)。

初始反号对称使次数二的投影只要线性坐标。$S$ 内的线性投影被真面上逐渐扩大的紧支测试与整条 $D$ 的线性投影夹住，故
$$
              \|\Pi_{j,0}U-\Pi_P U\|_2\to0 .
$$
这里用 $M\to\infty$ 及[薄带线性投影](../schur/strip.md#结论)。对 $U'$ 同样成立。终时一方面给出 $Y$ 就能以 $o(1)$ 的二次均值误差复原 $m$，另一方面给出全部 $s_D$ 及噪声后，条件均值 $m_+$ 在二次均值中也离 $m$ 为 $o(1)$。两投影之间包含 $\Pi_{j,t}$，故
$$
     \Pi_{j,t}U=m+o_{L^2}(1),\qquad \Pi_{j,t}U'=m+o_{L^2}(1).
$$
把初末两项代入 (2) 即得 (1)，不同窗用同一内积论证。

## 去掉逆矩阵

固定 $d=\lfloor R/\log R\rfloor$ 和 $A=M=\log R$。实际上只需 $t\log |S|\to0$ 和上述取极限条件。以
$$
       h_\ell(s)=\int_0^s\sqrt{\lambda_\ell(r)}\,dY_\ell(r)
$$
记后验实场。令 $\mathcal E_s$ 为此前各实场模及各坐标累计剂量均至多一的事件。在 (1) 的三个积分中都可以加 $\mathbf1_{\mathcal E_s}$，不改极限。在这份事件上，$D_{1,s}^\dagger,D_{2,s}^\dagger$ 的算子范数均有只依赖于 $N,\beta_*$ 的界。特别有一个不用逆阵的必要条件
$$
 \boxed{\quad
 \mathcal B-\mathcal L
    \le C\liminf_R\int_0^t\mathbb E\mathbf1_{\mathcal E_s}
          \sum_{\ell,a,b}\lambda_\ell(s)
           |\operatorname{cum}_s(R_{2,s}(U),q_\ell,q_a,q_b)|^2 ds .
       \quad}                                                       \tag{3}
$$
若用常速同步观测，整个后验只多出实场，二次单点项为常数。甚至在 $\mathcal E_s$ 中可将实场门槛取成 $o(1)$，只须远大于 $\sqrt{t\log |S|}$。

确实由布朗最大值和并集界，所述事件首次失败的概率为 $o(1)$。对该时刻停止，$\|\Pi_{j,s}U\|_{2,s}^2$ 总是至多 $\mathbb E_s U^2$。由[实磁矩上界](../../continuity/real-wick.md)、窗方差有界及条件 Jensen，停止处及终时这两项有共同二阶界。故 (2) 截停只改变 $o(1)$。

对于逆阵，用最近邻和有界局部作用。给定 $S$ 外及任选一批互不相邻点以外的全部自旋，余点独立，条件密度相对球面先验有一致正下界。一次型先在两个子晶格上分别取条件方差，即得
$$
      \operatorname{Var}_s(a\cdot q)\gtrsim \sum_i |a_i|^2.
$$
对于二次型，取任意分块实对称矩阵 $H=(H_{ij})_{i,j\in S}$，每个 $H_{ii}$ 无迹。则有
$$
   \inf_{a,c}\mathbb E_s|q^\top H q-a\cdot q-c|^2
                                  \gtrsim\sum_{i,j}\|H_{ij}\|_{\rm HS}^2.     \tag{4}
$$
在互不相邻点的集合 $I$ 上先条件方差分解。每对点的二阶交互项为 $2(q_i-\bar q_i)^\top H_{ij}(q_j-\bar q_j)$，横线为当前单点条件均值，其平方至少付 $c_N\|H_{ij}\|_{\rm HS}^2$ 的均值。各点单项取模去仿射项也至少付 $c_N\|H_{ii}\|_{\rm HS}^2$，因为对均匀球面无迹二次与仿射正交。这里常数也可依赖局部强度。取独立公平币，保留取正且所有邻居取负的点，任一非相邻点对同时保留的概率至少 $2^{-14}$。平均后就支付了所有对角块及非邻块。

对相邻点对，把所有最近邻边分成有界个诱导匹配，每个匹配中不同边的端点互不邻接。用贪心染色即可，因为每条边只与有界多条边冲突。条件于一个匹配的端点以外的全部自旋，各边上的自旋对独立，单个自旋对相对于乘积球面先验仍有一致正下界。对每条边保留作为整个自旋对的单项，按乘积球面计，双线性部分与常数及单点函数正交。这付清 $H_{ij}$ 的邻块，得到 (4)。

左边是 $D_{2,s}$ 在摊平 $H$ 上的二次型。去掉反对称部分、各对角块的迹只改变低次项，所以 (4) 恰给全部非零特征值的统一下界。由此得到 (3)。

这个检验还缺一个上界。$R_{2,s}(U)$ 中的二次系数可以读整份后验，故只控制固定磁窗的未扣项四阶并不够。另有一个可比较的结论。以 $\Pi_{1,s}$ 代替 $\Pi_{2,s}$，由 (2) 相减，任意同一报告中二者从起点累积到当前时刻的漂移之差，按二次减一次，恰好为
$$
             \mathbb E\|\Pi_{2,s}U-\Pi_{1,s}U\|_{2,s}^2\ge0 .
$$
起点差为零，终点也趋于零。因而只须在一个方向上先阻止二次回归的增益，就能同时阻止一次回归的增益。
