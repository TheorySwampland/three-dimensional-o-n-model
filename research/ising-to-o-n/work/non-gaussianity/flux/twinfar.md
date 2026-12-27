# 在第一枚点的时段直接保留很远的切向点对

**研究推导，待复核。** 沿用[双本截断](twincap.md)的三维 $N=3,4$、$\rho=1+\eta,\ 0<\eta\le1/100$、开关先验 $\nu$ 及双本和报告。目标在于同时得到[远处的切向分离](../cascade/switch.md)、[高于一次的矩检验](stripmass.md)和[观察前正测度](twintail.md)。这里不再按全体未来点的平方和减速。代价是回到开关先验，不能把该先验下的报告直接当成无倾斜的报告。

## 一次绝对和

记 $L_i^T$ 为[开关能量](twincap.md#上下界)。$j\in D_{i,t}$ 时，$i$ 是尚在前方或同面的点。令 $x_{ij}=|i'-j'|_\infty/R$，$t\le z\le C$。固定 $i,T$，取
$$
     J_{i,t}(z)=\mathbb E\int\sum_{j\in J_s\cap D_{i,t},\ x_{ij}\le z}
                                       |K_{ij}^T|\,ds .
$$
则
$$
    \boxed{\quad
     J_{i,t}(z)\lesssim_\eta
       Y t^{1-2\eta} z+
          n b\,t^{1-\eta} z\sqrt{\tau t^\gamma L_i^T}.
           \quad}                                                   \tag{1}
$$

仍按长 $l/2$ 的对齐块切割该段，$l=1$ 用单位段，固定 $i,t$ 至多用到有界多块。在每个所用子段 $[a,d]$ 令
$$
    W_s=\int_a^s\sum_{j\in J_r,\ x_{ij}\le z}
                         (\operatorname{sgn}K_{ij}^T(r)) U_j\,dr,
       \qquad M=n b\,t^{1-\eta} z .
$$
$W_s$ 中的系数只由报告决定。以 $W_d^\circ$ 表在段末后验中心化，由[条件凸比较](stripvector.md#一份向量值的凸比较)用于 $(q,-q')$，有 $\|W_d^\circ\|_p\lesssim_p M$ 对一切固定 $p\ge2$。确实原图上包络支撑至多 $C n t z^2$，用[薄层矩 (8)](../discovery/slab.md#预定方向的费用)及 $\nu$ 的有限阶密度矩即可。

令 $Z=\mathbb E[T^-V_i\mid\mathcal U_d]$，$\mathcal U_d$ 这次是两份实际输入在截至末面的已启用位置的无序对，另包括两份实际开关的无序对，**不取**额外星号样本。它在报告以前由先验定义。无序对条件下开关和振幅的排序仍正关联，故 $Z\ge0$，$\mathbb E Z=h_i^T\lesssim b$。给出两份真实过去及开关，按[单点预测](../../large-charge/tensorhardy.md#结论)还有 $\|Z\|_p\lesssim_p b t^{-\rho}$，$l=1$ 时用有界性即可。报告只读和，因此
$$
       |\mathbb E[T^-V_i W_d^\circ]|
                   =|\mathbb E[Z W_d^\circ]|
                   \lesssim_\eta b t^{-\eta} M .
$$
末步在一阶与固定高阶间插值，再对 $W_d^\circ$ 用固定的充分高阶。

最后用 $\operatorname{Cov}_s(T^- V_i,W_s)$ 的创新公式。系数新增项的积分就是本段对 $J_{i,t}(z)$ 的贡献，漂移为
$-\sum_{j\in J_s}\lambda_j K_{ij}^T\operatorname{Cov}_s(W_s,U_j)$。对第二因子直接用[一次行和 (5)](twincell.md#只用一次行和付漂移)的连续版本。若 $B$ 为当前对齐块，$B_z$ 为其中切向距离至多 $Rz$ 的位置，则
$$
  \begin{aligned}
    \mathbb E\int_a^d\sum_{j\in J_s}
            \lambda_j|\operatorname{Cov}_s(W_s,U_j)|^2 ds
       &\le C\tau t^\gamma\sum_{j\in B,k\in B_z} C_{kj}(0)\\
       &\le C\tau t^\gamma n t z^2 Y t^{1-2\eta}
         = C\tau t^\gamma M^2 .
  \end{aligned}
$$
确实协方差的模至多 $\sum_{k\in B_z} R_{kj}$。平方后一份用整块行和的时钟，另一份用鞅性。第一因子用 $L_i^T$，得 (1)。这里 $L_i^T$ 是同一份实验的总量，最后才吸收。

## 去掉近点和小响应

若 $D/\tau\to0,\ \tau\to0$，则
$$
   \boxed{\quad
       \sum_{i,T,t}\mathbb E\int\sum_{j\in J_s\cap D_{i,t}}
           \lambda_j |K^T_{ij}|^2
                    \mathbf1_{\{x_{ij}>t^{8\eta},\
                              |K^T_{ij}|>b^2 t^{-1+8\eta}\}} ds
                             \gtrsim_\eta Y .
       \quad}                                                       \tag{2}
$$
确实写 $L_i^T(t,z)$ 为限在相应档和 $x_{ij}\le z$ 的能量。按[单点截断 (5)](twincap.md#上下界)，用
$k^2\le 2a k+(k-a)_+^2$ 对 $a,k\ge0$，再用 $\lambda_j a_j^T\le\tau b/Y$，得
$$
   L_i^T(t,z)
      \lesssim_\eta \frac{\tau b^2}Y t^{-1-4\eta} J_{i,t}(z)
                         + \tau b^2 t^{10}.
$$
对小响应 $|K|\le b^2 t^{-1+8\eta}$ 的能量用 $\lambda_j\le\tau/Y$，相应上界为
$C\tau b^2 t^{-1+8\eta} J_{i,t}(C)/Y$。近点取 $z=t^{8\eta}$。代入 (1)，这两项合起来对每个 $i,T,t$ 至多
$$
      C_\eta\big[\tau b^2 t^{2\eta}
               +\tau^{3/2} b\sqrt{L_i^T}\,t^{\gamma/2+3\eta}\big].
$$
对 $t$ 二进求和后，对 $i,T$ 用 Cauchy。令 $L=\sum_{i,T}L_i^T\gtrsim Y$，总和至多 $C_\eta(\tau Y+\tau^{3/2}\sqrt{YL})=o(L)$。故 (2) 成立。两个指数仅取方便，并未优化。

## 第一枚点的时段

对 $r$ 二进定义
$$
    \mathcal A_{t,r}(F)=\frac{1}{n^2 t r^2}
        \sum_i\mathbb E\int\sum_{\substack{j\in J_s\cap D_{i,t}\\r\le x_{ij}<2r}}
                                              F_{ij}(s)\,ds ,
       \qquad Q_{ij}(s)=\frac{x_{ij}^{2\rho}}{b^2}R_{ij}(s).
$$
$Q_{ij}$ 用下标区别于开关 $Q$。总质量至多常数。在某一对 $t,r$ 上有
$$
   \boxed{\begin{gathered}
        t\lesssim_\eta \tau^{1/(6\eta)},\qquad
            t^{8\eta}/2\le r\le C,\\
          \mathcal A_{t,r}
            \left(Q_{ij}\mathbf1_{Q_{ij}>c_\eta t^{-1+25\eta}}\right)
                             \gtrsim_\eta \tau^{-1} t^{6\eta}.
   \end{gathered}}                                                  \tag{3}
$$
特别当 $\eta$ 足够小，横向距离下限的幂可任取接近零，且所需上界的矩阶可任取略高于一。

在 (2) 的指标集上再作一次单点截断，误差和 $O_\eta(\tau Y)$。所余能量至多
$$
      \frac{C_\eta\tau b^2}Y\sum_t t^{-1-4\eta}
         \sum_i\mathbb E\int\sum_{j\in J_s\cap D_{i,t}}
                  R_{ij}\mathbf1_{\{x_{ij}>t^{8\eta},\
                                  R_{ij}>c b^2 t^{-1+8\eta}\}} ds
$$
由[逐项比较 (4)](twincap.md#上下界)。其门槛蕴含 $Q_{ij}>c_\eta t^{-1+25\eta}$，因为 $8\eta+16\rho\eta\le25\eta$。除以 $Y$ 并按切向距离分档，得到
$$
   1\lesssim_\eta \tau\sum_t t^{-4\eta}
           \sum_{r\ge t^{8\eta}/2}r^{-2\eta}
                       \mathcal A_{t,r}
                   \left(Q_{ij}\mathbf1_{Q_{ij}>c_\eta t^{-1+25\eta}}\right).
$$
内和中 $r\le C$，权的和至多 $C_\eta t^{-16\eta^2}$，外和再乘 $t^{6\eta}$ 后可和。遂有 (3) 的下界，$t$ 的上限由 $\mathbb E Q_{ij}\lesssim1$ 推出。这里两个位置都没有越过自己的读数终点。$l=1$ 的同面情形包含在内。
