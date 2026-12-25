# 传回各向同性模型的缺口

研究推导，待复核。原最近邻模型的阈值重合和排除重入均未由本路线解决。

## 已到达的范围

任意有限 $N\ge2$，最近邻射线上 $\mathcal D_N$ 等于按每行扰动的绝对总强度取闭包时，平移不变有限程有序模型可逼近的参数集。正向只须添加纵向异点键，见[有限程增键](compact.md)和[反向控制](row.md)。若允许指数尾，[乘积核](range.md)保持全部 $O(N)$ 对称，新增总强度 $t$、长度 $R\ge Ct^{-8/9}$ 即得 $m_R(t)\ge c t^{5/6}$。这里的长度随强度发散。由此不能将 $R$ 固定为一，也不能由磁化的这个下界直接取 $t\downarrow0$ 得到正数。

对[四分量弱易轴](../disorder/four.md)，同样缺少撤去易轴时的正下界。下文把二维自旋的这一步写成一个具体的流估计，说明在最简单的分量数上也缺哪一项。

## XY 的角流与热响应

沿用[易轴横向和](../xy/weak.md)的模型与自由极限。反设 $\beta_\chi<a<b<\beta_c$。取 $s\in[a,b]$，纵轴势 $uX_i^2$，$u>0$，在全格取 $h\downarrow0$。记此态为 $\mu$，$m=\mu X_o>0$。记 $\eta F=\mu(X_o F)/m$，只作线性泛函。写 $C_{ij}=\cos(\theta_i-\theta_j)$，$S_{ij}=\sin(\theta_i-\theta_j)$，对于定向最近邻键 $ij$ 令
$$
 \begin{aligned}
    H_{ij}&=(\eta-\mu) C_{ij},&
    R_{ij}&=(\mu-\eta)Y_iY_j,&
    B_i&=(\eta-\mu)X_i^2,\\
    J_{ij}&=\mu(Y_o S_{ij})/m,&
    K_i&=\mu(Y_oY_i),&
    Q_{ij}&=\mu\cos(\theta_i+\theta_j).
 \end{aligned}
$$
$H,R,B,Q$ 皆非负，$R_{ij}\le C B_i$，见[逐键比较](../axis/comparison.md)。令 $D=\sum_{\{i,j\}} H_{ij}$，$E=\sum_i B_i$。对于任意 $0<v\le1/2$，取 $I_v=[a,b]\times[v,2v]$，有
$$
          \int_{I_v} D\le C v\log(2/v),\qquad
          \int_{I_v} E\le C\log(2/v).                              \tag{1}
$$
事实上在有限盒、正场下用 $\log m_o$ 的偏导积分，先扩盒再送场到零，左端对非负项用 Fatou，右端用 $c u\le m\le1$。这也避开了任何关于体磁化可微性的预设。

在上述区域中，若有与 $v$ 无关的常数 $C$ 满足
$$
       \int_{I_v}\sum_{\{i,j\}} |J_{ij}|
                          \le C \sqrt v\,\log^C(2/v),                \tag{2}
$$
则已有矛盾。特别地，逐边的 $J_{ij}^2\lesssim H_{ij}(H_{ij}+2R_{ij})$ 配合 Cauchy 和 (1) 就足够。这里 (2) 和逐边的充分条件都未证。

确实在点 $i$ 作角度分部积分得
$$
       s\sum_{j\sim i}J_{ij}
             =\mathbf1_{i=o}-2u\,\mu(Y_o X_i Y_i)/m.
