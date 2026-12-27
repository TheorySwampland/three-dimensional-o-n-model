# 与全部格点磁坐标正交的慢变量

**研究推导，待复核。** 三维最近邻零场单位球面，固定有限 $N\ge3$。在[偶周期磁化率端点](../../continuity/endpoint.md)先取原温度周期热力学极限。假设 W 和 $3/2<\rho<2$ 宽二荷纪录，按[磁链](../tensor/apply.md)取共同子列。假定其普通磁核 $G$ 的正 Yukawa 测度至少有两个不同的支撑点。目标是构造一个可作方差检验的实读数。先在无限横层上保持**精确正交**，再在有限盒中作有梯度界的逼近。

## 结论

记 $S_j$ 为第 $j$ 层的全部自旋，以 $\Pi_j$ 表给定它的条件期望。这里 $j$ 是格点高度。可在区间 $|j|\le R$ 内取一列单层读数 $F_{j,R}(S_j)$，使
$$
  Z_R=R^{-1}\sum_{|j|\le R} F_{j,R}(S_j),\qquad
  \boxed{\quad
       \mathbb E[Z_R s_x]=0\quad (x\in\mathbb Z^3),\qquad
              Z_R\ \Longrightarrow\ \mathcal N(0,1).
              \quad}                                                \tag{1}
$$
有全部固定阶矩收敛。$F_{j,R}$ 是同一轴上的向量观测的分量，同时反转全体自旋时变号。对[整盒报告](sector.md)的任意固定报告盒及固定磁精度上界，所有允许的自适应方案一致满足
$$
 \boxed{\qquad
       \|\mathbb E[P(Z_R)\mid\mathcal F]-\mathbb E P(\xi)\|_p\to0 ,
                 \quad \xi\sim\mathcal N(0,1).
          \qquad}                                                   \tag{2}
$$
这里 $P$ 为任意固定多项式或有界连续函数，$1\le p<\infty$。例如对任意 $T,M$，可以读 $Q_{MR}$ 上各色精度 $2T/(R^3 g_R)$ 的全报告。结论也适用于同侧多批或跨面报告。即使在盒内也没有要求信号值分离或预留空带。

## 沿时间消元

用 $T$ 记[整层一步转移](../../ising-ii/plane.md)，它是正自伴 Markov 收缩。各层的函数空间按平移识别。取任一实单层量 $A$，令
$$
   B_j=[(I+T^2)A](S_j)-(TA)(S_{j+1})-(TA)(S_{j-1}).
$$
直接从两方向作条件期望，得
$$
         \Pi_i B_j=\mathbf1_{\{i=j\}}[(I-T^2)A](S_j).               \tag{3}
$$
事实上给定截至 $j-1$ 或从 $j+1$ 开始的任一整侧也得零。于是只须令 $(I-T^2)A$ 与**同一层**自旋正交。为此用两份磁预测在横向交叉卷积。

令 $X_{j,u}=\sqrt{2/g_R}\,s^1_{(j,u)}$，$u\in\mathbb Z^2$，$\tau_u$ 表横向平移。取实非负非零 $h\in C_c^\infty((3,4)\times\mathbb R^2)$，令 $h_1=h,\ h_2(t,z)=h(t-1,z)$。取
$$
  A_l=R^2(I-T)^2\Pi_0 X_R(h_l),\qquad
  X_R(h_l)=R^{-3}\sum_{j,u}h_l(j/R,u/R) X_{j,u}.
$$
定义
$$
 \begin{aligned}
    w_l(u)&=R\,\mathbb E\big\{[(I-T^2)A_l](S_0)X_{0,u}\big\},\\
    A=A_R&=R^{-2}\sum_u
        \big[w_2(u)\tau_u A_1-w_1(u)\tau_u A_2\big] .
 \end{aligned}                                                      \tag{4}
$$
于是 $R\,\mathbb E\{[(I-T^2)A](S_0)X_{0,u}\}$ 为两份相同卷积之差，严格为零。其它轴由反射给零。取非零 $\eta\in C_c^\infty((-1,1))$，记 $\eta_j=\eta(j/R)$。先以
$$
   \widetilde Z_R=R\sum_j\eta_j B_j
           =R^{-1}\sum_j\widetilde F_{j,R}(S_j),\qquad
   \widetilde F_{j,R}=\eta_j R^2(I-T)^2 A
                 -R^2(\eta_{j+1}+\eta_{j-1}-2\eta_j)\,T A           \tag{5}
$$
作未归一读数。由 (3) 已得精确正交。

## 格距一致的控制

对任意固定整数 $k\ge0$，$R^k(I-T)^k\Pi_0 X_R(h_l)$ 等于在窗权处作同阶格差分以后再预测。确实 $T\Pi_0 X_R(h_l)$ 只把该窗朝远处移一层。格差分权按通常磁窗单位一致有界，支撑和零面仍有正距，故[磁矩界](../../phase-diagram/charge.md)及条件 Jensen 给出全部固定阶矩上界。该论证也给格差分窗向固定连续导数窗的任意固定阶逼近。

在 (4) 中，
$$
                    |w_l(u)|\lesssim (1+|u|/R)^{-4}.               \tag{6}
