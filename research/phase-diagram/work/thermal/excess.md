# 周期能量与绕数的真实温度导数相同到几何常数

三维最近邻单位球面，$N\ge2$，$\beta$ 在有序集内任一紧区间 $J$。记 $D=\partial_\beta$，$d=(N-1)/2$，$V=L^3$，$L$ 为二次幂，$p=p(\beta,0)$ 为零场体压强，$Z_L=Z_L(\beta,0)$。有限图以下都取**零场**。令
$$
      U=\sum_{\{x,y\}\text{ 近邻}}s_x\cdot s_y,\qquad
      W=\text{一个内平面的单轴绕数},\qquad
      a_L=\mathbb E_L(s_0\cdot s_{\mathbf e_1}).
$$
以下结论直接联系[立方体的压强展开](casimir.md#结论)与[绕数的逐温度响应](flat.md#结论)。研究推导，待复核。

## 任意固定阶的周期差

取正数 $\eta$ 充分小。在 $J$ 上，任意固定 $k\ge1$，有
$$
 \boxed{\begin{aligned}
     \kappa_{k,L}(U)-V D^k p
          &=d D^k\log\rho +O_k(L^{-\eta})\\
          &=d D^k\log\mathbb E_L W^2+O_k(L^{-\eta}),\\
     \frac87\left[\kappa_{k,L}(U)-\frac18\kappa_{k,2L}(U)\right]
          &=d D^k\log\rho +O_k(L^{-\eta}).
 \end{aligned}}                                                     \tag{1}
$$
$\eta$ 可不依赖 $k$。第一阶即
$$
         \boxed{\qquad
            L^3(a_L-a_{2L})=\frac{7(N-1)}{48}\,
                             \frac{\rho'}\rho+O(L^{-\eta}).
          \qquad}                                                   \tag{2}
$$
另记 $\chi_L$ 为周期点积磁化率，$A=m^2/\rho$，$g_\square<0$ 是[周期常数](casimir.md#结论)。则 $k\ge0$ 都有
$$
             D^k(\chi_L/V)
              =D^k\!\left[m^2-(N-1)A\,g_\square/L\right]
                                           +O_k(L^{-1-\eta}).       \tag{3}
$$
(2) 中只需比较**同一条最近邻键**在两种严格周期尺寸下的均值。

## 为什么可以对余量求导

由[降至零场前的估计](flat.md#整盒模长的各个标记数)，令 $h_-=L^{-2-\theta}$，$B=|V^{-1}\sum_i s_i|^2$。给定任意固定整数 $k$ 及 $\epsilon>0$，取 $\theta>0$ 充分小。该处证明还给出
$$
          |D^k\mu_{h_-} B|+|D^k\mu_{h_-}(U/V)|
                                          \le C_\epsilon L^\epsilon.
$$
降至零场后仍有同样估计。为说明这一点，可直接在[降回零场的式 (5)](flat.md#从小场降回零场)中把该文的 $Z$ 换成 $B$ 或 $U/V$，两者均为旋转不变量。在 $B=a+X/L$ 的写法下，与 $X^b$ 的协方差及其温度导数由 (4) 首行除以 $L$ 控制，$U/V$ 的情形已在该文 (4) 的证明中逐项处理。Taylor 余项只需要 $B,U/V$ 有界。因此对任意固定 $k$，
$$
      |D^k(\chi_L/V)|\le C_\epsilon L^\epsilon,\qquad
      |D^{k+1}\log Z_L|\le C_\epsilon L^{3+\epsilon}.
$$
这里 $\chi_L/V=\mathbb E_L B$ 由平移不变性。

现在取含 $J$ 的稍大有序紧区间。在[压强与磁化偏差 (1)](casimir.md#结论)两行中，未微分的余量分别是 $O(L^{-b})$ 和 $O(L^{-1-b})$，其中 $b>0$。由上段及[体量光滑性](smoothness.md#结论)，这些余量的每个固定高阶导数都不超过 $C_k L^4$。因此用一维高阶插值，对任给 $\eta<b$，只须为每个 $k$ 取足够高的插值阶数，便得微分后的余量分别为 $O_k(L^{-\eta})$ 和 $O_k(L^{-1-\eta})$。这给出 (3) 和 (1) 首行。以下取 $\eta$ 也小于一，按[绕数的逐温度响应 (1)](flat.md#结论)即得 (1) 第二行。消去体量得末行，再代入 $\kappa_{1,L}(U)=3V a_L$ 即得 (2)。

## 有限右端所需的负响应

若有序分支的右端 $b$ 有限，$\alpha$ 为该分支内一点，则
$$
  \lim_{\gamma\uparrow b}\ \lim_{L\to\infty}
             \int_\alpha^\gamma L^3(a_L-a_{2L})\,d\beta=-\infty .
$$
确实内极限为 $7(N-1)\log(\rho_\gamma/\rho_\alpha)/48$，而该右端处 $\rho_\gamma\to0$，见[绕数变温的端点说明](euler.md#定向的核)。由 (2) 还可以把内极限移到被积函数内。例如在每个有序温度上，若能把 $L^3(a_{2L}-a_L)$ 的上极限压到一个在任意正紧温区可积的函数下，就排除了有限右端。这里没有证明这样的单侧界。周期压强本身的反射比较并未对它的温度导数给出同向比较。
