# 连续解在高值附近占有定量体积

研究推导，待复核。取[各向异性截断问题](elliptic.md)的记号，$v=\nabla u$。在一个立方体 $Q$ 内假定 $|v_i|\le M$ 且
$$
              Y=\max_i J\cosh v_i\le H,\qquad H\ge1 .
$$
可先在更大的立方体使用[梯度均值界 (1)](elliptic.md#截断问题)再取这个 $Q$。

## 结论

对 $0<\delta<1/4$，有
$$
 \boxed{\qquad
  \frac{|\{x\in Q:Y(x)\ge \operatorname*{ess\,sup}_{Q/2}Y
                                      -\delta H\}|}{|Q|}
                               \ge c(\delta/M)^C .
           \qquad}                                                \tag{1}
$$
只用某个内高点，也能得到同样精度的外层占比。反复使用时，控制高度每步只需减去 $\delta H$；较小的体积比例不必在各步相乘。

## 梯度方程的截层

缩放到单位立方体。选 $m$ 为充分大常数倍的 $1/\delta$ 向上取整，令
$$
       U(v)=\left(\sum_i(J\cosh v_i)^m\right)^{1/m}.
$$
则 $Y\le U\le Y+\delta H/8$。$U$ 是凸函数，且在所用范围
$$
         |\partial_{v_i} U|^2\le C a_i F,\qquad
              a_i=J\cosh v_i,\quad F=1+\Psi(v)\asymp Y.
$$
这是逐分量偏导，常数不依赖 $m$。另取[辅助函数](elliptic.md#选取同时看三个方向的辅助函数)的 $K$。因未越过截断端，对 $W=U+\tau K$，$0<\tau\le1$，有
$$
    U\le W\le U+C\tau H,\qquad
        D^2 W\succeq c\tau M^{-2} F I,\qquad |\nabla_v W|\le C F .
$$

令 $\lambda$ 为任意实数，$\eta$ 为空间截断。在[各个梯度方程](elliptic.md#梯度方程)中分别测试
$\eta^2\mathbf1_{\{W>\lambda\}}\partial_{v_i}W$。指标由光滑非降截函数从下逼近，击中它的项在对 $i$ 求和后非负。按主项的 Hessian 下界吸收空间截断导数，得到
$$
   \sum_{i,j}\int_{\{W>\lambda\}}
         \eta^2 F a_j |\partial_j v_i|^2
         \le C M^4\tau^{-2}\!\int_{\{W>\lambda\}}
                                 F^2|\nabla\eta|^2 .
$$
将左边的 $a_j$ 换成 $a_i$，利用 $\partial_jv_i=\partial_iv_j$。因 $\{U>\lambda\}\subseteq\{W>\lambda\}$，得到
$$
     \int \eta^2|\nabla(U-\lambda)_+|^2
       \le C M^4\tau^{-2}H^2
            \int_{\{U>\lambda-C\tau H\}}|\nabla\eta|^2 .              \tag{2}
$$
这样无须对 $K$ 要求逐分量偏导上界。

## 递推

写 $S=\operatorname*{ess\,sup}_{Q/2}Y$。如 $S\le\delta H$ 则 (1) 平凡。否则取
$$
   r_l=\tfrac12+2^{-l-1},\qquad
   t_l=S-\delta H/4-2^{-l}\delta H/2,\qquad
   V_l=|\{x\in r_l Q: U>t_l\}| .
$$
在 (2) 中取 $\lambda=(t_l+t_{l+1})/2$，$\tau=c_0\delta 2^{-l}$，$c_0>0$ 足够小。令 $\eta$ 从 $r_lQ$ 到 $r_{l+1}Q$，$|\nabla\eta|\le C 2^l$。用三维 Sobolev 于 $\eta(U-\lambda)_+$，以 $C H$ 控制正部。于是
$$
         V_{l+1}^{1/3}\le C\, 2^{C l}(M/\delta)^C V_l .
$$
若 $V_0<c(\delta/M)^C$，常数适当选取便得 $V_l\to0$。事实上取 $B>1$ 使三次方后的右端至多 $A B^l V_l^3$，则 $\sqrt A B^{l/2+1/4}V_l$ 逐步至多为上一个值的三次方。这与 $U\ge Y$ 和 $S$ 的定义冲突。$U$ 与 $Y$ 的一致误差使 $V_0$ 计入 (1)，得证。
