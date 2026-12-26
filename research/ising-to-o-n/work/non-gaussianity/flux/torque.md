# 两种正记录的实自旋旋转分部

**研究推导，待复核。** 用[正整数割](positive.md)的记号。在边长 $l$ 的方形 $D_l$ 上选取
$\Lambda=D_l\times\{-l,\ldots,l+1\}$，固定外一步的真自旋表 $\sigma$，用盒内通常 Gibbs 律及同址的正态与 Poisson 记录。$P_k(y)$ 是这份记录相对 $dy$ 乘计数测度的条件密度，$\langle\,\cdot\,\rangle$ 表在给定 $\sigma,y,k$ 下再取条件均值。以下在所有 $\sigma,y,k$ 上逐表成立。

## 记录和边界的旋转

写 $[U,V]=U^{\mathsf T}\mathcal J V$，其中 $\mathcal J$ 在 $X,Y$ 平面作九十度转动，其余可见分量上为零。对盒内所有自旋作同一份无穷小旋转 $\mathcal R_c$，其作用为
$$
      \mathcal R_c V^d=\delta_{cd} Z,\qquad \mathcal R_c Z=-V^c ,
$$
$c,d$ 取遍可见分量。旋转边界作用得到向量 $B$，
$$
       B=\beta\sum_{x\in\Lambda,\ z\notin\Lambda:\ x\sim z}
                          (Z_x V_z-V_x Z_z).
$$
在割边 $i$ 上记
$$
 \begin{aligned}
      U_i&=aV_i+bV_i',& R_i&=aZ_i+bZ_i',\\
      \lambda_i&=\beta(C+Z_i)(D+Z_i'),&
      T_i&=\beta\big[(D+Z_i')V_i+(C+Z_i)V_i'\big].
 \end{aligned}
$$
于是 $\mathcal R_c U_i^d=\delta_{cd}R_i$，$\mathcal R_c R_i=-U_i^c$，
$\mathcal R_c\lambda_i=-T_i^c$，$\mathcal R_c T_i^d$ 关于 $c,d$ 对称。

令 $S_j$ 表作用在密度上的移位，即 $(S_j f)_k=f_{k-\delta_j}$，负数处为零。以 $w_k$ 记盒内真自旋和记录相对球面先验及 $dy$ 乘计数测度的联合密度。Poisson 密度关于参数求导就是 $S_j-1$，因而
$$
    \mathcal R_c w_k
       =B^c w_k-\sum_i R_i\partial_{y_i^c}w_k
                       -\sum_j T_j^c(S_j-1)w_k .
$$
对盒内自旋积分时 $\mathcal R_c$ 的散度为零。乘 $R_i$ 再分部，就得到 $P\langle U_i^c\rangle$。加上 $-\partial_{y_i^c}P$ 得 $P y_i^c$。改乘 $(\mathcal J T_j)^c$ 再分部并对 $c$ 求和，总导数项因对称性为零。

## 可逐项估计的二次项

下式中各系数隐含计数 $k$。定义
$$
 \begin{aligned}
    A_{ii'}&=P(\delta_{ii'}+\langle R_i R_{i'}\rangle)\mathcal J,
       &v_i&=P\langle R_i\mathcal J B\rangle,\\
    E_{ij}&=P\langle R_i\mathcal J T_j\rangle,
       &c_j&=-P\langle [T_j,B]\rangle,\\
    D_{jh}&=P\langle [T_j,T_h]\rangle .
 \end{aligned}
$$
$E_{\cdot j}$ 是一个实向量，$A,D$ 反对称。以上两次分部正给
$$
    \boxed{\begin{aligned}
      P\mathcal J y
         &=-\operatorname{div}_y A+v-\sum_j(S_j-1)E_{\cdot j},\\
      \operatorname{div}_y E_{\cdot j}
         &=c_j+\sum_h(S_h-1) D_{jh}.
    \end{aligned}}                                                   \tag{1}
$$
第二行用了 $[B,T_j]=-[T_j,B]$ 和 $[T_h,T_j]=-[T_j,T_h]$。与[混合割分部 (1)](form.md#两次散度)相同，只需取每个 $d_j=\delta_j$。现在 $P>0$，且
$$
      |A_{ii'}|+|E_{ij}|+|D_{jh}|\lesssim P,\qquad
                    |v_i|+|c_j|\lesssim l^2 P .                     \tag{2}
$$
第一组系数只用有界自旋和固定参数。无需给零密度计数延拓。

定义出口平方
$$
    \mathcal X(\sigma,y,k)=
         \sum_{i\in D_l}
              \left(|\langle R_i\mathcal J B\rangle|^2+
                                  |\langle [T_i,B]\rangle|^2\right).
$$
以 $\mathcal E(f)$ 表 $P$ 下 $\|\nabla_y f\|^2+\sum_i|\Delta_i f|^2$ 的积分，$\omega=\operatorname{Im}(\bar f\nabla_y f)$。若光滑复测试 $f$ 仅支撑于 $\max_i k_i\le M$，则
$$
   \boxed{\quad
      \left|\sum_k\int P\mathcal J y\cdot\omega\right|
          \lesssim l^2\sqrt{M+1}\,\mathcal E(f)
                      +\sqrt{\mathcal E(f)\sum_k\int P|f|^2\mathcal X}.
          \quad}                                                     \tag{3}
$$
先用紧支实坐标，代入[实梯度和离散梯度式 (2)](form.md#实梯度和离散梯度)。两种出口都按 Cauchy 估计，计数项用
$\operatorname{Im}(\bar f_k f_{k+\delta_i})=\operatorname{Im}(\bar f_k\Delta_i f_k)$。对其余各项用 (2)。每个 $D_{jh}$ 项上，将 $f_{k+\delta_j+\delta_h}-f_k$ 沿两步拆开，另一因子在 $k$ 相减。每个乘积至多有一根梯度在移位后读取。对任一梯度分量 $g$，只要其支撑仍在该截断内，就有
$$
      \sum_k\int P_k |g_{k+\delta_i}|^2
            \le\beta^{-1}(M+1)\sum_k\int P_k |g_k|^2 ,
$$
因为 $(k_i+1)P_{k+\delta_i}=P_k\langle\lambda_i\rangle$ 且 $\lambda_i\ge\beta$。用 Cauchy 后各行各列至多有 $O(l^2)$ 项，得到 (3)。对有界且一阶导数有界的测试可以再按正态尾去实坐标截断。

这里的 $\mathcal X$ 用的是和边界力矩的**原乘积**。其中 $\langle R_i\rangle\mathcal J\langle B\rangle$ 等一般不会因可见记录和正整数记录的条件化消失。
