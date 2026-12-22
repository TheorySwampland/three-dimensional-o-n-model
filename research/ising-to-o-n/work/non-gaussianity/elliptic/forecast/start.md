# 固定普通精度以后还必须有大量创新

**研究推导，待复核。** 三维最近邻球面图，$N\ge3$，周期磁化率端点。取[可积纪录](../../saturation/newton/moment.md#一只盒上的范数)，即某固定 $1<\rho<3/2$ 下 $b_l\lesssim(R/l)^\rho b_R$ 于 $l\le R$。沿用该文的 $D,n=|D|\asymp R^3,\ g=g_R,\ b=b_R,\ X=X_R\asymp n g$。令
$$
                 q=b/g,\qquad Y^{\rm sum}=n b^2 .
$$
磁窗改为非负大窗，支撑于固定倍大盒，$f_i\lesssim 1/(n\sqrt g)$，同时在 $D$ 和[固定倍率远壳](../../twoplane/regular.md#结论)上有同阶下界。取 $D$ 足够小使远壳可按[分离磁窗](../../saturation/newton/moment.md#一只盒上的范数)的方式覆盖。用[创新检验](innovation.md)的一个实色报告和相应的记号。

## 结论

存在固定 $a>0$ 使 $s_*=a/X$ 满足
$$
   \boxed{\qquad
       \frac1n\sum_{i\in D}
         \frac{Y^{\rm sum}}
              {Y^{\rm sum}+\displaystyle\int_{s_*}^\infty
                           V_i(t;s_*)\,dt/t^2}
                          \le C\delta .
       \qquad}                                                      \tag{1}
$$
这里
$$
      V_i(t;s_*)=\mathbb E\left[
               \frac{r_i(t)^2}{J_i(t)}
                           (y_i(t)-y_i(s_*))^2\right],\qquad
      y_i(t)=\frac{\widehat{X_i X_f Y_i}}{\widehat{X_i X_f}},
$$
$J_i(t)=\widehat{X_iX_f Z_i Z_f}$，$r_i(t)=\widehat{X_iX_f}$。两次预测使用同一份报告历史，等价于将较强报告按高斯核降到较弱报告。若 W 则对任意 $A>0$，费用积分至多 $A Y^{\rm sum}$ 的点只占 $O((1+A)\delta)$。

相比[原逐行检验](../../saturation/newton/row.md)，截点从 $c\min(1,\sqrt q)/X$ 改成 $a/X$，而且只读该时刻以后的预测变化。不使用 $q$ 下界。增益来自在[层间分解](../layer.md#同时控制)中保留与磁窗相接的 $f_i r_i c_i^2$。积分中的新预测仍可能在常数倍截点内取得 $bX$ 的费用，而 $bX/Y^{\rm sum}\asymp1/q$，这里没有将两单位混同。

## 允许磁窗在盒内有正的底

说明[保留一枚二荷](../../saturation/newton/moment.md#一只盒上的范数)的估计怎样适用于大窗。取 $A^i(j,k)=\mathbb E X_iY_i X_jY_k$。先用原来的分离窗 $h$ 为 $A^i$ 定正方向。对包含 $D$ 和 $f$ 支撑的固定倍大盒 $D'$ 有
$$
            \|A^i_{D'D'}\|_{\rm HS}\lesssim bX .
$$
确实在以 $i$ 为中心、与 $h$ 的支撑仍有正距的小盒上，同一[子矩阵估计](../../saturation/newton/match.md#固定阶系数的二阶收敛)用 $A^i(h,h)\gtrsim b$ 和近远三点给出此界。余项至少有一根腿离开这个小盒，按[一远一近上界](../../twoplane/regular.md#结论)及 $2\rho<3$ 直接平方求和。这部分只用定量上界，不需 W。因 $\|f\|_2\lesssim X^{-1/2}$，有
$$
        \|A^i(f,\cdot)\|_{2,D}\lesssim b\sqrt X,
                   \qquad A^i(f,f)\asymp b .
$$
下界来自远壳。普通两点的相应估计由 $X_l/X\lesssim(l/R)^{3-\rho}$ 与远壳。以此代回[高阶系数 (3)](../../saturation/newton/moment.md#含一条普通桥的高阶系数)，因每个自由位置只出现一次，证明不变。

在参考噪声下用[密度 (4)](../../saturation/newton/moment.md#相对独立噪声的低剂量密度)及低阶系数估计。取 $a$ 充分小有
$$
        \|L_{R_i Y_i}(s_*)\|_4\lesssim b,\qquad
            \|1/L_{R_i}(s_*)\|_2\lesssim 1/\sqrt g .
$$
该文的 $R_i$ 是给定全部额外横色后的读数。再只给定一个横色就得到这里的 $r_i$，两者在报告密度中相同。因此在[各自截断 (1)](innovation.md#各自截断)中
$$
       A_i(s_*)=\int L_{R_iY_i}(s_*)^2/L_{R_i}(s_*)\,d\gamma
                 \lesssim b^2/\sqrt g,\qquad
                  A_i(s_*)/f_i\lesssim n b^2 .
$$
结合 $\mathbb E I_i\gtrsim b$ 即得 (1)。

可先在每份有限图上将 $f$ 加任意小严格正底，送零只需控制 $D$ 上比值。事实上 $J_i(t)$ 有 $f_i^2$ 乘 $i$ 处 $X_i^2 Z_i^2$ 的后验均值作下界，而 $r_i(t)$ 至多为固定图常数乘该点余半径平方的后验均值。第二点可先在给定 $Y$ 的图上给出 $i$ 的邻点，单点 $X_i$ 的带场均值受常数乘余半径平方控制，自身 $X_i^2$ 项同样。第一点的单点四矩按同样的有限能量有余半径四次幂的下界。因此固定 $R$ 时 $r_i(t)^2/J_i(t)$ 在去底后有与体积和时间无关的上界。所有给定报告的物理矩只用有限个真实自旋，热力学极限和 $dt/t^2$ 的支配取限均可使用。
