# 条件符号可逆链两端的磁读数

**研究推导，待复核。** [可逆链](liftchain.md)的状态除位置 $i$ 外还有去掉这个点后的全部符号。下面对这个环境给出两端的磁窗公式。只读绝对值时是对相关系数作均匀混合的 Mehler 公式。对有号窗必须保留条件协方差，不能直接换成普通高斯协方差。公式中两份磁窗都受相应端点权的限制。

## 单点插值的恒等式

沿用[有限 Ising 图的记号](liftchain.md#离散梯度的算子)。$V$ 是有限点集，$\sigma(g)=\sum_j g_j\sigma_j$。取非负非零的 $f$，按[指数时刻](liftchain.md#指数时刻与最大估计)构造状态 $Z_s=(i_s,\sigma_{-i_s}(s))$，初始用未归一 $\rho$，$\tau$ 为独立的均值一指数变量。在 $s=0,\tau$ 另取彼此独立的均匀 $[-1,1]$ 变量 $\xi_s$，独立于全链，记
$$
          M_s(g)=\sum_{j\ne i_s} g_j\sigma_j(s)+g_{i_s}\xi_s .
$$
对任意两个实位置函数 $a,b$ 及连续可微实函数 $\Phi,\Psi$，有
$$
 \boxed{\begin{aligned}
   &\mathbb E_\rho\!\left[
        a(i_0)b(i_\tau)
          \Phi'\big(M_0(fa)\big)\Psi'\big(M_\tau(fb)\big)\right]\\
       &\qquad=\operatorname{Cov}_{\mu_J}
            \left(\Phi(\sigma(fa)),\Psi(\sigma(fb))\right).
 \end{aligned}}                                                       \tag{1}
$$
确实，对任何读数 $U,V$，
$$
         \langle\nabla U,\mathcal H^{-1}\nabla V\rangle_{\mu^\circ}
                     =\operatorname{Cov}_{\mu_J}(U,V) .
$$
因为 $\mathcal H\nabla=\nabla\mathcal L$，右逆使用去掉常数的空间即可。取 $U=\Phi(\sigma(fa))$，其第 $i$ 个梯度就是 $f_i a_i$ 乘 $\Phi'$ 在上式插值磁窗处对 $\xi$ 的均值。这些梯度都仅在 $f_i>0$ 的状态非零，所以可以对其余状态作 Schur 补。按[两端位置式 (4)](liftchain.md#指数时刻与最大估计)的计算，只需把该处的位置测试换成含环境的状态测试，就得到 (1)。

对一个有限的窗族 $a_1,\ldots,a_m$ 和多元函数 $\Phi$，把左端对应的第一份因子换成
$$
          \sum_{j=1}^m a_j(i_0)\,
               \partial_j\Phi\big((M_0(fa_l))_{l=1}^m\big).
$$
全部插值磁窗共用 $\xi_0$。第二端同样做，右侧就用对应的两个多元函数取条件协方差。仍是上面的分部积分。因此这里得到的是两个梯度间的双线性型，对某一端独立更换角标和磁窗通常不保持等式。

## 两端绝对值

令 $a=b=1$。把 $\rho$ 除以 $\langle\sigma(f)^2\rangle$ 作概率。则有以下精确抽样式。先按 $\sigma(f)^2$ 偏置原符号律，再取独立于它及彼此的两个 $\operatorname{Unif}[0,1]$ 变量 $U,V$，则
$$
           \boxed{\quad
          (|M_0(f)|,|M_\tau(f)|)
                 \ \stackrel{\rm law}{=}\
                 (U|\sigma(f)|,V|\sigma(f)|).
                        \quad}                                      \tag{2}
$$
在 (1) 两端磁测试取任意有界连续偶函数作为导数，原函数从零起积分。例如 $\Phi(x)=x\int_0^1\Phi'(t x)\,dt$。两个原函数都奇，原符号律下均值为零。代入即得 (2)。在格点自旋模型中可以在两边同时读全部绝对值和未更新的其它真实坐标，只需固定这些资料后使用 (1)。这份联合律的右侧是在**偏置前的原自旋**上计算，再按相应磁平方偏置。

## 可积牛顿纪录上的 Mehler 公式

采用[沿链导数](liftchain.md#沿链所见的导数)的三维最近邻、固定有限 $N\ge3$、偶周期磁化率端点 $\beta_*$、W、可积牛顿纪录及 $p,d_i,f_i=d_i p(i/R)$。取确定光滑非负位置窗 $a,b$，$pa,pb$ 非零，在格点按 $i/R$ 取值。这一节用全部绝对值表的原始分布平均 $\mathbb E_\rho$，再把首末位置按 $a(i_0)b(i_\tau)$ 偏置，最后除去总质量。记
$$
           v_1=G(pa,pa),\qquad v_2=G(pb,pb),\qquad
           c=G(pa,pb)>0 .
$$
在这份概率下先取热力学再取格距极限，则
$$
 \boxed{\qquad
   (|M_0(fa)|,|M_\tau(fb)|)
         \ \Longrightarrow\ (|B_1|,|B_2|).
       \qquad}                                                      \tag{3}
$$
其中 $B_1,B_2$ 是混合高斯。先取 $u\sim\operatorname{Unif}[0,1]$，给定 $u$ 后二者中心联合高斯，方差分别为 $v_1,v_2$，协方差 $uc$。

确实按 (1)，以两个有界连续偶函数为导数，原函数从零起积分，条件均值项消失。右端由普通磁场的高斯极限及磁矩一致界趋向 $\operatorname{Cov}(\Phi(B_1),\Psi(B_2))$ 在 $u=1$ 时的值。把高斯协方差从零增至 $c$，由高斯分部积分，该值为
$$
              c\int_0^1\mathbb E[\Phi'(B_1)\Psi'(B_2)\mid u]\,du .
$$
可先作光滑逼近，并在退化的端点用连续性。两端权的总质量趋向 $c$，故得 (3)。两处均匀插值变量亦可去掉，因为 $\max_i|f_i|\to0$。

特别 $a=b=1$ 时可同时读原图的固定全体低阶测试中由未更新资料给出的量。只要这些量与真实格点 $\sigma(f)$ 有联合极限，便由 (2) 和磁矩一致界取同一极限再按平方偏置。例如取全部未更新实色磁窗与对角无迹张量，原图联合律见[纯张量联合极限](../frequency/residual.md#等式)。这不说明将张量中的磁场改为去点后的环境磁场仍满足同样的 Wick 关系。

若只把 $\Phi,\Psi$ 之一限制为奇函数，仍有条件均值乘积为零。若二者都偶，则通常不能忽略它。最简单的例子是 $\Phi(x)=\Psi(x)=x^2/2$，此时 (1) 右侧只有条件方差 $\operatorname{Var}_{\mu_J}(\sigma(f)^2)/4$。平均后还差条件二阶矩本身的方差除以四，才是无条件方差除以四。
