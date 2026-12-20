# 低温首四阶与一类统一阈值

在[低温递推](cold-step.md)中，固定图及两条测量键，只取实际正边 $e=qp,\ f=ab$。假设二者处在同一个无割点块，$N=d+1\ge2$。令 $\mathcal J$ 为该固定图的正电导参数空间中的一个紧集。若 $\mathcal J$ 上每个参数处 $e,f$ 的[转移电流图距离](cold-step.md#首个幂次恰为转移电流图距离加一)都不超过三，则存在 $t_0,c>0$ 使
$$
        \operatorname{Cov}_{J/t}(C_e,C_f)\ge c\,t^4
                     \qquad(J\in\mathcal J,\ 0<t<t_0).              \tag{1}
$$
例如，若二者所在无割点块至多七个顶点，距离条件自动成立，因为所引递推每次至少把两个新顶点放入内区。这允许传递电流在紧集上趋于零或精确消失，且此处无需假设所有 $J$ 有同一首项次数。单独在每条射线上知道最终为正，并不能直接推出这样的统一性。

## 三阶系数

令 $L$ 为以 $p$ 接地的电导 Laplace 矩阵，$G=L^{-1}$，按零行列延拓到 $p$。每条边任选一个定向，写 $d_g$ 为端点坐标列之差。对 $e,f$ 采用上面的次序。置
$$
 \begin{gathered}
   h=G d_e,\qquad k=G d_f,\qquad T=d_e^{\mathsf T}Gd_f=h_a-h_b=k_q,\\
   \rho_i=G_{ii},\quad R_g=d_g^{\mathsf T}Gd_g,\qquad
   \bar h=(h_a+h_b)/2,\quad z_i=h_i-\bar h .
 \end{gathered}
$$
记 $\Delta_g h=d_g^{\mathsf T}h$，$\Delta_g k$ 类似。则
$$
  \operatorname{Cov}_{J/t}(C_e,C_f)
       =\frac d2 T^2 t^2+A_3 t^3+A_4 t^4+O_{\mathcal J}(t^5),
$$
其中 $A_4$ 连续，而
$$
 \begin{aligned}
 A_3={}&
   \frac d4\sum_{g=ij}J_g
        \left[(d-1)(z_i^2+z_j^2)+(\Delta_g h)^2\right](\Delta_g k)^2\\
   &+\frac d2 T\sum_{g=ij}J_g
           \left[R_g+(d-1)(\rho_i+\rho_j)\right]\Delta_g h\,\Delta_g k\\
   &-\frac d4 T^2\left[(d-1)(\rho_a+\rho_b)+d R_e
                    +\tfrac{d+1}2 R_f+2(d-1)\bar h\right].
 \end{aligned}                                                       \tag{2}
$$
各边在和中出现一次。尤其对 $\mathcal J$ 中的所有电导有
$$
       A_3\ \ge\ c_1\sum_g(\Delta_g h)^2(\Delta_g k)^2-c_2 T^2,        \tag{3}
$$
$c_1>0$，因为第二行可用第一行平方项的一半和 $O_{\mathcal J}(T^2)$ 控制。

## 展开的核对

用[接地展开 (3)](cold.md#一阶高斯展开)中的高斯 $x$ 和一阶重权 $V$。记
$$
          U_g=\tfrac12 |x_i-x_j|^2,\qquad
          W_g=\tfrac18 (|x_i|^2-|x_j|^2)^2\quad(g=ij).
$$
则 $C_g=1-tU_g-t^2 W_g+O(t^3)$，此处余项按高斯矩积分理解。所有固定阶的展开对 $\mathcal J$ 一致，因接地矩阵特征值有统一正下界，北极邻域外也有统一能隙。故
$$
      A_3=\operatorname{Cov}_0(U_e,W_f)
           +\operatorname{Cov}_0(U_f,W_e)+\operatorname{Cum}_0(U_e,U_f,V).
                                                                         \tag{4}
$$
$\operatorname{Cum}_0$ 为三阶联合累积量。仍按方向平移高斯变量，写 $\nabla_h,\Delta_h$。高斯分部得
$$
 \begin{aligned}
  \operatorname{Cov}_0(U_e,W_f)&=\tfrac12\mathbb E_0\Delta_h W_f,\\
  \operatorname{Cum}_0(U_e,U_f,V)
    &=\tfrac14\mathbb E_0\Delta_h\Delta_k V
                + T\mathbb E_0(\nabla_h\cdot\nabla_k V).
 \end{aligned}
$$
后一式也可把 $L$ 减去两份秩一精度项再对 $\mathbb E_0 V$ 混合微分。$G$ 的两个导数分别是 $hh^{\mathsf T},kk^{\mathsf T}$，混合导数为 $T(hk^{\mathsf T}+kh^{\mathsf T})$。

由逐边二次微分，
$$
 \begin{aligned}
 \tfrac12\mathbb E_0\Delta_h W_f
   &=\tfrac d2 h_a h_b R_f+\tfrac d4 T^2(\rho_a+\rho_b)
                  +\tfrac{d(d+1)}2\bar h T(\rho_a-\rho_b),\\
 \tfrac12\mathbb E_0\Delta_k W_e
   &=\tfrac{d(d+2)}4 R_e T^2,\\
 \tfrac14\mathbb E_0\Delta_h\Delta_k V
   &=-\frac d2\sum_{g=ij}J_g\left[
      (h_i k_i-h_j k_j)^2+
              \tfrac d2(h_i^2-h_j^2)(k_i^2-k_j^2)\right].
 \end{aligned}
$$
最后一行按[离散分部公式](cold-step.md#向外一层的主项)展开，但保留两组源项，得到
$$
 \frac d4\sum_{g=ij}J_g
       \left[(d-1)(h_i^2+h_j^2)+(\Delta_g h)^2\right](\Delta_g k)^2
             -\tfrac d2 R_e T^2-\tfrac{d^2}2(h_a^2 k_a-h_b^2 k_b).
$$
令 $b_i=\sum_jJ_{ij}(k_i-k_j)^2$，则
$\sum b_i=2R_f$，$\sum b_i z_i=T(k_a+k_b)-T^2$。后一式来自
$\mathcal L(k^2)=2k\,\mathcal L k-b$，其中 $\mathcal L$ 是全图 Laplace 矩阵。又 $k_a+k_b=\rho_a-\rho_b$。故 (4) 中除去最后的 $T\mathbb E_0(\nabla_h\cdot\nabla_k V)$ 后，所得是 (2) 的首行加
$$
   \frac{d^2}{2}\bar h T(\rho_a-\rho_b)
   +\frac d4 T^2\left[\rho_a+\rho_b+d R_e
                           -\tfrac{d+1}2 R_f-2(d-1)\bar h\right].
$$

由[接地 Hessian 公式 (4)](cold.md#一阶高斯展开)，有
$$
 \begin{aligned}
 \frac1d\mathbb E_0(\nabla_h\cdot\nabla_k V)
  &=h^{\mathsf T}\left(I-L\circ G-\tfrac d2\operatorname{diag}(L\rho)\right)k\\
  &=\sum_{g=ij}J_g
        \big[\tfrac d2(\rho_i+\rho_j)-G_{ij}\big]\Delta_g h\,\Delta_g k\\
  &\hspace{7mm}-\tfrac d2\left[
           \bar h(\rho_a-\rho_b)+T\big((\rho_a+\rho_b)/2+R_e\big)\right].
 \end{aligned}
$$
这里 $I-L\circ G$ 的行和为零，非对角元为 $J_{ij}G_{ij}$。最后一项用
$\mathcal L(hk)=h\mathcal L k+k\mathcal L h-\sum_j J_{ij}(h_i-h_j)(k_i-k_j)$
与 $\rho$ 配对即得。合并后含 $\bar h T(\rho_a-\rho_b)$ 的项相消，得到 (2)。

## 紧集上的统一性

取
$$
         Z_2=\sum_g(\Delta_g h)^2(\Delta_g k)^2 .
$$
在紧集的闭子集 $\{T=0,\ Z_2=0\}$ 上，转移图距离至少为三，按假设恰为三。由[首项定理](cold-step.md#首个幂次恰为转移电流图距离加一)，$A_4$ 在该闭子集上严格正，因此在一个相对开邻域内有统一正下界。此邻域内用 (3) 以及二阶项吸收 $-c_2 T^2t^3$ 即得 (1)。若该子集为空，可以跳过此步。

余下紧集上 $T^2+Z_2$ 的下界严格正，同样由 (3)，前三阶的和至少为 $c_3 t^3$。用余项的一致界得到结论。更长的转移距离需要相应控制第四阶及以后系数的负部，单从[固定电导的递推](cold-step.md)尚不能得到这种统一比较。
