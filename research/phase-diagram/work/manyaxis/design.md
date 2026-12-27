# 直接用目标读数选权，避免非线性像的假设

**研究推导，待复核。** 接[变权平方恒等式](adaptive.md#变权的平方式)。仍取两根以上隐轴和光滑可见测试 $F$，固定 $\epsilon>0$。这里先取 $a_i=(|\nabla_i F|^2+\epsilon^2)^{1/2}$，再用一份**线性**解的梯度 $w_i=\nabla_i\psi$。所有式子在有限铁磁图上。

## 解及费用

上述 $R$ 可恰取为 $F-EF$。沿用 $B,g,D,H,m,M$ 的记号，其中 $D_i=w_i\cdot\nabla_i$。记
$$
     U_{ki}=\partial_i w_k,\qquad
     h_{ki}=\sum_{jl}W_{ij|kl}a_l\nabla_k a_j,\qquad
                       P_{ij}=D_i a_j .
$$
则有
$$
\begin{aligned}
 (\operatorname{Var}F)^2
  &\le E[a^{\mathsf T} K a]\left[\operatorname{Var} F+E\mathcal B\right],\\
 \mathcal B
  &= Q(B,B)-
       \sum_{ijkl}W_{ij|kl}P_{il}P_{kj}
       +\sum_{ik} \frac{|h_{ki}|^2}{M_{ik}} |w_i|^2 .
                                                               \tag{1}
\end{aligned}
$$
分母为零时分子也为零，商取零。第一行的 $E[a^{\mathsf T} K a]$ 可进一步换为 $E\sum_i m_i|\nabla_i F|^2/a_i$。因而如沿 $\epsilon\downarrow0$，$\liminf E\mathcal B\le b\operatorname{Var}F$，则[自适应方差式 (5)](adaptive.md#所需的实际测试)成立，不再需要非线性像逼近。允许只在需要的测试上验证。

确实一次分部及 Cauchy 给
$$
   (\operatorname{Var}F)^2
     \le E\left[\sum_i m_i|\nabla_i F|^2/a_i\right]
                            E\left[\sum_i m_i a_i|w_i|^2\right].
$$
由于 $U_{ki}=U_{ik}^{\mathsf T}$，(1) 所用的[平方式](adaptive.md#变权的平方式)中第二行按每对 $k,i$ 是
$$
       M_{ik}\|U_{ki}\|_{\rm HS}^2+2h_{ki}\cdot U_{ki}w_i
                  \ge - |h_{ki}|^2|w_i|^2/M_{ik}.
$$
这即给本页 (1)。取极限只对第一因子用支配收敛，不需要假设 $\psi$ 有极限。若使用其它光滑正权，除去以 $E[a^{\mathsf T} K a]$ 作上盖的一步，公式仍成立。

## 线性解的存在

令 $\rho$ 为可见边缘。每个 $m_i=r_i^2 c_i(z)$，其中 $r_i^2=1-|z_i|^2$，$c_i$ 光滑且至少为 $\epsilon/d$。这是因为 $K_{ii}=r_i^2/d$ 且 $K_{ij}$ 在 $i\ne j$ 时含 $r_i^2r_j^2$，剩下的因子关于所有半径平方光滑，由球面幂级数即得。$\rho$ 相对独立球面投影的密度 $p(z)$ 光滑且严格正。

在整个球面乘积上用独立球面体积，取平方型
$$
       \int p(z)\sum_i c_i(z)
        \sum_{\alpha,\gamma}
          |(s_{i,\gamma}\partial_{z_{i,\alpha}}
                         -z_{i,\alpha}\partial_{s_{i,\gamma}})G|^2,
$$
$\gamma$ 遍历隐轴、$\alpha$ 遍历可见轴。记对应的非负算子为 $L$。这是[投影算子提升](../../../ising-to-o-n/work/center-kernel/projection.md#四像的稠密性)的同一构造。这里再用 Hörmander 的平方和定理。向量场及两两交换子张成全部逐点转动，正的光滑系数可开方吸入各向量场。紧流形上的次椭圆估计给紧预解，核仅为常数，故 $L\psi=p(F-EF)$ 有解且光滑。对每点隐空间的独立正交群平均，仍为解，且只读 $z$。在投影边界光滑性由球面帽中的光滑径向函数是半径平方的光滑函数得到。把平方型限制到这类函数，交叉型恰为 $E_\rho\sum_i m_i\nabla_i\psi\cdot\nabla_i G$。由一次分部，$R=F-EF$。

本页的余项 $\mathcal B$ 只涉及目标测试的二阶导数以及一份已确定线性算子解的导数。尤其当 $F$ 具有稀疏性或特殊 Hessian 时，可直接在 $P,h$ 两项利用。还未控制 $E\mathcal B$ 的大小。
