# 单列算子的二阶项可改写为逆二点阵的混合导数差

**研究推导，待复核。** 沿用[单列平方公式](column.md#只读一根轴)，$d\ge2$，$z$ 为唯一可见列，给定 $z$ 后有 $d$ 根隐藏轴，$K_{ij}(z)=E[T_iT_j\mid z]$。以下等式允许有号测试。只在开方盒 $|z_i|<1$ 上取 $K^{-1}$。写
$$
          B_j=\sum_i K_{ij}\partial_i,\qquad
          C_{j;kl}=B_jK_{kl}-B_kK_{jl}.
$$
下标 $j,k$ 的次序有别。则有另一条精确平方公式，
$$
 \boxed{\quad
   \|L\psi\|_2^2
      =\Gamma(\psi)+\mu\operatorname{tr}(K A K A)
             -\mu\sum_{j,k,l}\psi_j\, C_{j;kl}\,\psi_{kl},
                   \qquad A=\nabla^2\psi .
                   \quad}                                         \tag{1}
$$
反对称的项可直接用逆阵 $M=K^{-1}$ 读出，
$$
             C_{j;kl}=-\sum_{i,p,q}
                    K_{ij} K_{pk} K_{ql}
                       \left(\partial_i M_{pq}-\partial_p M_{iq}\right).
                                                                    \tag{2}
$$
这条等式只用逆矩阵微分。特别，若 $M$ 是某个势的 Hessian，则末项消失。实际条件角模型尚不能这样处理。

## 四腿张量的散度

记 $E_z$ 为给定 $z$ 的条件均值，置
$$
 U_{ij;kl}=E_z[T_iT_jY_kY_l],
     \qquad D_{ij;kl}=K_{ij}K_{kl}-U_{ij;kl},
     \qquad Q_{ij;kl}=D_{ij;kl}-D_{ik;jl}.
$$
$D$ 的每对指标可互换，两对也可互换。故 $Q$ 在 $j,k$ 交换或 $i,l$ 交换时均变号。固定 $j,k,l$，记 $\rho$ 为 $z$ 密度。弱分部给
$$
   \sum_i\partial_i(\rho K_{ij})=-\rho z_j,\qquad
   \sum_i\partial_i(\rho U_{ij;kl})=-\rho z_j K_{kl}.
$$
确实在 $z,T$ 间对全图共同转动，分别作用在 $T_j F(z)$ 和 $T_j Y_kY_l F(z)$ 即得。第二个隐藏轴在转动中不动。由此直接有
$$
               \sum_i\partial_i(\rho Q_{ij;kl})=\rho C_{j;kl}.
$$
这里弱分部可以作用于闭方盒上的光滑函数，由球面转动已含端点条件。

按[单列式 (2)](column.md#只读一根轴)，要处理 $3W-V$。因为 $V=2W+\operatorname{Cov}_z(T^{\mathsf T}A T,Y^{\mathsf T}A Y)$，逐项有
$$
           3W-V=\operatorname{tr}(K A K A)+
                         \sum_{ijkl}Q_{ij;kl} A_{ij} A_{kl}.
$$
在最后一项把 $\psi_{ij}$ 中的 $i$ 导数移到其余因子。打到 $\psi_{kl}$ 的项因 $Q$ 在 $i,l$ 间反对称而为零，只剩上述散度。这就证明 (1)。因此只看逐个 $z$ 上任意测试矩阵可能会损失一份积分后才有的消去。

## 两个较弱的单独检查

对实列 $v$，定义对称矩阵
$$
     H(v)_{kl}=\tfrac12\sum_j v_j(C_{j;kl}+C_{j;lk}).
$$
若对某个 $0\le b<2$ 有
$$
     \mu\|K^{-1/2} H(\nabla\psi)K^{-1/2}\|_{\rm HS}^2
                      \le b^2\Gamma(\psi) ,
$$
则 Cauchy 及 (1) 给
$$
       \|L\psi\|_2^2\ge
                 (1-b/2)\,[\Gamma(\psi)+\mu\operatorname{tr}(K A K A)].
$$
若再有 $\mu W\le C_*\mu\operatorname{tr}(K A K A)$，就能按[共同不变量](column.md#从单列消去共同不变量)得到方差比较，其中的 $(1-r_d)^{-1}$ 换成 $C_d(1+C_*)/(1-b/2)$。两个条件只检验沿真实标量 Hessian 或梯度的积分，不必逐表对任意矩阵成立。第二项在只有两条磁腿的高斯 Wick 量上比较，仍保留实权的消去。这里没有证明两个条件对一般铁磁图成立，也未声称它们是原逐表判据的必要条件。
