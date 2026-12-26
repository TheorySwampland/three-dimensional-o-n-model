# 有号空间磁窗在自适应观测下的响应

**研究推导，待复核。** 三维最近邻零场单位球面，固定有限 $N\ge3$。在偶周期磁化率端点先取周期热力学极限，假设 W 和可积二荷纪录，取[全部磁坐标的报告](observe.md)的共同子列。$Y$ 为主特征值单位的全格磁读数，$K$ 为单色协方差，$K v=v$，$\|v\|=1$，$\eta$ 用正主窗 $v$ 在原图的四阶亏损四次根。以下的窗可以变号，也不要求宏观平滑。

## 结论

取固定单位实色 $e$，在所有确定实窗 $f$ 中要求 $|f_i|\le C v_i$。写 $F=f\otimes e,\ M_f=F^{\mathsf T}Y$，在向量上以 $K$ 表同时作用于各色。对[自适应报告](observe.md#实验与结论)的 $\Lambda\preceq T I$ 和 $b$，设
$$
 \begin{aligned}
     H_f&=M_f+(K F)^{\mathsf T}(\Lambda Y-b),\\
     Q(f,g)&=F^{\mathsf T}K G+(K F)^{\mathsf T}\Lambda K G,
                           \qquad G=g\otimes e .
 \end{aligned}
$$
$T$ 任意固定。对每个固定 $1\le p<\infty$ 及整数 $k\ge3$，有 $a>0$，一致满足
$$
 \boxed{\begin{aligned}
      \mathbb E[H_f\mid\mathcal D]&=O_{L^p}(\eta^{1+a}),\\
      \operatorname{Cov}(H_f,H_g\mid\mathcal D)
                     &=Q(f,g)+O_{L^p}(\eta^{2+a}),\\
      \operatorname{cum}(H_{f_1},\ldots,H_{f_k}\mid\mathcal D)
                     &=\operatorname{cum}(M_{f_1},\ldots,M_{f_k})
                                          +O_{L^p}(\eta^{k+a}).
 \end{aligned}}                                                     \tag{1}
$$
一致是指系数、实验可以随格距选取，未对看过报告后才选的空间窗取上确界。所有列共用同一原色，允许 $\Lambda$ 混合颜色。

特别，读完整 $W=\sqrt T Y+\xi$。对同样一批有号窗 $g_j$，记
$$
                      f_j=(I+T K)^{-1}g_j.
$$
则
$$
 \boxed{\begin{aligned}
   \mathbb E[M_{g_1}\mid W]
      &=\sqrt T\, (K F_1)^{\mathsf T}W+O_{L^p}(\eta^{1+a}),\\
   \operatorname{Cov}(M_{g_1},M_{g_2}\mid W)
      &=g_1^{\mathsf T} K f_2+ O_{L^p}(\eta^{2+a}),\\
   \operatorname{cum}(M_{g_1},\ldots,M_{g_k}\mid W)
      &=\operatorname{cum}(M_{f_1},\ldots,M_{f_k})+O_{L^p}(\eta^{k+a}).
 \end{aligned}}                                                     \tag{2}
$$
事实上 $\|f_j\|\le\|g_j\|$，$|(K f_j)_i|\le\sqrt{(K^2)_{ii}}\|f_j\|\lesssim v_i$ 由[普通核的平方和](../largefield/pressure.md#初始强场的重叠)。故 $|f_j|\le C_T v$，可代入 (1)。完整报告的后验只有真实实场，因为 $\|Y\|^2$ 是常数。

## 一次正对角变换

先假定 $c v_i\le f_i\le C v_i$ 且 $f^{\mathsf T} K f=1$，$c>0$ 固定。对各色使用相同正对角阵 $R$，定义
$$
   r=K f,\qquad R_{ii}=\sqrt{f_i/r_i},\qquad
       \widetilde Y=R Y,\quad \widetilde K=R K R,\quad
             \widetilde v_i=\sqrt{f_i r_i}.
$$
因 $c v\le r\le C v$，$R$ 及其逆范数一致有界。$\widetilde K\widetilde v=\widetilde v$，$\|\widetilde v\|=1$，$\widetilde K$ 逐项非负，故算子范数为一。主读数成为 $M_f$。由[两对变量正性](../summable/average.md#两对变量的正性)，$\widetilde\eta\asymp\eta$。

下文说明[报告定理 (1)](observe.md#实验与结论)对这套变量仍然适用。一经证明，把报告矩阵改成 $J_i R^{-1}$，总精度至多 $C'T I$，且
$$
   R\widetilde v=f,\qquad R^{-1}\widetilde v=r .
$$
所以在原空间恰得到 $H_f,Q(f,f)$ 的公式。这里只改写坐标，没有改变原模型的自旋及边权。

## 可直接转用的几何输入

沿以下证明，改后的 $P$ 和逐胞投影均用 $\widetilde v$。有
$$
       \widetilde v_i^2\asymp R_{\rm box}^{-3},\qquad
        \frac{\widetilde K_{ij}}{\widetilde v_i\widetilde v_j}
                              =\frac{K_{ij}}{r_i r_j}.
$$
$R_{\rm box}$ 表本页的格盒边长。于是[核矩 (5)](strong.md#大矩阵元的行集合)所需的 $q>2$ 可不变。[核的双差分 (9)](cell.md#在核的两个变量上同时取差分)也不变。确实分母改为 $r_i$ 后只需 $\left|r_i-r_{i'}\right|\lesssim v_i/R_{\rm box}$ 于相邻点。对 $K f$ 求差，由 $f\le C v$ 和普通核的一次差分求和即可，因为 $\rho+1<3$。不需对 $f$ 作差分。

记 $S_f$ 为[实场比较](strong.md#一张有限图上的比较)用的矩阵 $B$，用原 $Y$ 坐标，场窗取 $f$。对任意实列 $x$ 有
$$
       S_f(x,x)=S(x,x;f,f)\le C^2 S(x,x;v,v)=C^2 S_v(x,x).
$$
这是因 $S(x,x;i,j)\ge0$，即使 $x$ 带号也成立。故改后矩阵
$\widetilde S=R S_f R$ 由 $C^2R S_v R$ 在半正定序下支配。特别[小簇上的亏损估计 (8)](../duplicate/shell.md#把亏损估计到小簇上)无需对 $f$ 重新作真点的多项式插值。

具体地，若非负列 $g$ 关于 $\widetilde v$ 具有[横轴计算 (4) 前的两项质量界](axis.md#两种列的二次型)，则 $Rg$ 关于 $v$ 具有同一界，因为 $(Rg)_i v_i/(\widetilde v_i g_i)=v_i/r_i$ 在非零位置一致有界。把改后的胞投影作用于 $g$ 后也一样，因每胞内按 $\widetilde v_i^2$ 摊平仍保护两项界。因此所引原始 $S_v$ 的近点、边界与远处估计都适用。对于需要逐项非负的上界阵，使用 $R S_v R$ 即可，迹按每一列用 $S_v(u,u)\lesssim\tau K[u]$，$u\ge0$。

[空轴的增长阶数](axis.md)中其余的输入只用核界、双差分、非负窗的空轴实根、实场比较和小簇质量分档。前两项已处理，正对角变换不影响后面的实根和比较，开边仍在同一张图上抽，胞的 $v_i^2$ 质量仍与原来可比。因此[纵轴与横轴的同阶增益 (1)](longitudinal.md#结论)可沿用，只需 $|\widetilde\eta\,h|$ 有界。其同号核小量由上面的 $q>2$ 给出，复角证明只动颜色。这就给出[固定高模门槛 (2)](short.md#任意指定的高模矩系数)。该推导也只用低空间模式数、双差分和[实场各阶累积量](../continuation/response/ising.md#单层与实场)，故门槛可对 $f$ 一致。

## 只用小权的逐次张量

[小报告的傅里叶增益](observe.md#先对主模的傅里叶变量完成平方)用了[极点参数的小复邻域 (2)](degree.md#极点参数的小复邻域)，其整份阶乘平方和在权一附近有结论。这里并不需要预先证明变换后的临界压强。只须该式改为一个固定小权 $b>0$，
$$
      \sum_{j\ge0} b^j
            \|\partial_u^k(\widetilde A_j(u)
                -\widetilde l_R(u)\widetilde A_j^*)\|_{\rm F}^2
                               \lesssim\widetilde\eta^{c_1}
                                                                    \tag{3}
$$
于同一复小邻域，每个固定 $k$ 都可取 $c_1>0$。字母按照所引页，使用变换后的信号。

为证 (3)，在[逐次误差 (1)](degree.md#实参数的估计)保留第一式，因低模证明只用上面的几何、实场协方差及累积量。第二式改成 $C^{j+1}$，用[中心化张量](longitudinal.md#同号与异号的区别)及高斯配对即可，对两份真实层间重叠取绝对 $j$ 次幂时向上取偶数次。给复参数时多损失 $e^{|\Im u|^2/\widetilde\eta^2}$ 仍同原证。复大圆的交错根计算适用于正窗 $f$，原始腿只是多乘正系数。于是可在 $j\le c_0\log(1/\widetilde\eta)$ 用该文的实小量和复大圆多项式截断，$c_0>0$ 足够小。在更高的 $j$，不能只用 $b^{j/2}$ 来吸收 Cauchy 的 $\widetilde\eta^{-k}$ 而要求 $b$ 与阶数无关。这里可先将张量乘 $(2b)^{j/2}$，取 $b$ 足够小使其在实参数上有 $e^{-j}$ 衰减。这样加权张量满足该文 (1) 两式和 (3) 的大圆界，按该文原来选取两段次数即可证明本页 (3)。

在[小报告估计 (8)](short.md#小报告上的幂次改进)的求和中，(3) 只使 $l$ 次张量右边多出 $b^{-l/2}$，故上界中 $2^{j/2}e^{C_T|\xi|^2}$ 改成 $(2/b)^{j/2}e^{C_{T,b}|\xi|^2}$。先选小的次数及频率常数，仍有同一正幂增益。含主模的[傅里叶换元](observe.md#先对主模的傅里叶变量完成平方)亦同。

最后，[高精度报告的弱正矩 (4)](precision.md#在高模式上截断次数)只用[全盒似然界](../fock/renyi.md#尺度和结论)。因 $R$ 范数有界，在变换后坐标中的报告相对原图只增大固定倍的精度，故可直接用。至此报告定理所需的全部输入可同时转用。

## 由正窗到有号窗

正窗 $c v\le f\le C v$ 若未归一，方差处于固定正紧区间，按齐次性恢复。对任意 $|g|\le C v$，在 $f=v+t g$ 取 $|t|\le1/(2C)$，已属于上面的范围。条件累积量、原累积量的差以及一、二阶相应的差，给定报告后都是 $t$ 的次数不超过当前阶的多项式。取当前阶加一处固定节点，读最高次项即得 $g$ 自身重复的结论，误差仍在同一阶的均值中控制。用实极化分开各个 $g_j$，每次合并后的窗也只多一个固定倍，得到 (1)。

特别给定[带外窗](../overlap/outside.md)的有限组有号体测试，若系数按本页的主模单位逐点受 $v$ 支配，则可在同一个全报告后使用 (2)。与[薄带复原](../onset/noisy.md)所需的微观剂量仍有距离。这里的精度上界固定在主磁单位。
