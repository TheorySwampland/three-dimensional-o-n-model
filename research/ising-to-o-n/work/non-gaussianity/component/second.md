# 用带一根点腿的响应延长大分量窗口

**研究推导，待复核。** 沿用[全格 Gram 涨落](radial.md)的两个端点、$D,C,g,K,\sigma$，取 $\epsilon=N^{-1/2}$，$\rho=N^{-3/4}\log(2N)$，$\Lambda=\log(2N)$。$N$ 充分大。现在各实窗均由固定 $C_c^\infty(\mathbb R^3)$ 函数按 $R^{-5/2}f(i/R)$ 取权。本页仍将格点权记作 $f$。有
$$
 \boxed{\qquad
   R=o\!\left(\frac{N^{9/25}}{\sqrt{\log(2N)}}\right)
   \quad\Longrightarrow\quad
   \text{原 Gram 协方差、高斯极限和单窗距离首项均成立}.
           \qquad}                                                  \tag{1}
$$
这里指[投影协方差 (1)](radial.md#结论)有 $o(1)$ 的绝对误差，以及[单窗四点和变差极限 (1)](coefficient.md)。后一项仍取 $R\to\infty$。只考虑分量数和观察半径一起增长，未对单个固定 $N$ 作推论。

## 近邻的投影项

沿用 $B_{ij},\mathcal P$ 的记号。对一对窗 $f,h$ 置
$$
     L^{fh}_{ij}=2\langle B_{ij},(1-\mathcal P)B_{fh}\rangle,\qquad
     m^{fh}=P*((K f)(K h)),\qquad
                  \widehat P=1/(\widehat K*\widehat K)
$$
最后一个卷积在环面上，其余 $*$ 是格点卷积。则
$$
 \begin{aligned}
     b_0\mathcal L_i L^{fh}_{ij}
          &= f_i(Kh)_j+h_i(Kf)_j-2m^{fh}_i K_{ij},\\
      \|m^{fh}\|_\infty+\sup_{i\sim j}|L^{fh}_{ij}|&\lesssim R^{-2}.
 \end{aligned}                                                       \tag{2}
$$
事实上投影部分在 $(i,j)$ 的内积为 $\sum_z m_z^{fh}K_{iz}K_{jz}$，见[总动量投影](coefficient.md#格点投影趋于-2)的条件期望计算并极化。具体地，$(Kf)(Kh)$ 在格点上平方可和，$m$ 同样如此；投影对应于其 Fourier 变换除以 $\widehat K*\widehat K$，与 $B_{ij}$ 配对时可按平方可和序列用 Parseval。应用 $b_0\mathcal L_i$ 得第一式。另有 $\sum P=0,\ P$ 偶且 $|P(z)|\lesssim(1+|z|)^{-4}$，由[对角逆核 (4) 后](../../phase-diagram/diagonal.md#二未截断的核)。$K f$ 的零至二阶差分上界为 $C R^{-1/2-j}$，将 $j$ 阶差分移至窗即可。用[中心差分估计 (4)](diagonal.md#有限时间的逆卷积)的同一计算有 $\|m\|_\infty\lesssim R^{-2}$。把 $L^{fh}_{ij}$ 减去两端对角项的平均，未投影部分变成两个一阶差分乘积的负值。投影部分的费用至多为 $\|m\|_\infty\sum_z(K_{iz}-K_{jz})^2\lesssim R^{-2}$，这里 $i\sim j$。两端对角本来为零，证完 (2)。

## 精确的行方程

对原文的一枚测试 $F$，可以是有界 $C^1$ 函数且导数有界，或直接是 $D(f,h)$，记 $F^\circ=F-\mathbb E F$。也会使用第二类测试
$$
                 T=D(x,u)F^\circ,\qquad \sigma(u)\le1 ,
$$
$x$ 任意，$u$ 是任意有限支撑实窗，**不**要求 $u$ 是光滑取样。以 $H$ 统指这两类测试，记
$$
          A_{ij}=\mathbb E[D_{ij}H],\qquad
          Z_i=b\sum_{l\sim i}D_{il},\qquad \theta_i=\mathbb E[Z_iH].
$$
由[单行矩 (3)](radial.md#单行的任意固定次矩)及 [全格二点输入 (2)](radial.md#单行的任意固定次矩)，
$$
  |A(i,v)|\lesssim\sigma(v),\qquad
     |A(w,v)|\lesssim B_H\sigma(w)\sigma(v),\qquad
              B_F=1,\quad B_T=\Lambda .                           \tag{3}
$$
单行界对第二类用两根点腿的四次矩及 $F$ 二次矩即可。双行界只需 $\|T\|_2\lesssim\Lambda$。确实 $|F^\circ|\lesssim N^2$ 于 $R\le\sqrt N$，二阶范数一致有界。$D(x,u)$ 有一致小指数矩，在 $C\Lambda$ 截断即得。

按[球面分部积分](radial.md#取出一阶响应)，写 $\delta=N(1+b\sum_{l\sim i}g_{il}-6b)$，则
$$
 b\mathcal L_i A_{ij}
    =-\theta_i g_{ij}+\frac{1-\delta}N A_{ij}
        -\epsilon\,\mathbb E[Z_i D_{ij}(H-\mathbb E H)]
        +\mathbb E\,\nabla_i C_{ij}\cdot\nabla_i H/\sqrt N .          \tag{4}
$$
这里 $0\le\delta\le2$ 用[端点的固定点方程](../../phase-diagram/window.md#结论)。写
$$
    L^H=\sum_a \eta_a L^{f_a h_a},\qquad
    m^H=\sum_a \eta_a m^{f_a h_a},\qquad
 \eta_a=
  \begin{cases}
      \mathbb E\partial_a\varphi,&H=F,\\
      \mathbb E[D(x,u)\partial_a\varphi],&H=T .
  \end{cases}
$$
求和仍只过 $F$ 所用的光滑取样表，$\eta_a$ 一致有界。另置 $c_i^H=\sum_a \eta_a[f_{a,i}(Kh_a)_i+h_{a,i}(Kf_a)_i]$，故 $\|c^H\|_\infty\lesssim R^{-3}$。记 $U=A-(b_0/b)L^H$，则 $U$ 仍满足 (3)，对角为零。以 $b_0/b$ 乘 (4) 并减去 (2) 得
$$
 \begin{split}
    b_0\mathcal L_i U_{ij}&=-a_i K_{ij}+E_{ij},\qquad
           a_i=(b_0/b)(\theta_i+c_i^H-2 m_i^H),\\
    E_{ij}&=(b_0/b)
      \left[-\theta_i(g-K)_{ij}+\frac{1-\delta}N A_{ij}
        -\epsilon\,\mathbb E[Z_i D_{ij}(H-\mathbb E H)]
        +B_{ij}^H\right].
 \end{split}                                                        \tag{5}
$$
$B^H$ 是 (4) 梯度项减掉 $\sum_a\eta_a[f_{a,i}(Kh_a)_j+h_{a,i}(Kf_a)_j]-c_i^H K_{ij}$ 的余项。

## 梯度误差

对任意有限支撑 $v$，
$$
  \begin{aligned}
       |B^T(i,v)|&\lesssim
                      \epsilon\,\sigma(v)+\rho R^{-2}\|v\|_1,\\
       |B^F(i,v)|&\lesssim
             \epsilon R^{-5/2}\sigma(v)+\rho R^{-2}\|v\|_1 .
  \end{aligned}                                                       \tag{6}
$$
先对两类测试只微分 $F$。每项都用
$$
 f_{a,i}\{ C(v,h_a)-C(i,v)C(i,h_a)\}
$$
及交换两窗的项，乘导数 $\partial_a\varphi$，第二类再乘 $D(x,u)$。将所有 $C$ 换成 $K$ 即为已减掉的确定主项。对 $C(v,h_a)$ 用 (3) 所引的双行二阶界及 [全格二点输入 (2)](radial.md#单行的任意固定次矩)，费用为 $C(\epsilon\sigma(v)+\rho\sqrt R\|v\|_1)$。乘积中先把 $C(i,v)$ 换成 $K(i,v)$，再将 $C(i,h_a)$ 换成 $K(i,h_a)$。前一步用两根点腿的四次矩和 $\|C(i,h_a)\|_2\lesssim1$，后一步用 $|K(i,v)|\lesssim\|v\|_1$ 付确定误差，$|K(i,v)|\lesssim\sigma(v)$ 付中心化误差。乘回 $f_{a,i}$ 即在 (6) 的第二个界内。

第二类还要微分 $D(x,u)$。其项为
$$
 \mathbb E F^\circ\left[
    \mathbf1_{i=x}\{ C(v,u)-C(i,v)C(i,u)\}
       +u_i\{C(v,x)-C(i,v)C(i,x)\}\right].
$$
这里期望取整个乘积。将 $C$ 都换成 $g$ 后期望严格为零。由 (3) 所引的双行二次矩和单行四次矩，误差至多 $C\epsilon\sigma(v)$，因为 $|u_i|\le1$，$|g(i,u)|\lesssim1$，$|g(i,v)|\lesssim\sigma(v)$。故 (6) 成立，特别没有付 $\rho\|u\|_1$。

## 再取一次点腿

先令 $H=T$。由 (3)，$\theta_i$ 一致有界。此时 (5) 中需要估的三因子期望用
$$
      |\mathbb E[Z_i D(i,v)(T-\mathbb ET)]|\lesssim\sigma(v),
$$
因为 $Z_i,D(i,v),D(x,u)$ 可用六次矩，余下 $F^\circ$ 只用二次矩。因此在[热核测试 (2)](diagonal.md#同时用两行磁范数的对角测试)中可取
$$
         B=C\Lambda,\qquad e=C\epsilon,\qquad h=C\rho .
$$
取测试半径 $N^{1/5}$，得 $\|a\|_\infty\lesssim N^{-2/5}\Lambda$。对相邻点用第二行，终时 $N$，得 $|U_{ij}|\lesssim N^{-2/5}\Lambda$。由 (2) 恢复 $A$，于是
$$
  \boxed{\quad
    |\mathbb E [Z_x D(x,u)F^\circ]|
       \lesssim \big(N^{-2/5}\Lambda+R^{-2}\big)\sigma(u).
       \quad}                                                        \tag{7}
$$
确实左侧就是 $b\sum_{l\sim x} A_{xl}$ 的绝对值，再对 $u$ 恢复齐次性。这次估计把 (4) 中形式上的三阶误差换成同一方程对**另一个读数**的近邻响应。

## 回到磁窗

现在取 $H=F$，将 (7) 用于 (5)。由 $\|\theta\|_\infty\lesssim\|a\|_\infty+R^{-2}$、(3)、(6)，热核测试可取
$$
      B=C,\qquad e=C\epsilon (N^{-2/5}\Lambda+R^{-2}),
          \qquad h=C\rho(\|a\|_\infty+R^{-2}).
$$
取测试半径 $A_*=N^{9/25}$。$C A_* \rho=o(1)$，故首行吸收 $\|a\|_\infty$ 以后得
$$
      \|a\|_\infty\lesssim
                 N^{-18/25}\Lambda+N^{-8/25} R^{-2}.
$$
第二行取终时 $N$，按两窗绝对值求和给出
$$
        |U(f,h_0)|\lesssim R^3/N+
            R^2\|a\|_\infty + e R^{5/2}+ h R^3\Lambda ,
$$
这里 $h_0$ 是第二枚测试窗，区别于误差常数 $h$。在 (1) 的范围中右边趋零。由于 $b_0/b\to1$，得投影协方差及特征函数的结论。用[概率律的展开](coefficient.md#概率律的一阶项)完成全部推论。
