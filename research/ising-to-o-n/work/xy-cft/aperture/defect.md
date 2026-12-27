# 逐行最优目标的相邻亏损

**有限图推导，待复核。** 在[逐步正交化](orthogonal.md)的同一对模型上，每一步可重新选择最优实目标。得到一项非负的相邻行平方差，同时在所有原图内点捕捉当前边本身的中性差。保留 Gram 矩阵随图改变的导数。

## 行范数

用该文 $p,p',G,g,D,Z_+,Z_\xi$。固定 $0\le\lambda<1$，在**所有内点**的主矩阵上记
$$
     C=(1-\lambda)g+\lambda G,\quad d_i=(D_{yi}:y\in V),\quad
     u_i=(d_i^{\mathsf T} C^{-1} d_i)^{1/2},\qquad
     f_i=C^{-1}d_i/u_i\quad(u_i>0).
$$
每个 $i\in V\cup B$ 都定义这一行。若 $u_i=0$，$f_i$ 任取一个 $C$ 单位向量，下面用到 $(C f_i)_i=0$ 时要求 $u_i>0$。$C$ 严格正定，因内部自旋的联合密度处处为正。固定有限图可在 $0\le p\le1$ 上取统一正下界。$u_i$ 沿各径向段为 Lipschitz 函数。$0<\lambda<1$ 时所有行满足
$$
           u_i\le (1-\lambda)^{-1/2}+\lambda^{-1/2}                 \tag{1}
$$
由两个 Gram 矩阵逐一用 Cauchy 即知。对所有 $i$ 都有 $d_i=u_i C f_i$。

置 $c_{ik}=p_i p_k J_{ik}$，$\ell_i=\sum_k c_{ik} D_{ik}(p')$，以下右端各量除 $c_{ik}$ 外均在 $p'$ 计算，点表示把 $p_i$ 乘 $r$ 后对 $r$ 微分。

## 相邻亏损

在 $i\in V,\ u_i>0$ 时有
$$
 \boxed{\begin{aligned}
 \frac{\partial_r(r Z_+ u_i)}{r Z_+}
   &=\sum_k c_{ik}u_k
       -\tfrac12\sum_k c_{ik}u_k\|f_i-f_k\|_C^2
       +\lambda\ell_i u_i-\tfrac12 u_i f_i^{\mathsf T}\dot C f_i,\\
   &\le (1+\tfrac12\lambda^2 u_i^2)\sum_k c_{ik}u_k
                         -\tfrac12 u_i f_i^{\mathsf T}\dot C f_i .
 \end{aligned}}                                                      \tag{2}
$$
最后的上界也在 $u_i=0$ 的集合上几乎处处成立。此时左端为零，右端非负。若 $k$ 也是内点，且 $u_i u_k>0$，第一行所扣的差还满足
$$
     \|f_i-f_k\|_C^2
        \ge \frac{D_{ik}^2}{2(1-C_{ik})}
                            \left(\frac1{u_i}+\frac1{u_k}\right)^2,
                     \qquad k\ne i.                               \tag{3}
$$

证明。对行范数求导有
$$
       \dot u_i=\dot d_i^{\mathsf T} f_i
                              -\tfrac12 u_i f_i^{\mathsf T}\dot C f_i .
$$
因 $D_{ii}=0$，有 $(C f_i)_i=0$，所以 $g_{i f_i}=-\lambda u_i$。套用[一步投影 (1)](orthogonal.md#一步和整路)证明中的积分前方程，代入
$$
             d_k^{\mathsf T} f_i
               =u_k f_k^{\mathsf T}C f_i
               =u_k(1-\tfrac12\|f_i-f_k\|_C^2)
$$
即得第一行。

对任意 $k$，包括边界点，使用 $i$ 行给
$$
      D_{ik}=u_k e_i^{\mathsf T}C(f_k-f_i)
                                      \le u_k\|f_k-f_i\|_C .
$$
故
$$
      \lambda D_{ik}u_i-\tfrac12 u_k\|f_i-f_k\|_C^2
          \le \tfrac12\lambda^2 u_i^2 u_k .
$$
这就给出第二行。若 $k$ 在内部，则 $(e_k-e_i)^{\mathsf T} C(f_i-f_k)$ 恰为 $D_{ik}(1/u_i+1/u_k)$，又 $\|e_k-e_i\|_C^2=2(1-C_{ik})$，证得 (3)。

## 沿路的充分条件

取 $0<\lambda<1$，记
$$
     h_i(p,r)=\tfrac12(-f_i^{\mathsf T}\dot C f_i)_+ .
$$
沿[全正实际路](orthogonal.md#一步和整路)的第 $a$ 步，记起图 $p_a$、出发点 $i_a$、所抽削弱数 $r_a$。则在起点 $x$ 有
$$
 \boxed{\quad
 u_x(\mathbf1)
     \le (\lambda^{-1/2}+(1-\lambda)^{-1/2})\, m_x(\mathbf1)
      E_{\Pi_x}\exp\left(
        \sum_a\left[
          \tfrac12\lambda^2 u_{i_a}(p_{a+1})^2+
                   \int_{r_a}^1 h_{i_a}(p_a,s)\,ds
                          \right]\right).
      \quad}                                                       \tag{4}
$$
给 (2) 最后一行乘积分因子 $\exp(\int_r^1 h_i(p,s)\,ds)$ 后积分，零端边界项为零。所得单步上界用 $1+w\le e^w$，迭代至首次触及 $B$ 并用 (1) 即得 (4)。固定图上所有指数的单步开销有界，故余项仍可用阶乘截断。

例如在[自由辅助角的径向检验 (7)](orthogonal.md#一枚自由辅助角的检验)上，可用 $D_{x\star}\le u_x$，因 $C_{\star\star}=1$。故固定 $\lambda$，若 (4) 中的指数平均再按该检验的 $\Pi_t$ 和 $dt$ 平均后至多为 $C K^\sigma$，$\sigma<\alpha$，便同样足够。式 (2) 第一行中的正负抵消在 (4) 中并未全部利用。特别地，即使 (1) 的比值有绝对上界，直接按总步数估 (4) 仍可能有很大损失。

这里 $f_i^{\mathsf T}\dot C f_i$ 只对矩阵求导，即在两份模型上分别计算 $|\sum_y(f_i)_y s_y|^2$ 与 $\sum_k c_{ik}s_i\cdot s_k$ 的协方差再按原比例平均。$f_i$ 不保证逐项非负。尚未证明其负部的所需沿路估计，或相邻损失足以吸收全部正项。