$$
由[横向 Ward 式](../xy/weak.md#与纵向响应的量级比较)所用的振幅 FKG，$0\le\mu(Y_o X_iY_i)/m\le K_i$。由[严格幂次](../xy/endpoint.md)和[弱轴逐点界](../xy/weak.md#含零场二点因子的指数界)，存在固定 $1<p<3/2$ 使 $K_i\le C(1+|i-o|)^{-p}$。所以每个半径不超过 $c v^{-1/(3-p)}$ 的立方壳都有至少 $1/(2b)$ 的向外净通量。逐壳相加并积分，(2) 左边至少为 $c'v^{1-1/(3-p)}$，这比右边大一个严格幂次。

## 双份角度实际给出的不等式

上述充分条件若把流替换为纵向二点的梯度则成立。更精确地，置 $P_i=\mu(X_o X_i)$。有
$$
 \begin{aligned}
       (P_i-P_j)^2&\le H_{ij}(H_{ij}+2R_{ij}),\\
       (K_i-K_j)^2&\le H_{ij}(H_{ij}+2R_{ij}+2Q_{ij}),\\
             J_{ij}^2&\le H_{ij}(H_{ij}+2\mu C_{ij}).              \tag{3}
 \end{aligned}
$$
三式中的第二因子有区别。特别是第三式中 $\mu C_{ij}$ 无法在全格按键求和。

取两份独立角表 $\theta=\phi+\psi,\ \theta'=\phi-\psi$，在 $\phi,\psi$ 的 Haar 先验上用两份物理权的乘积归一。取 $\langle F,G\rangle=\mathbb E F(\phi)G(\psi)$。这是半正定形式，因为指数除常数外为
$$
  2s\sum_e C_e(\phi) C_e(\psi)
       +u\sum_i\cos(2\phi_i)\cos(2\psi_i)
       +2h\sum_i\cos\phi_i\cos\psi_i .
$$
先在有限盒正场用各指数展开。下列内积都只含局部物理角矩，故可送极限。写
$$
 V_\pm=\sin\phi_o\sin(\phi_i\pm\phi_j),\qquad
 U_\pm=\cos\phi_o\cos(\phi_i\pm\phi_j).
$$
直接用和差式得
$$
 \begin{aligned}
  (2/m)\|V_-\|^2&=H_{ij},&
  (2/m)\|V_+\|^2&=H_{ij}+2R_{ij},\\
  (2/m)\|U_+\|^2&=H_{ij}+2R_{ij}+2Q_{ij},&
  (2/m)\|U_-\|^2&=H_{ij}+2\mu C_{ij},\\
  (2/m)\langle V_-,V_+\rangle&=P_i-P_j,&
  (2/m)\langle V_-,U_+\rangle&=K_i-K_j,\\
  (2/m)\langle V_-,U_-\rangle&=J_{ij}.
 \end{aligned}
$$
例如 $\sin\phi_o\cos\psi_o=(Y_o+Y_o')/2$，而 $\sin(\phi_i-\phi_j)\cos(\psi_i+\psi_j)$ 是 $\sin(\theta_i-\theta'_j)$ 与 $\sin(\theta'_i-\theta_j)$ 的平均，给出横向二点差。逐项 Cauchy 即得 (3)。这说明直接用角流替换二点梯度会漏掉一项。

## 镜面替代方案的数值障碍

用[镜面荷矩阵](../fidelity/cut.md)的 $H_D$。若能在三维自由横截面长柱中得到 $H_D\|\mu C_{ij}|_{i,j\in D}\|_{\rm op}\gtrsim1$，就能用严格幂次与该文的温度预算。要注意一般图数值不支持这个方向的统一常数。下面只给可复算的数值线索。

取两个同深二叉树，逐个识别镜像叶子作 $D$，源在两根，每边强度 $J=4$。令 $a_k=I_{|k|}(J)/I_0(J)$。在固定两根角差时，零场配分的 Fourier 系数表每加一层就按下式更新，零频归一，
$$
          F(w)_k=\frac{[(a^2w)*(a^2w)]_k}{[(a^2w)*(a^2w)]_0}.
$$
底层识别叶子为角差零，初值 $w_k=1$。给每枚叶子两侧间插入角时间 $t$，即把初值改为 $e^{-t k^2}$。深度 $n$ 时有 $H_D=-\partial_t\log (F^n w)_1|_{t=0}$，由两份半图的 Fourier 表直接得到。

在稳定点 $w$，记 $A_{kl}=a_{k-l}^2w_{k-l}$，$z=[(a^2w)*(a^2w)]_0$。偶子空间上 $DF$ 的最大特征值记作 $\lambda$，在一条指定子树插入一枚叶子荷的传递矩阵为 $A\operatorname{diag}(a_l a_{l-1})/z$，其首值记作 $t_1$。后一式来自指定子树的两根边上荷相差一，未指定子树仍按 $a^2w$ 卷积。将模式截到 $|k|\le30$，迭代归一化再对两个矩阵取谱，得 $\lambda$ 约 $0.51$、$t_1$ 约 $0.93$，故 $2\lambda t_1^2$ 约 $0.89$。若核对截断误差及长树极限，前一因子控制热响应的每层比率，$2t_1^2$ 控制叶子行和的增长率。此处没有给误差包络或严格反例，更不能将树的数值外推到平坦格面。
