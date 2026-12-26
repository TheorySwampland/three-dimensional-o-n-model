# 逐层树规范和累积行列式的标量二次系数

**研究推导，待复核。** 延续[小场一步](window.md#结论)的符号。取 $1\le k\le N$，$L=5^k$，$V=n^3$，设 $x_0 L$ 充分小。所有 Laplace 算子取正号，差分不除格距。定义
$$
           G_n(0)=\frac1V\sum_{p\ne0}
                  \left(4\sum_{i=1}^3\sin^2(p_i/2)\right)^{-1}
$$
为零模取零的细格 Green 函数对角值。则
$$
 \boxed{\quad
    \frac{1}{2V}[c^2]\sum_{j=1}^k\log\det H_j(c)
          =(8\kappa+1)G_n(0)+O_\kappa(L^{-1}+x_0^2 L).
       \quad}                                                      \tag{1}
$$
这里每个 Hessian 只含经典能量与一步核。先把这 $k$ 个行列式合成单一行列式，再估计两个迹。合成时标量块平均里的规范相位必须同时处理。

## 在各级块树上置零

以 $p_s$ 表示边长 $s=5^l$ 的站点块平均，$P_s$ 表示平均后延回各点的正交投影。以 $Q_s$ 表示[由键的线平均迭代](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperFine.lean#L50-L78)得到的键平均。实细键表为 $A$，直接展开有
$$
  (Q_s A)_i(y)=s^{-4}\!\!\sum_{u\in\{0,\ldots,s-1\}^3}
                         \sum_{j=0}^{s-1} A_i(sy+u+je_i),\qquad
  Q_s\nabla\lambda=s^{-1}\nabla p_s\lambda .                         \tag{2}
$$
右边的梯度在相应粗格。粗到细依次在每个 $5^3$ 块内令 $Q_s A$ 的块树键为零，取 $s=L/5,\ldots,1$。这是加 $\nabla\lambda$ 的规范变换，限制 $p_L\lambda=0$。每一步由树键差及给定的均值唯一决定。具体地，若 $\operatorname{tw}$ 为从角点到各点的树路径和减去其在该块的均值，则
$$
       p_s\lambda=(p_{5s}\lambda)^{\uparrow}
                          -s\operatorname{tw}(Q_s A).                \tag{3}
$$
上箭头是在每个小块上续成常值。故每个固定 $Q_L A$ 的规范类有唯一这样的代表。$Q_L A=0$ 时，所有此类代表构成线性空间 $\mathcal A_L$。

在同一个变换下，标量乘 $e^{-i\lambda}$。[复合平均的相位](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperFine.lean#L63-L79)由各步 $s\operatorname{tw}(Q_s A)$ 的提升相加，故加梯度后相位改变 $\lambda-P_L\lambda$。这样末层标量数据保持不变，复合平均变为普通块平均。在树规范截面中所有中间步骤的核也都是普通块平均。

## 合并高斯消元

取最细标量 $z=z_0$，引入中间标量 $z_1,\ldots,z_{k-1}$，全部保留在最细的缩放单位下。固定 $z_k=d_k(c)$ 为[常量背景的数据](window.md#统一的一步输入)。在 $\mathcal A_L$ 的截面上写出总能量
$$
\begin{split}
   \mathcal E={}&\tfrac12\|\nabla_A z\|^2
         +\kappa\sum_x(|z_x|^2-x_0^2)^2+\tfrac12\|d A\|^2\\
       &+\sum_{j=1}^k L_j\|z_j-p_5 z_{j-1}\|^2,\qquad
         (\nabla_A z)_{xy}=e^{i A_{xy}}z_y-z_x .
\end{split}                                                         \tag{4}
$$
$p_5$ 每次在当前格取。由[核的定义](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperEni.lean#L37-L52)及[一步相位](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperMini.lean#L80-L100)即得 (4)。在 $A=0,\ z_j=d_j(c)$ 处，固定末层数据作变分，内部变量均驻定。确实
$$
 d_j(c)-d_{j-1}(c)=2\kappa c(c^2-x_0^2)L_j^2 .
$$
用 $p_5^*$ 把常量除以 $125$ 延回即验证所有标量方程，实常量的键电流为零。

说明其 Hessian 逐层 Schur 消元恰给 (1) 左边。给定 $Q_{5s}A$，树键为零的 $Q_s A$ 可线性分解成该数据的一个固定提升加自由键表，后者正是[零平均且树上为零的标签](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperEni.lean#L75-L99)。例如提升可取所有穿出该块正向面的键同为该粗值的五倍，内部全零。由 (2) 确认其一步平均。故细到粗可依次消去每步的标量和自由键，所用的线性坐标变化与 $c$ 无关。

给定第 $j$ 步的外部数据后，先前各层驻定能量的和就是源码 $\sum_q\mathrm{mE}$。为核实这一点，先只消中间标量。完成平方得到
$$
      \frac{a_j L_j}{2}\|z_j-p_{L_j}z\|^2,\qquad
      a_j=\mathrm{pin}(j)=2\bigg/\sum_{l=0}^{j-1}25^{-l}.             \tag{5}
$$
每步均值算子与其伴随乘积为 $1/125$ 倍单位阵，故等效系数的倒数为各层 $L_l^{-1}$ 乘后续 $125^{-1}$ 的累乘再求和，正给 (5)。把未固定规范时的复合平均换回，(5) 是[总能量恒等式](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperVaci.lean#L31-L36)的核，见[恒等式证明](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperEngProof.lean#L376)。GG 的小数据解对标量的方程就是该实能量驻定，角方向在保持平均时由[变分等式](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperMini.lean#L91-L94)及其[证明](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAlgProof.lean#L860)驻定。把这个解变到上面的截面，仍在该数据下驻定，且总能量不变。特别在第 $j$ 步改变自由键时，标签的树键为零，所以这一层自身的核相位不变，恰与[步指数内的固定相位](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperEni.lean#L118-L125)吻合。

在 $c=0$ 的内部 Hessian 为正定。标量部分由下节的块 Poincaré 界，角部分因为闭键表若 $Q_L A=0$ 则周期及常模为零，为 $p_L\lambda=0$ 的梯度，树截面只允许零。故在固定环面的 $c=0$ 邻域所有依次所需的内部块可逆。沿驻定方程求导得到的外部 Hessian 就是 Schur 补。上面的 GG 小数据解光滑且经过常量驻点，给出这一驻定分支。这里仅取固定环面零点处的导数，无需全局极小性或统一的该邻域半径。

因此 (4) 的总 Hessian 行列式等于各步的 $\det H_j(c)$ 乘与 $c$ 无关的常数。常数包括标签的 $g/\sqrt{s}$ 定标、统一 $g^{-2}$ 及线性坐标的行列式。在另一种消元次序中，先消中间标量得到 (5)，只产生与 $c$ 无关的因子。这两种计算的 $[c^2]\log\det$ 相同。

## 两个迹

置 $\mathcal L=\nabla^*\nabla$，$K=\mathcal L+a_k L^{-2}P_L$，$K_x=K-4\kappa x_0^2 I$。块 Poincaré 不等式给 $K\ge c_1 L^{-2} I$，可以沿三个坐标逐一消去块内均值并用一维路径的 Cauchy–Schwarz 得到。因 $x_0 L$ 充分小，$K_x\ge K/2$。

在 (5) 中固定末层数据后，细标量的实、虚变分记为 $u,v$，角变分仍记为 $A\in\mathcal A_L$。直接对 (4) 求二次变分，得到
$$
\begin{aligned}
 &(u,(K_x+12\kappa c^2)u)+(v,(K_x+4\kappa c^2)v)\\
 &\hspace{12mm}+2c(\nabla v,A)+c^2\|A\|^2+\|dA\|^2 .
\end{aligned}
$$
取 $A$ 在 $\mathcal A_L$ 上为密度正比于 $\exp(-\|dA\|^2/2)$ 的实高斯。对 $v$ 用 Schur 补再取行列式系数，(1) 左边等于
$$
    \frac{8\kappa}{V}\operatorname{Tr}K_x^{-1}
      +\frac1{2V}\mathbb E\,(A,(I-\nabla K_x^{-1}\nabla^*)A).        \tag{6}
$$

以下反复用一个频率计数。$\mathcal L$ 去常模后，最大的 $O(V/L^3)$ 个逆本征值之和为 $O(V/L)$。事实上 $|p|\le 1/L$ 内按频率壳求和即得该界，外面每项至多 $CL^2$。同样计数给 $\operatorname{Tr}K^{-2}\le C V L$，因为 $K\ge \mathcal L$ 且有上述谱下界。$K$ 与 $\mathcal L$ 相差秩至多 $V/L^3$，本征值交错和这两个估计给
$$
  V^{-1}\operatorname{Tr}K_x^{-1}=G_n(0)+O_\kappa(L^{-1}+x_0^2L).
$$
其中常模单独付 $O(L^2/V)$，而质量修正用 $K_x^{-1}-K^{-1}=4\kappa x_0^2 K_x^{-1}K^{-1}$。

## 横向投影与纵向修正

记 $T$ 是 $A$ 正交投影到无常模、散度零的细键空间。由 (2)，$T$ 取值在其中满足 $Q_L T$ 是粗梯度的子空间 $\mathcal T_L$。这是从 $\mathcal A_L$ 到 $\mathcal T_L$ 的线性双射。确实 $Q_L A=0$ 保证细常模为零，给定这样的 $T$，先以块平均满足
$$
               \nabla p_L\lambda=-L Q_L T
$$
的梯度修正，再用 (3) 唯一实现树条件，恰得 $A=T+\nabla\lambda$。因此 $T$ 是 $\mathcal T_L$ 上以 $\|dT\|^2=(T,\mathcal L T)$ 为二次型的高斯，$\mathcal L$ 此处逐分量作用。$\mathcal T_L$ 在完整无常模横向空间中的余维至多 $3V/L^3$。频率上有两个横向分量，由交错与上述计数，
$$
        \mathbb E\|T\|^2=2 V G_n(0)+O(V/L) .
$$
对细键全空间，$T$ 的协方差还被去常模的逐分量 $\mathcal L^{-1}$ 控制，因为限制线性子空间只能减小高斯协方差。

由 (2)，$Q_s$ 的任一行非负、和为一，最大值至多 $s^{-3}$。故该行作用于 $T$ 后的方差至多 $C/s$。在 $|p|\le1/s$ 内用行的 $\ell^1$ 界与逆 Laplace 频率壳求和，外面用 $Cs^2$ 乘该行的 $\ell^2$ 范数平方。这给
$$
        \mathbb E\|Q_sT\|^2\le C V/s^4,\qquad
        \mathbb E\|\lambda-P_L\lambda\|^2\le C V L .                \tag{7}
$$
第二式由 (3)，各层树路径和有固定条数的项，每个点在该层贡献的方差至多 $C s^2/s=C s$。不同层的提升在空间 $\ell^2$ 正交，按 $s=1,5,\ldots,L/5$ 求和即得。

还需一个具有同一块均值 $p_L\widetilde\lambda=p_L\lambda$ 的平滑提升，满足
$$
       \|\nabla\widetilde\lambda\|^2\le C L\|\nabla p_L\lambda\|^2,
       \qquad
       \mathbb E\|\nabla\widetilde\lambda\|^2\le C V/L .             \tag{8}
$$
在一维用块中心间的线性插值，插值后取块平均的算子为
$(1-2\eta)I+\eta(\tau_1+\tau_{-1})$，$\eta=(L^2-1)/(8L^2)$。其逆范数至多二并与平移对易。先作逆再插值，所得提升算子范数至多 $C\sqrt L$，提升后的梯度范数至多 $C/\sqrt L$ 乘粗梯度范数。三个方向取张量积给第一式，第二式用 (7) 和 $\nabla p_L\lambda=-L Q_L T$。

算子 $D=I-\nabla K^{-1}\nabla^*$ 满足 $0\le D\le I$，在横向为一，且消灭 $p_L\beta=0$ 的所有梯度 $\nabla\beta$。因此
$$
 (A,DA)=\|T\|^2+(\nabla\widetilde\lambda,D\nabla\widetilde\lambda)
$$
的期望与横向项相差至多 $C V/L$。处理 $x_0\ne0$ 时再用
$$
  0\le (A,\nabla(K_x^{-1}-K^{-1})\nabla^* A)
         \le 8\kappa x_0^2\|K^{-1}\nabla^* A\|^2 .
$$
在 $\nabla(\lambda-\widetilde\lambda)$ 上，$K^{-1}\nabla^*$ 恰给 $\lambda-\widetilde\lambda$，其平方范数期望由 (7)、块 Poincaré 和 (8) 至多 $C V L$。在 $\nabla\widetilde\lambda$ 上用 $\|K^{-1}\nabla^*\|\le C L$ 及 (8) 仍给同一上界。横向部分为零。代回 (6) 即得 (1)。

这一计算在非零 $x_0$ 下仍保留了纵向修正。若直接以散度零代替所有块树条件，就会遗漏 (7) 中积累的相位。
