# 径向单点费用与原格逐荷常数

**研究推导，待复核。** 以[定层单点局部费用](../match/nucleus.md#不指定外球数据的点核)的顺序，先在固定层取大荷和长波，现再去格距。允许 $t_N\to t$ 为任意实质量平方增量。下面的逐点减除不需要在小球壁上选最佳半径。

## 结论

记 $\epsilon=a_N$，$C=e^2/(4\pi^2)$，$q\ne0$ 是宏观实荷，$g_q(x)=q x/(4\pi|x|^3)$，$R>0$ 固定。用[格距联动公式](mesh.md#结论)的 $J_{N,t_N},J_t$。令
$$
 \begin{aligned}
   \mathcal R_t(q,R)
       &=\lim_{r\downarrow0}
          \left[\int_{r<|x|<R}J_t(g_q)\,dx
                         -\alpha |q|^{3/2}\log(1/r)\right],\\
   b_\infty&=\lim_{|m|\to\infty}\frac{b[m]}{|m|^{3/2}},\\
   c(q)&=-|q|^{3/2}\int_{\mathbb R^3}
                  W_1(g_1(z))\log(|q||z|^2)\,dz .
 \end{aligned}
$$
第一行见[三半次修正 (2)](magnet.md#结论)，第二行见[单荷格点常数 (3)](../determinant/bridge.md#逐点有限常数的大荷极限)，第三行按[完整无质量行列式 (2)](../determinant/field.md#结论)的布朗桥面积约定。则
$$
 \boxed{\begin{aligned}
      \int_{B_R}J_{N,t_N}(g_q)\,dx
        &=D_N(q)+\mathcal R_t(q,R)+o(1),\\
      D_N(q)&=|q|^{3/2}\big[\alpha\log(1/\epsilon)+b_\infty\big]+c(q).
 \end{aligned}}                                                    \tag{1}
$$
写
$$
  e_N(q,R)=\inf_{\substack{w\in L^2(B_R)\\\operatorname{div}w=0}}
       \int_{B_R}\left(\frac{|w|^2}{2C}
                            +J_{N,t_N}(g_q+w)\right)dx .
$$
球壁自由。则
$$
       e_N(q,R)-D_N(q)\longrightarrow\mathcal R_t(q,R).
                                                                    \tag{2}
$$
限制 $w$ 在球壁附近为零也有同一极限。所有 $o(1)$ 在 $R,|q|$ 的正紧段上一致。这里 $\mathcal R_t(q,R)$ 是连续费用的有限部分，$D_N(q)$ 中另有一项从时间截断换成空间截断的 $c(q)$。

## 去掉格步常场的自由部分

由[格距联动 (1)](mesh.md#结论)，在球内
$$
  |J_{N,t_N}(g_q)-d_\epsilon(g_q)|
             \le K\left[1+|x|^{-8/3}(1+|\log |x||)^m\right].
$$
右端可积，$K$ 可在上述紧段共用。逐点用[连续代价极限](../convex/constant.md#结论)和[常面极限](gaussian.md#常场的系数)，支配收敛得
$$
   \int_{B_R}[J_{N,t_N}(g_q)-d_\epsilon(g_q)]\,dx
      \longrightarrow
   \int_{B_R}[J_t(g_q)-\lambda|g_q|^{3/2}]\,dx
      =\mathcal R_t(q,R)-\alpha |q|^{3/2}\log R .                   \tag{3}
$$
因此只需精算 $d_\epsilon$ 的径向积分。

## 先截时长

记
$$
      f_l(v)=E_0\left[\mathbf1_{\{S_l=0\}}
                   \big(1-\cos(2\pi v\cdot\mathcal A_l)\big)\right],
      \qquad t_l=l\epsilon^2/3 .
$$
按[单荷面积矩](../determinant/bridge.md#逐点有限常数的大荷极限)，令
$a_l=\int f_l(g_1(y))\,dy$。事实上 $2\pi g_1$ 即该页的 $B_1$，球对称和缩放给出同一个 $a_l$。由 $y=x/(\epsilon\sqrt{|q|})$，
$$
     \int_{\mathbb R^3}\epsilon^{-3}
                       f_l(\epsilon^2g_q(x))\,dx=|q|^{3/2}a_l .
$$
取[单荷截断 (2)](../determinant/bridge.md#单荷回路)除以 $|m|^{3/2}$ 后送 $|m|\to\infty$，可在任意固定上限取极限，尾误差仍为 $O(s^{-2\sigma})$。代入上限 $s^2=3/\epsilon^2$ 得
$$
        \sum_{t_l\le1}\frac{a_l}l
           =\alpha\log(1/\epsilon)+b_\infty+O(\epsilon^{2\sigma}).
                                                                    \tag{4}
$$
其中 $C_m/|m|^{3/2}\to\alpha/2$，故 $\log 3$ 在此恰消去。

再计算
$$
     \sum_l\frac1l\int \epsilon^{-3} f_l(\epsilon^2g_q(x))
                \left(\mathbf1_{|x|<R}-\mathbf1_{t_l\le1}\right)dx .
                                                                    \tag{5}
$$
$t_l\le1$ 只读球外。由[面积二阶矩和回返概率](gaussian.md#对根求和消去扰动的一次项)，积分中损失至多 $C t_l^{1/2}|g_q(x)|^2$，其球外积分至多 $C_{q,R}\sqrt{t_l}$。$t_l>1$ 只读球内，直接以 $C t_l^{-3/2}$ 控制。固定正时长和 $x\ne0$ 时，偶长度的 $\epsilon^{-3} f_l/2$ 趋于 $W_t(g_q(x))$，此处 $t$ 为回路时长。按 $2/l=(t_{l+2}-t_l)/t_l$，得到 (5) 的极限
$$
   \int_0^\infty\int W_u(g_q(x))
                   \left(\mathbf1_{|x|<R}-\mathbf1_{u\le1}\right)
                                                     dx\,\frac{du}u
                    =c(q)+\alpha |q|^{3/2}\log R .                 \tag{6}
$$
在 $R=1$ 用[时长改空间的公式](../determinant/field.md#时长减除换成空间减除)，改变 $R$ 用 $\int W_u(v)\,du/u=\lambda |v|^{3/2}$。把 (3)–(6) 相加证明 (1)。上述各步允许 $q,R$ 同时收敛到任一非零荷与正半径，故有紧集一致性。


## 释放球壁只产生消失的增益

给上式 $e_N$ 的目标函数记号 $H_{N,R}(w)$，置
$$
 \xi_N=\sup_{v\in\mathbb R^3}\frac{|A_N(t_N,v)-A(t,v)|}{1+|v|^2}
                          \longrightarrow0
$$
见[全密度比较 (1)](../match/nucleus.md#不指定外球数据的点核)。更精确地，
$$
       0\le H_{N,R}(0)-e_N(q,R)\le C_{q,R}\sqrt{\xi_N}.             \tag{7}
$$
由[全层斜率 (7)](mesh.md#全层斜率与强磁响应)，[小球扰动 (3)](growth.md#点核内的扰动)在 $J_{N,t_N}$ 上也有同一估计。对任意 $0<r\le R$，取其中 $\delta=1/(4C)$ 便有
$$
       H_{N,r}(w)-H_{N,r}(0)
                \ge \frac1{4C}\|w\|_{L^2(B_r)}^2
                                          -C'(r^3+|q|r).
$$
此处 $R>1$ 时同一证明原样适用。故在 $H_{N,R}(w)\le H_{N,R}(0)$ 上 $\|w\|_{L^2(B_R)}$ 一致有界，即使 $H_{N,R}(0)$ 本身发散。

在 $r<|x|<R$ 用 $\int g_q\cdot w=0$，目标差恰是 $A_N(t_N,g_q+w)-A_N(t_N,g_q)$ 的积分。换为连续代价 $A$ 至多损失 $C_{q,R}\xi_N(1+1/r)$，因为 $\int_{r<|x|<R}|g_q|^2\le |q|^2/(4\pi r)$。连续代价下，凸性、[完整旋转不变性](../current/large.md#恒源压强的旋转)和逐球层总通量给积分差非负。事实上在几乎每层可把各点法向旋到同一轴，切向在该轴周围平均到零，再用 Jensen。合并内外两部分取 $r=\sqrt{\xi_N}$，若 $\xi_N=0$ 则直接送 $r\downarrow0$，得 (7)。零修正满足任何球壁留空要求，因而 (1) 蕴含 (2)。

在[原定层有限部分](../match/nucleus.md#不指定外球数据的点核)的记号下，$d_N(R)=e_N(q,R)-q^2/(8\pi C R)$。故
$$
     d_N(R)=D_N(q)+\mathcal R_t(q,R)-\frac{q^2}{8\pi C R}+o(1).
$$
右边最后两个显式项恰好由径向场的 $A$ 积分同时扣掉 $q^2/(8\pi C r)$ 与 $\alpha |q|^{3/2}\log(1/r)$ 后取极限得到。这里识别的是先取定层大荷时的费用，未将有限荷连续单极的乘法常数移入不同次序的极限。
