# Q1　真实记录的单向平方代价

取 $N\ge3$，$0<\alpha<\theta$。写 $p_t(q)$ 为沿 $X$ 均匀场 $q$ 下的极限每点压强，$I_t(x)=\sup_{q\ge0}\{qx-p_t(q)+p_t(0)\}$，$m_t=m_*(t)$。令
$$
          \eta=\frac{N-1}{2}(\alpha^{-1}-\theta^{-1}) .
$$
先在逆温 $t$ 的真实零场自旋上取[边报告](freeze.md)，$s_i=(X_i,u_i)$，$H_i=\sum_{j\sim i}G_{ij}$。对任意参数 $w>0$，只保留下列每点一个数的记录
$$
          r_i=|H_i+t w u_i| .
$$
改变 $w$ 只用到同一份自旋和边噪声。它们按原模型产生，无条件独立性要求仅作用于外加噪声。

## 一　可直接用的判据

在 $\alpha$ 的平移遍历态 $\nu_\alpha^v$ 上取 $r$，在 $\theta$ 的任意零场 Gibbs 态上取 $r'$。令 $0\le\varphi\le\pi/2$，$v^\varphi$ 是将 $v$ 朝与 $v_X$ 同号的纵轴方向转动 $\varphi$ 所得的单位向量，$v_X=0$ 时取正向。取 $\varphi$ 不超过原夹角，且
$$
     \delta=\eta-(12+\alpha w)\varphi\ge0,\qquad
     x_*=\sqrt{\alpha/\theta}\,m_\alpha |v^\varphi_X| .
$$
可直接令 $\varphi=0$，也可从 $v_X=0$ 出发用正角。

