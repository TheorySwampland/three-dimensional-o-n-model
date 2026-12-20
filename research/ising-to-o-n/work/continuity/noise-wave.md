# 弱梯度噪声下的局部响应与对数配分涨落

采用[磁化轴窗口](axis-window.md)的偶周期三维模型，$N\ge2$ 有限，$L\to\infty,\ \beta_L\to\beta>0,\ h_L\to0,\ \sigma_L>0,\ \sigma_L\to0$。记 $V=L^3,\ r=\sigma_L^2,\ T=r\sqrt V$，实际配分为 $\mathcal Z_L$。环境是标准高斯 $\eta$，固定环境的热律为 $\nu$。下式的定标适用于噪声趋零的任意快速度，
$$
                 X_L=\frac{\log\mathcal Z_L-\mathbb E\log\mathcal Z_L}T.
$$

## 在临界点

若 $m_*(\beta)=0$，特别是 $\beta=\beta_{\rm ord}$，不要求体积、两种场和逆温趋近有任何相对速度。用 $\pi$ 表示该点唯一平移不变 Gibbs 态，
$K(i,j)=\pi(G_i G_j)$，其中 $G=\nabla s$，标号含格边及实分量。写
$$
      a_\beta=\sum_{i:\ {\rm 起点}=0}\sum_j K(i,j)^2.
