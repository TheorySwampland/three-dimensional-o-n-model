# 同一活跃时段的普通二点及差核相对幅度

**研究推导，待复核。** 取[第一枚点的时段](twinfar.md)的全部记号。下面加强那里的 (3)。除了一次质量，还可保留事件的概率下界及对同一份报告中普通二点的比较。只在本页用 $g=g_R$ 记磁二点轴值。

## 同时出现的量

写 $G_{ij}^X=\widehat{X_i X_j}$，$G_{ij}^{Y_{\rm spin}}$ 类同，均在双本和报告下只取第一份输入的物理矩。令
$$
          H_{ij}(s)=1+\frac{x_{ij}^{2\rho}}{g^2}
                             \sum_{Z=X,Y_{\rm spin}}|G^Z_{ij}(s)|^2.
$$
取[双本时钟 (1)](twincap.md#模型和时钟)。若 $D/\tau\to0,\ \tau\to0$，在[档平均](twinfar.md#第一枚点的时段) $\mathcal A_{t,r}$ 的某对
$$
               t\lesssim_\eta \tau^{1/(6\eta)},\qquad
                     t^{8\eta}/2\le r\le C
$$
上，定义事件
$$
     E=\left\{c_\eta t^{-1+25\eta}< Q_{ij}(s)
                    \le t^{-1-12\eta},\quad H_{ij}(s)\le t^{-12\eta}\right\}.
$$
有
$$
     \boxed{\begin{aligned}
         \mathcal A_{t,r}(Q_{ij}\mathbf1_E)
                             &\gtrsim_\eta \tau^{-1} t^{6\eta},\\
         \mathcal A_{t,r}(\mathbf1_E)
                             &\gtrsim_\eta \tau^{-1} t^{1+18\eta},\\
          R_{ij}(s)&\ge c_\eta\,(b/g)^2 t^{-1+37\eta}
                   \sum_{Z=X,Y_{\rm spin}}|G_{ij}^Z(s)|^2
                            \qquad\text{在 }E .
     \end{aligned}}                                                  \tag{1}
$$
对任一 $\epsilon>0$，取 $\eta$ 充分小，$R$ 相对于相应普通二点平方和的倍率因此可要求达到 $(b/g)^2 t^{-1+\epsilon}$。不能直接略去 $(b/g)^2$。这里与[普通二点比较](../discovery/tilt/ratio.md)不同，检验的是两份独立开关先验的对差，不使用三套随报告变化的倾斜。

## 普通二点的固定阶

对 $j\in D_{i,t}$ 的任意两处及任一固定 $p\ge2$，
$$
              \left\|\sup_{s\le e_j} H_{ij}(s)\right\|_p
                                      \lesssim_{p,\eta} t^{-10\eta}
                    \qquad (x_{ij}>t^{8\eta}) .                     \tag{2}
$$
采用[普通点对 (1)](../discovery/tilt/product.md#两枚普通点)的分段证明。具体每个子段只需三个条件。

* 将 $Z_iZ_j$ 投到截至子段末面所有启用的两份振幅和两份开关，所得非负。给定每份振幅和开关后，用相应块的角图及同轴场展开即可。给定报告以后取期望仍是同一读数的鞅。
* 将此投影放大到两份真实自旋过去和开关，只需第一份的过去。开关在过去，故用原图的[两点预测 (2)](../discovery/tilt/product.md#给真实过去的产品预测)后按 $\nu$ 的有限阶密度矩换律即可。首值在磁窗的空带中取一面作相同估计。
* 所需对任意子段的时钟平方积分估计只用 $|\operatorname{Cov}_s(U_i,U_j)|\le R_{ij}$、$R$ 的鞅性及段行和，故[双本时钟](twinscan.md#不同时刻的一份交叉费用)适用。

因此直接用该页最后的[逐段加总](../discovery/tilt/product.md#逐段加总)，取其 $\epsilon=\eta$，得到
$$
       \|\sup_{s\le e_j} |G_{ij}^Z(s)|\|_p
           \lesssim_{p,\eta} g\,(x_{ij}^{-\rho}+\tau t^{-5\eta}).
$$
两点法向档为 $l=1$ 时包含同面，$D_{i,t}$ 中的两点实际法向间隔以一格下截后与 $tR$ 可比。这就给 (2)。

## 删去上端的例外

在[去掉近点和小响应 (2)](twinfar.md#去掉近点和小响应)的能量中，先删除 $H_{ij}>t^{-12\eta}$ 或 $Q_{ij}>t^{-1-12\eta}$ 的项。固定一对及其时刻，两者合并的概率至多
$$
           C_{p,\eta} t^{2p\eta}+ C_\eta t^{1+12\eta}
                              \lesssim_\eta t^{1+12\eta}
$$
由 (2)、$\mathbb E Q_{ij}\lesssim1$ 及充分大的固定 $p$。这一步要在能量上做，不能仅按概率从一次质量中删去。按[单点截断 (5)](twincap.md#上下界)的误差界及 $\lambda_j(a_j^T)^2\le\tau b^2/Y$，所付总能量至多
$$
        C_\eta\tau Y +
          C_\eta\sum_t n^2 t\,\frac{\tau b^4}{Y}t^{-2-8\eta}
                                       t^{1+12\eta}
                     \lesssim_\eta\tau Y .
$$
这里用到了时钟中 $a_j^T/b$ 的**平方**。在删余的能量上重新作[第一枚点的时段](twinfar.md#第一枚点的时段)的最后一次计费，得 (1) 首行。次行由门槛上端，第三行由 $E$ 的定义。

## 真实和与稀疏读签

取 $R^*_{ij}=\mathbb E_{\nu\otimes\nu}[V_iV_j\mid U]$，$U$ 可给出整个格上两份振幅的和。由[原图上的正测度](twintail.md#原图上的正测度)的排序证明，这仍是正密度，因为联合排序中可包括两份开关。置 $Q^*_{ij}=x_{ij}^{2\rho} R^*_{ij}/b^2$。也可只在 $I$ 内给出确定精度 $2\tau/Y$ 的逐点和报告，记 $Q^H$ 为 $Q^*$ 在这份报告上的条件均值。则同一对 $t,r$ 满足
$$
     \min_{J=*,H}\mathcal A_{t,r}
         \left(Q^J_{ij}\mathbf1_{Q^J_{ij}>c_\eta t^{-1+25\eta}/2}\right)
                         \gtrsim_\eta\tau^{-1}t^{6\eta}.             \tag{3}
$$
由[嵌入](twintail.md#证明)在每个时刻套用条件 Jensen 即可。若用[每点至多三枚分块标签](twinbit.md) $\mathcal L$，按该页的逐坐标比较及截断，同样有
$$
          \mathcal A_{t,r}((Q^{\mathcal L}_{ij})^{1+\epsilon})
              \gtrsim_{\eta,\epsilon} \tau^{-1}
                            t^{6\eta-(1-25\eta)\epsilon}-o(1),
                            \qquad 0<\epsilon\le1/4 .
$$
这里应用逐坐标比较时用 $A_i=d/N+U_i/\sqrt2$ 这一概率，与先验的磁开关因子 $A$ 区分。三种读数都从两份独立的**开关先验**产生。故尚不能在 (3) 中利用平移不变将点对和换为位移和。无开关时仍可用[原来的下界](twintail.md#原图上的正测度)。