记 $P_b^w$ 为 $|b e+\sqrt w\,Z|$ 的一维分布，其中 $b\ge0$，$e$ 为固定单位向量，$Z$ 为 $N-1$ 维标准高斯。定义
$$
  C_w(r,r')=D\!\left(P^w_{\min(r',\,r+\delta)}\,\middle\|\,P^w_{r'}\right)
           \le \frac{[r'-r-\delta]_+^2}{2w}.                        \tag{1}
$$
$D$ 是相对熵。上界由取长度前同协方差高斯的相对熵及数据处理得到。用 $V=l^3$ 表示盒 $\Lambda$ 的体积。

**定理。** 任意全格耦合几乎处处满足
$$
       \boxed{\quad
        I_\theta(x_*)\le
            \liminf_l\frac1V\sum_{i\in\Lambda} C_w(r_i,r'_i).
         \quad}                                                     \tag{2}
$$
若两边缘及耦合同时平移不变，则特别有
$$
       I_\theta(x_*)\le\mathbb E C_w(r_0,r'_0)
              \le (2w)^{-1}\mathbb E[r'_0-r_0-\delta]_+^2 .          \tag{3}
$$
例如在 $v_X=0$、$\varphi>0$、$m_\alpha>0$ 时，若对某个 $w$ 能使右端任意小，则 $m_\theta\ge x_*>0$。只要 $I_\theta(x_*)>0$，就有严格的距离要求，不需要目标磁化率有限。

## 二　补上独立的单点噪声

在每个格点补充观测
$$
            D_i=t w u_i+\sqrt w\,Z_i ,
                \qquad \widehat a_i=|H_i+D_i| .
$$
给定原自旋和全部边报告，其长度记录 $\widehat a$ 的各点条件独立，条件律为 $\prod_i P^w_{r_i}$。因为该乘积只依赖 $r$，只给定 $r$ 时同样成立。这里没有把各点的 $r_i$ 假设为独立。

给定全部边报告、单点报告和盒外自旋，单点报告的似然在指数中增加
$$
             t D_i\cdot u_i-\frac{t^2w}{2}|u_i|^2 .
$$
因此[条件核](signal.md)内只需改用 $\widehat a_i$ 和对角系数 $d_i=6+t w$。后一个数随 $t$ 增加，正好可用[最优纵向矩比较](margin.md)式 (1)。

记上述新核正纵边界下的缩放磁化盒平均为 $A^w_{t,\Lambda}(\widehat a)$，在同一核下 $q\sum_{i\in\Lambda} S_i/\sqrt t$ 的指数矩为 $\mathcal L^w_{t,q}(\widehat a)$，其中 $S_i=\sqrt t\,X_i$。有
$$
 \begin{aligned}
 A^w_{t,\Lambda}(\widehat a)&\longrightarrow \sqrt t\,m_t|v_X|
                   &&(\nu_t^v\text{ 与报告的联合律几乎处处}),\\
 \mathbb E\mathcal L^w_{t,q}(\widehat a)&\le
     e^{C_t l^2} Z_{\Lambda,t}(q)/Z_{\Lambda,t}(0)
                   &&(\text{任意零场 Gibbs 态},\ q\ge0).
 \end{aligned}                                                     \tag{4}
$$
这里 $Z$ 用自由盒。两式按[固定记录的恢复证明](freeze.md#二从标量模型恢复纵磁化)逐步适用。新增单点报告不跨边界，改全正边界的密度比不变。符号夹逼和振幅 FKG 仍成立。条件期望改对两类报告取，恢复横向均值的 $B_\Lambda$ 仍只用边报告，故 Jensen 的高斯误差也不变。第二式直接用密度比和 DLR 回到原模型。

## 三　单点半径的有序耦合

当 $0\le b\le c$ 时，$P_b^w\preceq P_c^w$。
固定高斯向量在 $e^\perp$ 上的部分即可，沿 $e$ 的正态变量落入固定对称区间的概率随均值非负增加而下降。又用同一个 $Z$ 可得 $P^w_{b+\eta}$ 由 $P_b^w$ 向右平移 $\eta$ 后的律支配。

将原样本整体旋转 $\varphi$，保留边噪声，得到 $r^\varphi$。逐点有
$$
      |r_i^\varphi-r_i|\le(12+\alpha w)\varphi .
$$
于是 $b'_i=\min(r'_i,r_i+\delta)\le r_i^\varphi+\eta$。令 $Q=\bigotimes_{i\in\Lambda}P_{b'_i}^w$，$P'=\bigotimes_{i\in\Lambda}P_{r'_i}^w$。由上面的两种一维比较，可将 $Q$ 与 $\prod_i P_{r_i^\varphi}^w$ 用各点独立的共同分位数耦合，得到 $\widehat a''_i\le \widehat a^\varphi_i+\eta$。所以
$$
 \mathbb E_Q A^w_{\theta,\Lambda}
       \ge \int A^w_{\alpha,\Lambda}\,d\!\bigotimes_{i\in\Lambda}P_{r_i^\varphi}^w
       =: F_\Lambda(r^\varphi).
$$
由 (4)，$F_\Lambda(r^\varphi)\to\sqrt{\alpha}\,m_\alpha |v^\varphi_X|$ 几乎处处。确实在固定无限 $r^\varphi$ 下可一次取全格独立噪声，先用 Fubini 再用有界收敛。任意只给定两份记录的耦合，可以按原条件律补上生成 $r$ 的自旋与边报告。

## 四　向目标记录付出相对熵

由相对熵变分界和 Jensen，对每一对记录均有
$$
 \begin{aligned}
   \frac1V\log\mathbb E_{P'}\mathcal L^w_{\theta,q}
    &\ge\frac1V\mathbb E_Q\log\mathcal L^w_{\theta,q}
         -\frac1V D(Q\|P')\\
    &\ge\frac q{\sqrt\theta} F_\Lambda(r^\varphi)
                 -\frac1V\sum_i C_w(r_i,r'_i).
 \end{aligned}                                                     \tag{5}
$$
左端只依赖 $r'$。由 (4) 第二式和 Markov 不等式，几乎处处对所有正有理 $q$，左端上极限不超过 $p_\theta(q)-p_\theta(0)$。移项取极限并对 $q$ 优化即得 (2)，取期望用 Fatou 得 (3)。

还有一个有限盒版本。令 $0<z<x_*$，$q>0$，$\epsilon>0$。在任何盒耦合下，同时有
$$
    F_\Lambda(r^\varphi)\ge z\sqrt\theta,\qquad
    \frac1V\sum_i C_w(r_i,r'_i)
             \le qz-p_\theta(q)+p_\theta(0)-\epsilon
$$
的概率至多 $\exp[-\epsilon V+o(V)]$，直接由 (5) 和 (4) 得到。若耦合只给出 $r,r'$ 则按上文扩充第一边缘。第一项不满足的概率随盒长趋零。因此在低于 $I_\theta(x_*)$ 的任一固定代价水平下，即便每盒另选耦合，达到该低代价的概率仍趋零。

此处的单向平方代价作用于加了 $tw u_i$ 而尚未加独立单点噪声的记录。不能把 (3) 原样用于 $w=0$ 的边记录，也不能在令 $w$ 增大时保持 $r_i,r_i'$ 不动。尚需控制真实记录的最小代价。
