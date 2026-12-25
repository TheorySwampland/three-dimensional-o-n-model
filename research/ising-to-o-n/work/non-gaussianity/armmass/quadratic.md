# 一访消失时大实场中的二荷方差至多二次增长

**有限图推导，待复核。** 使用[非负物理读数](imaginary.md#两种非负性)的条件与记号。取任意非负时间速率 $v$，非负磁窗 $f$，以 $t X_f$ 加场，$t$ 任意实数。写
$$
      B_i(f,f)=\tfrac12\langle z_i^2\bar z_f^2\rangle,\qquad
      B_v(f,f)=\sum_i v_i B_i(f,f),\qquad Q_v=\sum_i v_i z_i^2 .
$$
则
$$
  \boxed{\qquad
    \langle |Q_v|^2\rangle_t^{1/2}
       \le \left(K(v)+\tfrac{t^2}{2}
                       \langle |Q_v|^2 X_f^2\rangle\right)^{1/2}
                                  +\tfrac{t^2}{2} B_v(f,f).
     \qquad}                                                       \tag{1}
$$
若 $N\ge3$，左边还可改用正交平面。于是 $K(v)$ 与 $G(f,f)$ 有界、$B_v(f,f)\to0$ 时，
$$
       \limsup_n\langle|Q_v^\perp|^2\rangle_{n,t}
              \le \limsup_n K(v)(1+e^5t^2 G(f,f)).
$$
此处先按固定 $t$ 取极限，用了[非负物理读数 (3)](imaginary.md#二荷的六腿矩)。[大实场二分的失效条件 (3)](../larger/divide.md#结论)因而要求恰好二次量级，尚没有被此式排除。

## 一枚二次因子

固定 $i,j$，可先假定所有半径和耦合为正，磁窗处处正。记
$$
 \begin{aligned}
      b_i&= B_i(f,f)/2=\tfrac12\langle z_i^2 X_f^2\rangle,\qquad
      k_{ij}=\langle z_i^2\bar z_j^2\rangle,\\
      d_{ij}&=\tfrac12\langle z_i^2\bar z_j^2 X_f^2\rangle.
 \end{aligned}
$$
令 $\gamma>0$，对 $m=0,1,2$ 写
$$
             F_m(t)=\langle(1+\gamma z_i^2)\bar z_j^m e^{tX_f}\rangle.
$$
它们都是[两个独立荷源](../../continuity/cone-source.md#两个独立荷源及定向作用)的稳定逼近极限。确实在正荷 $z_i$ 的右半平面源变量 $a$ 上先施行
$$
     1+\gamma\partial_a^2
       =(1+\mathrm i\sqrt\gamma\,\partial_a)
                         (1-\mathrm i\sqrt\gamma\,\partial_a).
$$
对右半平面稳定的多项式，若固定其它右半平面变量，关于 $a$ 的对数导数实部为正或恒为零，故两个因子都保持稳定。再对负荷 $\bar z_j$ 的源变量逐次求导及特化，便有全部三个多项式逼近。它们仍有实系数和相应奇偶性。由各首项系数极限和总荷筛选，原点重数最终依次为 $0,1,0$，其中末项常数趋于 $\gamma k_{ij}>0$。

把首末两式各除以常数项，根因子 $1+\lambda t^2$ 的参数依降序分别记作 $\lambda_l,\mu_l$，允许补零。由[相邻比的交错](../../large-charge/uniformtilt.md#保留两侧的交错)，$\mu_{l+1}\le\lambda_l$。故末式至多是首式乘 $1+\mu_1 t^2$，其中 $\mu_1$ 至多为末式除以常数后的二次系数。取极限得到
$$
             F_2(t)\le [\gamma k_{ij}+t^2(b_j+\gamma d_{ij})] F_0(t).
$$

## 逐对优化

无二次因子时，[同号的两次交错](../../large-charge/uniformtilt.md#有限图估计)给
$0\le\langle z_i^2\rangle_t\le b_i t^2$。在前一式的左端只保留含 $\gamma$ 的项，除以 $\gamma$ 和无插入的磁配分，可得
$$
       \langle z_i^2\bar z_j^2\rangle_t
                 \le (k_{ij}+t^2 d_{ij}+t^2 b_j/\gamma)(1+\gamma b_i t^2).
$$
对 $\gamma$ 取下确界，
$$
         \sqrt{\langle z_i^2\bar z_j^2\rangle_t}
                   \le\sqrt{k_{ij}+t^2d_{ij}}+t^2\sqrt{b_i b_j}.
$$
此式无分母，各种零项可通过连续性恢复。对权 $v_i v_j$ 用二范数三角不等式即得 (1)。