$$
$|u|=O(R)$ 时把差分全放到窗上，用分离二点上界即可。更远时将三次一格或两格差分全放到核上。取最大位移坐标作时间，利用[正转移和谱锥](../../continuity/prediction.md#逐点的尺度比较)，每次差分的乘子至多为能量的常数倍，预留固定步数支付负向位移。用一半间隔付这三次能量，余下的轴向磁二点至多为 $C g_R R/|u|$，得 (6)。这也说明保留两次 $(I-T)$ 的用处。

因此 (4) 的级数在任意固定阶绝对收敛，且
$$
     \sup_R\|R^k(I-T)^k A\|_p<\infty\qquad(k\ge0,\ 1\le p<\infty).
                                                                    \tag{7}
$$
(5) 中的单层函数一致有界于各固定阶，每份都是真实体积磁窗的单层预测。若将 (4) 限到 $|u|\le MR$，则 (7) 的尾部为 $O_{k,p}(M^{-2})$。截断后可用有限个固定平移作横向 Riemann 和逼近，误差可先在格距上取上极限再令网格宽度趋零。这是由于平移光滑窗时，各阶格差分的平移误差均按通常窗单位一致小。而 $w_l(u)$ 在 $u/R$ 的紧集上有连续的一致极限，用已移回窗上的差分和分离二点即可。

沿时间的 Riemann 和也可换成有限表。在同一单层函数 $F=\widetilde F_{j,R}$ 的两次平移之间有
$$
     \mathbb E|F(S_0)-F(S_d)|^2
       =2\langle F,(I-T^d)F\rangle\lesssim d/R\qquad(d\ge0)
$$
由 (7) 直接给出，而 $j/R$ 只进入两项一致 Lipschitz 的系数。这证明二阶逼近，高阶用插值。因此 $\widetilde Z_R$ 可在任意固定阶逼近为有限个固定层的体积窗预测的线性组合，误差在先格距、后改善逼近时趋零。这些逼近量均按[跨面报告](sector.md)使用。

## 正方差

记 $p$ 为横向频率，$m$ 为质量。按[带内磁创新的谱表示](../frame/strip.md#两端预测的联合逼近)，写
$$
   \omega=\sqrt{|p|^2+m^2},\qquad
       d\ell_p(m)=d\sigma(m)/(2\omega),\qquad
           d\ell=\frac{d^2p}{(2\pi)^2}\,d\ell_p(m).
$$
一份 $\Pi_0 X_R(h_l)$ 的极限向量为
$c_l=\int e^{-t\omega}\widehat h_l(t,p)\,dt$，故
$$
     a_l=\omega^2c_l,\qquad
     d_l(p)=\int 2\omega\,a_l(p,m)\,d\ell_p(m),\qquad
     a=d_2 a_1-d_1 a_2                                                \tag{8}
$$
分别是 $A_l$ 的向量、$w_l$ 极限函数的横向 Fourier 变换、$A$ 的向量。这里横移 $\tau_u$ 在位置上加 $u$，对权的 Fourier 变换取 $e^{-\mathrm i p\cdot u}$。
式 (8) 也可直接由反射核对每份已差分窗取极限，再用 (6) 做横向卷积。给定任意两个这样的预测算内积时，$R^k(I-T)^k$ 在极限总是乘 $\omega^k$。这只是在正距两端的光滑窗上分部积分，因而包含连续质量谱。

由 (3) 与 (5)，
$$
 \begin{aligned}
     \mathbb E\widetilde Z_R^2
       &=\frac1R\sum_j \eta_j
          \left\langle R(I-T^2)A,\widetilde F_{j,R}\right\rangle\\
       &\longrightarrow
         \int 2\omega |a|^2
                \left(\omega^2\int\eta^2+\int|\eta'|^2\right)d\ell .
 \end{aligned}                                                      \tag{9}
$$
末值严格正。事实上 $a_2=e^{-\omega}a_1$。在足够小的非零 $p$ 上，$a_1$ 的实部在每个有限质量处严格为正，因 $h$ 非负、非零且横向支撑有界。因此 $d_1$ 非零，而 $d_2/d_1$ 不会在两个不同的支撑点同时等于 $e^{-\omega}$。可取 $Z_R=\widetilde Z_R/\|\widetilde Z_R\|_2$，$F_{j,R}$ 相应除以此范数。前述有限表逼近和[各面共同的高斯极限](sector.md#一次消掉最晚的真面)给出 (1) 及各固定阶的矩收敛。

## 报告以后

只须对给定盒的总精度 $T I$ 整盒报告 $Y$ 证明 (2)，其它方案按[精度模拟](../posterior/prediction.md#一个强观测可以模拟整个试验)再收缩。取固定频率 $t$。对任何 $|\phi|\le1$，
$$
       \mathbb E[e^{\mathrm i t Z_R}\phi(Y)]
                        -e^{-t^2/2}\mathbb E\phi(Y)\to0              \tag{10}
$$
且收敛一致。确实先将 $Z_R$ 换为前述有限表线性组合，误差按 $|t|$ 乘二阶逼近距离估计。按[跨面报告 (3)](sector.md#一次消掉最晚的真面)换成同协方差高斯后，可在同一联合高斯空间放回 $Z_R$，代价仍是同一个二阶距离乘 $|t|$。此时由格点上的精确正交，放回的量为标准高斯且与整盒报告独立。用总变差换回 $\phi$ 的均值并送逼近误差至零，得到 (10)。由与该文相同的截断、逼近和高矩收缩可得 (2)。

(3) 另给出 $\mathbb E[Z_R\mid S_j,\ j\le-R]=0$ 及从 $R$ 起的反向版本，均在每个充分大的格距分母处严格成立。没有据此把左右两个外侧的资料合在一起。这里的正交和报告结论是多质量反设的后果，仍须证明真实模型不容许相应的低梯度函数。
