# 在弧上配准时同时保留两个接近二次的指数

**研究推导，待复核。** 用[固定磁柱配准](angle.md)和[真实解析弧内部配准](interior.md)的假设。仍记
$$
      Y=|P_{\rm m}v(t)|,\quad w=H_\nu(t)+s_t,\quad
         s_t=e^{-t^\beta},\quad D_0=\Delta(t)+w,\quad
                     R_0=\max_{O,\pm}|r_O^\pm(t)|.
$$
$\beta$ 小于原格应力指数的一半。$R_0$ 取[整盒比较](product.md)所需的有限组，$\Delta$ 是含实际转移标记的偏移表非中性距离。取任意固定 $1<\rho<2$ 和任意充分小 $0<\delta<2-\rho$，另取 $K>3$。令 $d$ 是[磁参照下的半宽四次折扣距离](angle.md#结论)，混合矩取 $\rho$。不限制额外物理荷。

## 结论

在[柱配准条件 (1)](angle.md#结论)下有
$$
  \boxed{\qquad
     Y+d^\rho+\max_i|(p_1-p_0) f_i|
        \le C\big(R_0^{2-\delta}
                    +w D_0^{1-\delta}+D_0^K\big),\qquad
                     w\le C(\Delta+s_t) .
      \qquad}                                                       \tag{1}
$$
于是 $Y=O(D_0^{2-\delta})$，$d=O(D_0^{(2-\delta)/\rho})$。当 $\rho$ 足够接近一，距离本身可取任意接近二的幂。在秩一开片，若 W 失败，可按[逐时刻配准](interior.md#结论)取一个较小的非空相对开子弧，式中 $q$ 在每次窗口上固定为 $q_{Q(x_t)}$，并且 $Y$ 左侧可同时加入 $|x_{t+\ell}-x_t|$。

## 在同一窗口内估计

取 $\eta>0$ 小，$\rho+\eta<2$。固定[两向真空坐标的有限组](product.md#结论)。再取 $\epsilon>0$ 足够小，用[加强的整步估计](increment.md#结论)并合入相应较高表、选择共用的规则。在固定基点情形，记 $Z=d+D_0$，用[有效窗口 (3)](angle.md#共同对数窗)的相同推导，对 $|j|\le C_1\log(e/Z)$ 有
$$
      \sup_j d(p_j,q)\le C(d+E),\qquad
             E=Z^{-3\epsilon}
                  \left(Y+(w Z)^{1/\rho}\right).                   \tag{2}
$$
确实整步中的代入参数可取 $C Z^{1-o(1)}$，不小于 $Z$，因实际表及速度在任意固定倍的窗口有[共同上盖](angle.md#共同对数窗)。磁速度至多 $Z^{-o(1)}(Y+w Z)$，其余求和只多付对数。所有这些估计在 $C_1$ 选定后取深度门槛。

令 $\alpha=2/(\rho+\eta)$，取 $1<\gamma<\rho$ 充分接近 $\rho$。在[两种检测](angle.md#两份不同的检测)中代入 $D=d+E+Z^N$，$N>2K$，有
$$
   Y\le C(D^\gamma+w Z),\qquad
     d\le C\left(Y+w Z+E+Z^N+
                           (R_0+w Z^{-\epsilon})^\alpha\right).
                                                                    \tag{3}
$$
所需对数窗口均可由 $C_1$ 足够大覆盖。第一式用固定参照的一次项相邻步相同，第二式用[两向坐标的乘积](product.md)。$\rho$ 无须接近一，因为 $\alpha>1$ 及 $\gamma$ 可任意接近 $\rho$。

选参可使 $\alpha\gamma>2-\delta/4$，$\alpha\rho>2-\delta/4$。又 $Y\le C w\le C Z$，取 $\epsilon$ 满足 $\gamma-1>4\epsilon\gamma$。于是 (3) 中的 $Z^{-3\epsilon\gamma}Y^\gamma$ 可吸收，得到
$$
      Y\le C\left(
        R_0^{\alpha\gamma}+
          (w Z^{-\epsilon})^{\alpha\gamma}
          +Z^{-3\epsilon\gamma}(w Z)^{\gamma/\rho}
                    +Z^{N\gamma}+w Z\right).                       \tag{4}
$$
可在 $\gamma$ 足够近 $\rho$、$\epsilon$ 足够小时令第三项至多 $C(w Z^{1-\delta/4}+Z^{K+1})$。确实 $w\ge Z^{K+2}$ 时损失至多 $Z^{-(K+3)(1-\gamma/\rho)-3\epsilon\gamma}$，否则直接用 $w<Z^{K+2}$。第二项由 $w\le Z$ 及 $\alpha\gamma$ 的严格选择同样为 $O(w Z^{1-\delta/4})$。$R_0\le C Z$，所以 $Y\le C Z^{2-\delta/4}$。再对 (3) 第二式取 $\rho$ 次幂，$Z^{-3\epsilon\rho} Y^\rho$ 直接由 $CY$ 上盖，其余各项均在 $C(R_0^{2-\delta}+w Z^{1-\delta}+Z^K)$ 内。因而 $d=O(Z^{(2-\delta)/\rho})=o(Z)$，从而 $Z\le2D_0$。这就给出 (1) 的 $Y,d$ 项。由[一步磁柱响应](letter.md#冻结公式)得到固定柱步的结论。再由[横向速度的一次上盖](offset.md#结论)及 $Y=o(D_0)$ 按[配准估计的吸收](angle.md#吸收)即得 $w$ 的上盖。

秩一共同弧的证明按[共同常数的选择](interior.md#两项常数的共同区间)逐项使用。只须在缩片以前把 (1) 的固定参数所需全部较高能量也包括在共同窗中。整步估计用基点的同一份物理表，从不动场处到共同窗口的有效段仍用同页[实际时间](interior.md#实际时间)的三次矩阵趋零。弧上 Baire 条件只涉及 (3) 所用的两种固定参照估计，故不要求较高能量的外测距离在逐个 $Q(x)$ 上变化。

上述幂仍允许 $R_0^{2-\delta}$ 独自大于 $w$。此时 (1) 本身不排除纯磁方向的很慢运动。