$$
由[周期及平移态的梯度支配](axis-window.md#零噪声的输入)，$K$ 算子范数至多 $1/\beta$。$0<a_\beta<\infty$，正性用任一单边差的非零方差。以下是研究推导，尚待复核。

**定理。** 在环境律下，同时有
$$
 \boxed{\qquad
         X_L\Rightarrow\mathcal N(0,a_\beta/2),\qquad
         \frac{\nu(G_i)}{\sigma_L}\ \longrightarrow\
                           \sum_j K(i,j)\eta_j\quad\text{在二阶均值下}.
 \qquad}                                                            \tag{1}
$$
第二式用居中代表立方体内的同一批全格独立高斯，$i$ 任意固定。第一式也有方差收敛。在这两式与任意固定环境坐标的联合极限中，第一项独立于整个极限环境。这里的高斯量是淬火对数配分以及热均值对微弱随机场的响应，不能据此判定无噪声临界自旋的磁窗极限为高斯。

## 在有序点

设 $m=m_*(\beta)>0$。用[梯度核的纵横分解](axis-window.md#零噪声的输入)
$$
         K_e=B\otimes I_N+D\otimes ee^{\mathsf T},\qquad
         d_\beta=\sum_{\ell:\ {\rm 起点}=0}\sum_k D(\ell,k)^2>0,
$$
其中 $\ell,k$ 只标格边。令 $Z=\sqrt{d_\beta}\,W^\circ/2$，$W$ 为对角方差二、非对角方差一的实对称高斯矩阵，各上三角元独立，圆圈表示取无迹部分。另取独立的中心高斯 $U$，方差为
$$
        \frac N2\sum_{\ell:\ {\rm 起点}=0}\sum_k
                                  (B+D/N)(\ell,k)^2 .
$$
按以下各区间定义 $f$。

* 若 $T\to t<\infty,\ Vh_L\to H$，则
$$
 f(Z)=
 \begin{cases}
 t^{-1}\log\displaystyle\frac{\int e^{m H\cdot e+t e^{\mathsf T}Ze}\,d\omega(e)}
                         {\int e^{m H\cdot e}\,d\omega(e)},& t>0,\\[4pt]
 \displaystyle\frac{\int (e^{\mathsf T}Ze)e^{m H\cdot e}\,d\omega(e)}
                         {\int e^{m H\cdot e}\,d\omega(e)},& t=0 .
 \end{cases}
$$
* 若 $T\to\infty,\ Lr=O(1),\ \sqrt V h_L/r\to H$，则
$$
                   f(Z)=\max_{|e|=1}\{e^{\mathsf T}Ze+m H\cdot e\}.
$$

**定理。** 在上述任一情形，$X_L$ 依分布并按二阶矩趋于
$$
                         U+f(Z)-\mathbb E f(Z).                      \tag{2}
$$
特别地，第二种情形、$H=0$ 时多出最大特征值的中心化涨落，即使未确定轴上正反两个方向的比例也适用。

## 统一的梯度估计

令 $K_L(P')=B_L\otimes I_N+D_L\otimes P'$，核的限制按格边起点组成代表立方体。无磁化时取 $D=0$。定义
$$
          Z_L=(\eta D_L\eta^{\mathsf T})^\circ/(2\sqrt V),\qquad
          P_L^*=\tfrac1N I_N+\nabla f(Z_L).
$$
梯度在无迹对称空间上取。无磁化时取 $f=0$。有限 $t$ 时 $P_L^*$ 恰为权 $e^{m H\cdot e+t e^{\mathsf T}Z_L e}$ 下 $ee^{\mathsf T}$ 的均值。最大值式在可微处给最大方向的投影，零场时两个反向最大点给同一梯度。充分大 $L$ 时 $Z_L$ 在无迹空间上绝对连续。事实上 $D_L$ 的秩至少为 $cV$，由 $\operatorname{Tr} D_L^2/V\to d_\beta$ 与算子范数界可见。对角化后任选 $N$ 个非零特征值，对应 $N$ 列高斯几乎必构成可逆矩阵，改变这些列的一阶微分已经张成全部对称矩阵。局部换元后取无迹部分即可。

以下证明
$$
           \frac1V\mathbb E\left|
                   \frac{\nu G}{\sqrt r}-K_L(P_L^*)\eta\right|^2
                    \longrightarrow0 .                              \tag{3}
$$

无磁化时，[梯度熵 (2)](../periodic-threshold/channel.md#约定与目标)给
$\limsup \mathbb E|\nu G|^2/(rV)\le a_\beta$，且 $\nu$ 的局部极限几乎必为 $\pi$，因为[混合分解](../periodic-threshold/channel.md#一精确的熵及局部极限)只剩一项。这两点没有 $Lr$ 的限制。高斯分部积分给出
$$
         \mathbb E\left[\frac{\nu G_i}{\sqrt r}\eta_j\right]
                          =\mathbb E\operatorname{Cov}_\nu(G_i,G_j)
                          \longrightarrow K(i,j).
$$
对固定起点将第一项平方在该点发出的全部边和分量上求和，平移不变性给上极限 $a_\beta$，正好是极限线性式的平方和。先截有限多个 $j$ 再取二范数极限，得到 (1) 的第二式。对 (3)，同样先截有限范围，在靠近代表盒边界处舍去截断穿盒的项，代价由边界比例趋零和 $K$ 的行平方尾控制。

在第二种有序情形，[主轴选择 (6)](axis-selection.md#二梯度的均方响应)已给 (3)，其中 $P_L^*$ 暂取 $Q_L=m^{-2}\nu(MM^{\mathsf T})$，$M$ 为全盒平均。该文定理给 $Q_L-P_L^*\to0$ 依概率，因联合极限中二者都是最大方向的投影。两者一致有界，且 $\eta$ 的平方范数除以 $V$ 一致可积，故可替换。

在有限 $t$ 的有序情形，$Lr\to0$。由[均方块比较 (4)](../periodic-threshold/selection.md#一熵与两个不同窗口的自旋平均)和该处的 $d_L=O(r^2)$，同样有 $Q_L$ 的局部联合辨认，即在极限中为 $\int ee^{\mathsf T}\,d\theta_\lambda(e)$，$\lambda=\int\pi_e\,d\theta_\lambda(e)$ 是随机局部极限。[高斯替换 (8)–(10)](axis-window.md#用高斯梯度替代真实梯度)给出了与环境二次型 $Z_L$ 的联合收敛，故仍有 $Q_L-P_L^*\to0$ 依概率。此处一般不是单轴投影。

对这一情形，在[梯度熵 (9)](../periodic-threshold/channel.md#三用剩余熵控制未展开的均值)后保留混合，暂不作方向的 Jensen 估计，即得更精确的上界
$$
        \limsup_L\frac{\mathbb E|\nu G|^2}{rV}
           \le\mathbb E\sum_{i:\ {\rm 起点}=0}\sum_j
                                    \lambda(G_iG_j)^2 .             \tag{4}
$$
具体地，每个固定块有
$0\preceq\lambda C_B^\beta\preceq (\lambda(G_iG_j))_{i,j\in I_B}$，
所以其积迹由后一个核在 $I_B$ 各行的全平方和控制，而该核平移不变。除以块周期体积、送块长至无穷即可，剩余熵项同原证明消失。$\lambda(G_iG_j)$ 正是以 $Q_*=\int ee^{\mathsf T}\,d\theta_\lambda$ 代入的 $K(Q_*)$。在[主轴选择 (6) 的证明](axis-selection.md#二梯度的均方响应)中，第二项平方及交叉项仍各趋于 (4) 的右端。该计算只需 $Q_L$ 有界、其环境导数为 $O(\sqrt r)$、联合极限中读到 $K(Q_*)$，无需 $Q_*$ 为秩一。于是先得到用 $Q_L$ 的 (3)，再照前面换成 $P_L^*$。

## 积分得到涨落

记
$$
     U_L=\frac{\eta^{\mathsf T}K_L(I_N/N)\eta-\operatorname{Tr}K_L(I_N/N)}
                                 {2\sqrt V}.
$$
有
$$
   \nabla_\eta X_L=\frac{\nu G}{\sqrt{r V}},\qquad
   \nabla_\eta[U_L+f(Z_L)]=\frac1{\sqrt V}K_L(P_L^*)\eta .
$$
最大值版本也是局部 Lipschitz 函数，梯度几乎处处按此式给出，可直接用高斯 Sobolev 空间的 Poincaré 界。由 (3)，
$$
        \big\|X_L-U_L-f(Z_L)+\mathbb E f(Z_L)\big\|_2\to0 .
$$
最后用[环境二次型的证明](axis-window.md#环境中的二次型)作联合极限。标量核 $K_L(I_N/N)$ 与取无迹测试的核 $D_L\otimes A$ 的积迹为零，故高斯极限中 $U$ 与 $Z$ 独立。各二次型有一致四阶矩，$f$ 一致 Lipschitz，故二阶矩也收敛。去掉有限个环境坐标及相应交叉项的二阶均值代价为 $O(1/V)$，因为矩阵算子范数有界。这给独立于任意固定环境坐标的结论，结合 (1) 的有限截断也给出与局部响应的联合极限。

作为直接推论，在有序区第二个窗口且 $H=0$ 时，(2) 的极限非高斯。此时 $f(Z)=\lambda_{\max}(Z)$ 非常数且非负。若独立和为高斯，除去 $U$ 的特征函数即得最大特征值也应为高斯，与支撑矛盾。此结论描述对数配分的环境涨落。
