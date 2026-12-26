# 完整弱白噪声报告的同步得分

**研究推导，待复核。** 取[同步磁矩](motion.md)的三维自由 XY 磁场极限。要求 $0<q=2\Delta<3/2$，例如[非零全格距极限](../endpoint/strict.md)。不用标准柱曲率、正边界估计或环壳 Markov 性。固定单位开方块 $D$，实 Hilbert 空间 $H=L^2(D;\mathbb R^2)$。给定光滑速度 $v$，取以恒等为起点的局部微分同胚流 $g_z$，生成元为 $v$。在 $D$ 读
$$
 Y_z=W+\tau\Phi_z,\quad
 \Phi_z(x)=|\det Dg_z(x)|^{\Delta/3}\Phi(g_z(x)).
$$
$W$ 是独立标准白噪声，$\gamma$ 是其律。$Dg_z$ 表普通导数，以下 $\nabla_W$ 表白噪声方向的梯度。格上的观测只用光滑磁窗，完整报告用其投影极限。

## 密度和一阶导数

令 $p_z$ 为 $Y_z$ 相对 $\gamma$ 的密度，$p=p_0,\dot p=\partial_z p_z|_0$。给定任意固定 $2\le P<\infty$。取充分小的固定 $\tau>0$，则
$$
   p,\dot p,p^{-1}\in L^P(\gamma),\quad
   \nabla_W p,\nabla_W\dot p\in L^2(D;L^P(\gamma)).
                                                                    \tag{1}
$$
最后的范数是先对随机量取 $P$ 阶，再对位置取二阶，含两种颜色的和。对 $z$ 在零附近，$p_z$ 在前述正阶范数及梯度范数中可连续微分。零点处 $\dot p,\nabla_W\dot p$ 的界均至多 $C_{D,P}\|\nabla v\|_\infty$。

具体地，$I_n$ 是相对 $\gamma$ 的第 $n$ 阶对称 Wiener 积分，$\|I_n(F)\|_2^2=n!\|F\|_{H^{\otimes n}}^2$。以 $S_{n,z}$ 表 $\Phi_z$ 的 $n$ 阶磁矩，含全部坐标，则
$$
   p_z=\sum_{n\ge0}\frac{\tau^n}{n!} I_n(S_{n,z}),\qquad
   \dot p=\sum_{n\ge1}\frac{\tau^n}{n!} I_n(\mathcal V_n S_n).
                                                                    \tag{2}
$$
由[同步运动的式 (1)](motion.md)及 $g_z$ 的局部双 Lipschitz 性，两列确定核及一阶导数的范数上界为 $C^n\sqrt{n!}$，指数中可吸收颜色数。这里对 $z$ 的导数是 $\mathcal V_n S_n$ 按流拉回，速度与流相容，分布等式由该文的对角截断得到。拉回在 $L^2$ 上强连续，故各阶核在 $L^2$ 中连续可微。

按高斯超收缩，每个 $n$ 阶项在 $L^P$ 只多 $(P-1)^{n/2}$。梯度把 $I_n(F)$ 变为 $n I_{n-1}(F(x,\cdot))$，故在上述混合范数只多因子 $\sqrt n$ 及同一超收缩费用。小剂量下两级数及梯度绝对收敛。对任意有限组光滑窗与白噪声指数测试配对，由磁矩次高斯界，第一式给出加噪磁场的特征函数。因此它确是密度。统一取一列稠密窗的坐标实现白噪声空间即可。

为得负矩，先对较大的固定剂量 $a\tau$ 保留二阶界，再把报告乘 $a^{-1}$ 加独立补足白噪声。对应密度正是 Ornstein–Uhlenbeck 平滑。由[正反超收缩](../../non-gaussianity/transport/density.md#把分母从匹配高斯换成真报告)，取 $a^2\ge2(1+P)$，有
$$
           \|p\|_{-P}\ge\|p^{(a\tau)}\|_{1/2}
                       \ge\|p^{(a\tau)}\|_2^{-2}.
$$
最后一步由一阶范数为一及 Hölder。可先在有限坐标上应用，再用 Fatou。于是 $p$ 几乎处处严格正，(1) 成立。任意高阶的断言均是先固定阶数，再取足够小的剂量。

## 真实数据下的得分

写 $\mu=p\gamma$，定义
$$
                            S=\dot p/p .
$$
对有限秩正交投影 $P_j$，令 $\mathcal F_j$ 表其白噪声坐标，$p_j,\dot p_j$ 表相应边缘密度及导数，$S_j=\dot p_j/p_j$。若 $P_j\to1$ 强收敛，不要求逐次嵌套，则缩小一次固定剂量后有
$$
 \begin{split}
      S_j&=E_\mu[S\mid\mathcal F_j]\longrightarrow S
                                          &&\text{于 } L^8(\gamma),\\
 \nabla_W S_j&\longrightarrow \nabla_W S
                                          &&\text{于 } L^2(D;L^8(\gamma)).
 \end{split}                                                        \tag{3}
$$
这里第二行只要在每阶确定核上使用正交投影，再对其余的随机指标作超收缩。无须把任意正交投影当作混合范数的压缩。

证明时，在 (1) 取足够大的固定 $P$，例如 $256$。$p_j,\dot p_j$ 各为原量的高斯条件期望，在 $L^P$ 收敛。可先对有限混沌用 (2)，每阶确定核上作用 $P_j^{\otimes n}$，然后用几何尾。梯度亦然。$p_j^{-1}$ 由 Jensen 有同一高矩界，故也在各较低阶收敛。用
$$
           \nabla_W S_j=p_j^{-1}\nabla_W\dot p_j
                        -p_j^{-2}\dot p_j\nabla_W p_j
$$
及 Hölder 得 (3)。分母可先加正数再撤去，梯度按高斯 Sobolev 闭包解释。这也给出 $\nabla_W S$ 的同一公式。$\nabla_W$ 对有限组观测就是通常的实数据梯度。

取 $v=K_e$，$e$ 为一固定单位向量。则
$$
        \boxed{\qquad
        E_\mu\|\nabla_W S\|_H^2=0
          \quad\Longleftrightarrow\quad
                         \text{全磁场共形协变。}\qquad}             \tag{4}
$$
事实上，若梯度为零，$\mu,\gamma$ 等价，故由高斯 Poincaré 不等式 $S$ 为常数。$E_\mu S=0$ 给 $S=0$，(2) 的混沌正交性给所有磁矩的 $\mathcal V_n S_n=0$。在互异点由实解析性得逐点式，平移伸缩可送入 $D$，转动给所有方向。沿流积分见[一阶恒等式到共形](../../ising-ii/mesh.md#第三步从一条-ward-缺损到全部相似变换和反演)。分布及场律由无接触质量与磁指数矩确定。反向则由 (2) 直接得 $S=0$。由于反号对称，$S$ 关于整体数据为偶，$\nabla_W S$ 为奇，尤其
$$
                           E_\mu\nabla_W S=0 .
$$
