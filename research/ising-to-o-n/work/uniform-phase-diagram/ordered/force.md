# 纵向条件均值的导数在块上的抵消

用[纵向响应](longitudinal.md)的 $z_i,T_i,r_i,m_i,F=\sum_j m_j,b_i=m_i\partial_{z_i}F$，允许[更小的场 (1)](depletion.md)。$B$ 是边长在 $[n,2n]$ 内的长方体，$n\le L/4$，置 $b(B)=\sum_{i\in B}b_i$。以下为研究证明，待复核。

**结论。** 对每个 $1\le p<\infty$ 一致有
$$
        b_i=c_i z_i,\qquad
           \|c_i\|_p+\|b_i/m_i\|_p\le C_p .                          \tag{1}
$$
记 $z(B)=\sum_B z_i$，则
$$
         \boxed{\quad\|b(B)+z(B)\|_p\le C_p n^2.\quad}                \tag{2}
$$
因此对 $n\le hV$，
$$
                  \|b(B)\|_p\le C_p |B| n^{-1/2}.                   \tag{3}
$$
相比[第一份块估计 (4)](longitudinal.md#二横向的抵消)，(1) 的分母多开半次幂，(2) 还确定了主要部分，误差只用到表面积。这一步对确定纵向响应的系数很重要。

## 一　在一个点先求和

在 (1) 所用场范围，仍有条件符号尾
$$
                  \mu C^\sigma_{ij}
                     \le C e^{-c\,\mathrm{dist}(i,j)^{\delta/2}}.     \tag{4}
$$
在[环面第三节](torus.md#三共享投影的两份符号)中把 $D'$ 再截到 $\lfloor L^{2\delta}/10\rfloor$。这时 $kr=O_r(L^{\delta/2})$，全图例外为 $Ce^{-c L^\delta}$，故原证明给 (4)。这里仍可取与场夹角不大于 $\pi/3$ 的符号轴。

给定 $r$，写 $U_i=h+\beta\sum_{k\sim i}r_k\sigma_k$，令括号是先将 $\sigma_i$ 求掉以后的符号律，权中有 $\cosh(r_i U_i)$。于是
$$
  F=\left\langle r_i\tanh(r_i U_i)+\sum_{j\ne i}r_j\sigma_j\right\rangle .
$$
对 $r_i$ 求导再除以 $r_i$，显式项及局部得分
$$
   \frac{\tanh(r_i U_i)}{r_i}+U_i\operatorname{sech}^2(r_i U_i),
                 \qquad \frac{U_i\tanh(r_i U_i)}{r_i}
$$
均一致有界。得分与 $\sum_{j\ne i} r_j\sigma_j$ 的协方差由 $C\sum_{k\sim i,j} C^\sigma_{kj}$ 控制，仍按[符号正关联](../../continuity/scalar-variance/field.md#正钉扎的代价)将局部函数加减有界倍的符号和。故 (4) 给出 $\|\partial_{r_i}F/r_i\|_p\le C_p$。取 $c_i=-m_i\partial_{r_i}F/r_i$ 即得 (1)。

## 二　局部微分

有
$$
       \|r_i\partial_{z_i} b_j\|_p
                       \le C_p e^{-c_p\,\mathrm{dist}(i,j)^{\delta/2}} .
                                                                    \tag{5}
$$
向量或矩阵取欧氏范数。说明不用除以很小的 $r_i$。由第一节，$\partial_{r_j}F/r_j$ 是以下各项之和。

* 一个局部期望和一个局部协方差，两者测试只读 $j$ 的邻点符号。
* $\sum_{x\ne j}r_x\operatorname{Cov}(\sigma_x,D_j)$，$D_j=U_j\tanh(r_j U_j)/r_j$ 是局部得分。

所有测试关于半径的一阶导数均一致有界，零半径用光滑延拓。这些式子也可在原来的全符号律中取期望，因为已不读第 $j$ 个符号。对 $r_i$ 微分，除去显式导数，期望多一个与 $\sigma_i U_i$ 的协方差，协方差则多一个含 $\sigma_i U_i$ 的三阶累积量。

对三组一致有界测试，每组只读以中心为根的单位邻域，设三中心的直径为 $d$。至少有一组的中心到另两组都在 $d/2$ 以上。三阶累积量是这一组与另外两组各自中心化后的乘积的协方差。用正关联及 (4)，其 $p$ 阶范数至多 $C_p e^{-c_p d^{\delta/2}}$，因为每个测试及该乘积都是给定半径下有界个符号的有界函数。对 $x$ 求和只需把直径下界取为 $\max(\mathrm{dist}(i,j),\mathrm{dist}(x,j))$。显式导数项或是 $i=x$，或是 $i$ 在 $j$ 的单位邻域，用二点的同一估计。$m_j$ 本身的导数也有这样的尾界。故 $c_j$ 的 $r_i$ 导数满足 (5) 的右边。最后用 $b_j=c_j z_j$ 和 $r_i\partial_{z_i}r_i=-z_i$ 即得 (5)。

## 三　对完整自旋和投影分别分部

置
$$
       a_i=\sum_j\operatorname{Cov}(T_i,T_j\mid z),\qquad
       g_i(w)=\operatorname{div}_i w_i+
                         \beta\sum_{j\sim i} (w_i-w_j)\cdot z_j .
$$
由 (4)，$\|a_i/r_i\|_p\le C_p$。对任意光滑的向量表 $w_i(z)$，有
$$
                  \mu\sum_i(b_i+z_i)\cdot w_i
                        =\mu\sum_i a_i g_i(w).                       \tag{6}
$$
确实在完整自旋上作 $\delta z_i=T_i w_i,\ \delta T_i=-z_i\cdot w_i$ 的分部积分，对 $\sum_j T_j$ 得
$$
    -\mu\sum_i z_i\cdot w_i
       =\mu\left[(\textstyle\sum_j T_j)
                  \Big(h\sum_i z_i\cdot w_i-\sum_i T_i g_i(w)\Big)\right].
$$
右边条件于 $z$，乘积的条件协方差贡献 $-\mu\sum_i a_i g_i(w)$，两个条件均值乘积的积分由[投影分部 (4)](../center/sign.md#二分部积分)及[真实场版本](../center/ghost.md#有实际场的单符号投影)给 $\mu\sum_i b_i\cdot w_i$。相减即得 (6)。此处 $w$ 无须是梯度。

记 $S=b(B)+z(B)$，在 (6) 取 $w_i=\mathbf1_B(i)|S|^{2k-2}S$，$k\ge1$ 为整数。有限图上 $F,m_i$ 关于半径平方解析，故测试光滑。散度项的绝对值至多
$$
     C_k |S|^{2k-2}
       \sum_{i\in B}\frac{|a_i|}{r_i}
                  \left(1+\sum_{j\in B}|r_i\partial_{z_i} b_j|\right).
$$
乘在 $|S|^{2k-2}$ 上的量由 (5) 在每个固定阶范数中至多为 $C_{p,k} n^3$。边项仅在穿出 $B$ 的边上有贡献，乘在 $|S|^{2k-1}$ 上的量相应至多为 $C_p n^2$。所以
$$
         \|S\|_{2k}^{2k}\le C_k n^3\|S\|_{2k}^{2k-2}
                                      +C_k n^2\|S\|_{2k}^{2k-1},
$$
得到 (2)。

最后对任一横向坐标 $Y$，去掉全图均值后用[周期高斯支配 (5)](torus.md)及散开流。全图均值 $\overline Y$ 用共同旋转，
$$
       hV\,\mu\overline Y^{2k}
         =(2k-1)\mu(\overline T\,\overline Y^{2k-2})
         \le(2k-1)\mu\overline Y^{2k-2}.
$$
因此 $\|z(B)\|_p\le C_p |B|(n^{-1/2}+(hV)^{-1/2})$，与 (2) 合用给出 (3)。
