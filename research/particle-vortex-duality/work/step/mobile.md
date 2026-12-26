# 最细格移动单极的联合压强和交错排列

**研究推导，待复核。** 将[移动中性点阵](../insertion/budget.md)的允许位置换成盒内的全部最细格点。每点仍只用原有的单点定标，正负位置全部互异。此时格距与观察尺度的相对速度会改变压强。先给 $\epsilon L$ 趋于正数时的联合律，最后列出两端情形。

## 实验和费用

取[任意面积阶荷表实验](../localcost/limit.md#结论)的齐次 GG，质量增量 $t_N\to t$ 为实数。每层先取无偏正方偶周期热力学聚点，再令 $N,L\to\infty$，$\epsilon=d5^{-N}$，
$$
                    \beta_L=\epsilon L\longrightarrow\beta\in(0,\infty).
$$
物理盒 $LD$ 的 $D$ 是有内点的闭立方。取全部 $k$ 对单位荷，正负合计 $2k$ 个位置在实际对偶格点中互异，$k=\lfloor\lambda L^2\rfloor$，或用 $0\le k\le\lfloor\lambda L^2\rfloor$，$\lambda>0$ 固定。对每种位置和配对，使用[原逐点定标测度](residue.md#点阵结论) $\Xi^{\rm pt}_{N,L}$，按真空配分为分母，未除以该荷表的配分。记 $z_j^\pm$ 为第 $j$ 对的物理位置除以 $L$，
$$
        \gamma_L=L^{-2}\sum_{j=1}^k\delta_{(z_j^+,z_j^-)},
                 \qquad Y_L(F)=L^{-3}J_N(F(\cdot/L)).
$$
$J_N$ 取单位为 $2\pi$ 的真面通量，沿对偶边作精确线积分。将 $\delta_{\gamma_L}\otimes\Xi^{\rm pt}_{N,L}$ 对所有配对表相加，得 $\mathcal W_L$。是否再给配对排号均可，还可各乘任意正数，要求其对数绝对值一致为 $o(L^3)$。

记 $\gamma$ 的边际为 $\mu^+,\mu^-$，$\rho=\partial\gamma=\mu^+-\mu^-$，$m=\gamma(D^2)$。允许极限 $\gamma$ 为 $D^2$ 上正测度，质量 $m=\lambda$ 或 $0\le m\le\lambda$，分别记这两个条件之一给出的类为 $\mathscr K$。实际经验测度一律放在质量至多 $\lambda$ 的紧空间中，避免向下取整的质量问题。取 $G$ 为单位格 Green 核，$\mathcal B$ 为[有限簇的凸齐次费用](ground.md#局部费用)，$C=e^2/(4\pi^2)$。置
$$
 \begin{aligned}
      R_\beta(\mu^+,\mu^-)
          &=\frac{2mG(0)-\mathcal B(\mu^+,\mu^-)}{2C\beta},\\
      \kappa_\beta&=\frac{G(0)-1/12}{C\beta}>0 .
 \end{aligned}
$$
有 $0\le R_\beta\le m\kappa_\beta$。若边际相同，则 $R_\beta=m\kappa_\beta$。若两份边际互相奇异，则 $R_\beta=0$，由[局部费用 (2)](ground.md#局部费用)。

## 结论

在弱测度与强缓增分布拓扑的乘积空间中，$\mathcal W_L$ 服从速度 $L^3$ 的未归一好大偏差上下界，费用为
$$
 \boxed{\qquad
   I_\beta(\gamma,v)=
        \begin{cases}
           \displaystyle\int_{\mathbb R^3} A(t,v)-R_\beta(\mu^+,\mu^-),
                 &\gamma\in\mathscr K,\quad v\in L^2,\quad
                             \operatorname{div}v=\partial\gamma,\\
           +\infty,&\text{其余情形}.
        \end{cases}
 \qquad}                                                              \tag{1}
$$
$A$ 为[物理磁密度代价](../convex/constant.md#结论)。对任意连续实配对权 $W$ 和实 Schwartz 一形式 $F$，
$$
 \boxed{\begin{aligned}
     &\lim L^{-3}\log
         \int\exp\{L^3[v(F)+\gamma(W)]\}\,d\mathcal W_L(\gamma,v)\\
     &\qquad =
        \max_{\gamma,v}\big[v(F)+\gamma(W)-I_\beta(\gamma,v)\big] .
 \end{aligned}}                                                       \tag{2}
$$
特别地，两种总数约定下都有
$$
                   \lim L^{-3}\log\mathcal W_L(1)
                                         =\lambda\kappa_\beta .     \tag{3}
$$
按总质量归一的好率是 $I_\beta+\lambda\kappa_\beta$，零集恰为 $m=\lambda,\ \mu^+=\mu^-,\ v=0$。在该概率下，以一枚均匀抽取的占据点为根，在每个固定半径的格步球中，所有位置都被占据且符号逐步交错的概率趋于一。此处只断言局部排列，未说明不同团的相对位置。

## 逐表上界和恢复

记 $\mathcal P_L=L^{-2}(q,Gq)$。每份表在[可变间距的估计](residue.md#可变间距和荷量)中满足
$$
        \tau_L\le 2\lambda/\beta_L,\qquad
        \Gamma_L=\frac{\mathcal P_L-2(k/L^2)G(0)}{2C\beta_L}.
$$
若沿一列 $\gamma_L\rightharpoonup\gamma$ 且 $\mathcal P_L\to P<\infty$，由[能量下界 (3)](ground.md#变分极限)，$\rho\in\dot H^{-1}$。单位点有 $\max_i |n_i|/L^2\to0$。故[逐表公式 (5)](residue.md#可变间距和荷量)给出真实逐点乘子在 $\operatorname{div}v=\rho$ 下的费用
$$
              \int A(t,v)+\frac{P-2mG(0)-\beta\|\rho\|_{\dot H^{-1}}^2}
                                      {2C\beta}.                    \tag{4}
$$
由同一能量下界，它至少为 (1)。此为全体实窗和开闭集上下界的结论。若 $\mathcal P_L\to\infty$，由[短回路的对数上界 (3)](residue.md#可变间距和荷量)，标量余项为 $O(1+\log(1+\Gamma_L^+))$，而整表定标的任意固定实倾斜有[有限的单位体积对数极限](../localcost/limit.md#结论)。因此逐点定标的同一对数趋于负无穷。

总格点数至多 $O((L/\epsilon)^3)=O(L^6)$，故配对总数连同所有排序至多 $\exp(O(L^2\log L))$。闭集上界只需选最大的贡献，再抽取如上的位置和能量极限。若能量有界，单表序列有强拓扑指数紧性，因[整表的指数紧性](../localcost/limit.md)乘回的常数具有有限体积阶对数。对乘积空间的闭集，在流的指数紧集上可将 $\gamma_L$ 限在 $\gamma$ 的任一闭邻域，将相应闭集交紧集后投影到流变量，再用 (4)。让该邻域缩至 $\gamma$，以紧性取下确界的极限，再放开流的指数紧集，得所需的上界。能量无界趋于无穷的子列直接用总质量即可。也可用同样的最大项和 (4) 对实倾斜上界。

反过来，对任一费用有限的 $(\gamma,v)$，仅取[有限簇恢复](ground.md#由有限簇恢复任意配对)所得的一张表。其能量在所需的极限取等，因此 (4) 恰为 (1)。所有包含该点的开集可先限制到乘积开邻域，沿此位置序列对流变量用逐表的开集下界。实倾斜也有相同的逐表下界。由于 $R_\beta$ 上半连续且有界，$A(t,v)\ge |v|^2/(2C)$，费用下水平集紧。如[原移动阵列](../insertion/budget.md#闭集上界)，弱 $L^2$ 球嵌入强缓增分布连续。故得到 (1)–(2) 及取到的最大值。取边际相同的 $\lambda$ 质量配对表及 $v=0$，即得 (3) 和零集。


## 交错排列的局部概率

将 $q$ 延零到立方外，置
$$
      D(q)=\sum_{x\in\mathbb Z^3}\sum_{i=1}^3
                                   (q(x)+q(x+e_i))^2 .
$$
对任一 $\delta>0$，按 (3) 的归一概率有
$$
 \boxed{\qquad
       \limsup L^{-3}\log\Pr\{D(q)\ge\delta L^2\}
                           \le -\frac{\delta}{288 C\beta}.
 \qquad}                                                             \tag{5}
$$
确实若 $s(k)=4\sum_i\sin^2(k_i/2)$，则
$$
        g(k)-1/12=\frac{12-s(k)}{12s(k)}
                      \ge \frac{12-s(k)}{144}.
$$
$12-s(k)$ 正是 $D$ 的乘子。故 $\mathcal P_L\ge (2k/L^2)/12+D(q)/(144L^2)$，式中 $k$ 回到点对个数。对事件内贡献最大的表取子列，若能量有界，以 $\int A(t,v)\ge\|\partial\gamma\|_{\dot H^{-1}}^2/(2C)$ 代入 (4)，在所有 $v$ 上费用均至少为 $-m\kappa_\beta+\delta/(288C\beta)$。若能量趋于无穷，用上一节的总质量界。扣除 (3) 即得 (5)。

对每份表，$D(q)$ 控制不满足两端值互为相反数的键数。故对任意固定 $r$，至多 $c_r D(q)$ 个已占据站的 $r$ 邻域会包含这样的键。其它已占据站的 $r$ 邻域从根沿任一路径读取，便是严格的正负交错。由 (1)–(3)，$k/L^2\to\lambda$ 依概率成立。给定点数非零，在表中均匀抽一枚占据点，(5) 即给所称局部结论。两种根符号的概率各一半，来自每张表的精确中性。

## 实倾斜的对偶式

对 $H\in C(D^2)$ 定义
$$
        T_\beta(H)=
           \max_{\gamma\ge0,\ m=1}
                    [\gamma(H)+R_\beta(\mu^+,\mu^-)] .
$$
若点数可变，以下用 $T_\beta^*(H)=\max(0,T_\beta(H))$，若点数固定则取 $T_\beta^*=T_\beta$。星号在这里仅是两种总数约定。以 $G_t$ 记物理恒磁源压强。按[一份势的对偶证明](../insertion/budget.md#以一份势作优化)，(2) 还等于
$$
       \inf_{\phi\in C_c^\infty}
          \left\{\int_{\mathbb R^3} G_t(F+\nabla\phi)
                   +\lambda T_\beta^*\big(W(x,y)+\phi(x)-\phi(y)\big)
          \right\}.                                                   \tag{6}
$$
事实上 $\lambda T_\beta^*$ 正是 $\gamma\mapsto -R_\beta$ 限制到 $\mathscr K$ 后的凸共轭。此函数在连续配对权上有限连续。和 $\int G_t$ 相加后沿所列梯度取下确界，在 $L^2\oplus C(D^2)$ 上仍然有限凸，局部上界由零势给出，有限下界由对角配对和零流给出，故连续。其共轭增加的正是散度约束，双共轭给 (6)。

对称的 $H(x,y)=H(y,x)$ 有 $T_\beta(H)=\max H+\kappa_\beta$。确实在一对最大值位置及其反向各放半份质量即可。特别 $F=0$ 且 $W$ 对称时，(2) 等于 $\lambda(\max W+\kappa_\beta)$，点数可变时改用正部。上界取 $\phi=0$，下界用同样的配对及 $v=0$。这给出常数化学势下的阈值位移，来源是允许异号单位点在一格之内相邻。

## 格距较大和较小的两端

**$\beta_L\to\infty$。** 仍用全部最细格，(1)–(2) 中取 $R_\beta=0$，总质量的体积阶对数为零。确实此时 $\tau_L\to0$，若 $\Gamma_L$ 趋于有限值则 (4) 相应地改为
$$
                  \int A(t,v)+\lim\Gamma_L
                              -\|\rho\|_{\dot H^{-1}}^2/(2C).
$$
后两项之和非负，见[可变间距的估计 (5)](residue.md#可变间距和荷量)。若 $\Gamma_L\to\infty$，仍可直接丢掉。表数仍至多 $\exp(O(L^2\log L))$。恢复时在[分区和簇心的构造](ground.md#由有限簇恢复任意配对)中全部使用单点簇。宏观网距 $\epsilon/L=o(L^{-2/3})$，放置不受影响。簇间能的同一换算直接给 $2C\Gamma_L\to\|\rho\|_{\dot H^{-1}}^2$，因对角项每体积为 $O(1/\beta_L)$，得所需恢复。此时无需额外的局部费用。

**$\beta_L\to0$。** 对位置边缘使用速度 $L^2/\epsilon$，允许表权的对数一致为 $o(L^2/\epsilon)$。则有未归一的弱测度好大偏差，费用在 $\mathscr K$ 上为
$$
      I_0^{\rm pos}(\gamma)
            =\frac{\mathcal B(\mu^+,\mu^-)-2mG(0)}{2C}.
                                                                    \tag{7}
$$
在外面为正无穷。总质量对数除以 $L^2/\epsilon$ 趋于 $\lambda(G(0)-1/12)/C$。这项结论只涉及配对位置，也允许在积分中插入 $e^{L^3v(F)}$ 的任一固定实 Schwartz 窗。

证明中，用 (3) 的[标量对数界](residue.md#可变间距和荷量)，得
$$
    \beta_L |D_L^{\rm sc}|
           \le c\beta_L\left[1+
                     \log\left(1+\frac{1+\mathcal P_L}{\beta_L}\right)\right]
                           =o(1+\mathcal P_L)
$$
一致于全体表。整表实验的固定窗对数除以 $L^3$ 后一致有界，由[整表极限](../localcost/limit.md#结论)在紧支总变差类上的子列应用。故每表对数在新速度下为
$$
          -\frac{\mathcal P_L-2(k/L^2)G(0)}{2C}
                                      +o(1+\mathcal P_L).
$$
表数对数至多 $O(L^2\log(L/\epsilon))=o(L^2/\epsilon)$。在[能量下界 (8)](ground.md#能量下界)舍掉低频正项，保留 $\mathcal B$。恢复时任意 $\gamma$ 都可先作同核平滑及分区平均，不须 $\partial\gamma\in\dot H^{-1}$。对每个固定的平滑分区，簇间 $L^{-2}$ 能量因带 $\beta_L$ 的系数而趋零。有限簇恢复其余部分后取对角列，得到 (7) 和总质量。按相同的谱不等式，(5) 对速度 $L^2/\epsilon$ 成立，右端改成 $-\delta/(288 C)$，所以这一端仍有交错排列的局部结论。
