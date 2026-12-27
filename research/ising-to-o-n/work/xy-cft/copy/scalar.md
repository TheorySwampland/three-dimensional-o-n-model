# 一维三次方向的端点能量和整轨形状

**条件推导，待复核。** 用[真实速度方程](center.md)。固定一份伸缩不动场 $P$，假定 $\mathcal K_P=\mathcal H_P$，且真实对称维三初级空间 $\mathcal E$ 恰为一维。任取 $\sup_t d_{\rm law}(\Phi_j(t),P)\to0$ 的非静止微小整轨列。省略轨号，取子列，以一个固定实单位向量 $e$ 选向，使标量速度 $v$ 为正。令
$$
       c=4\pi\langle e(0)e(e_1)e(\infty)\rangle_P,\qquad
       x(t)=\int_{-\infty}^t v(s)\,ds,\qquad
       l=x(+\infty).
$$
用 $d(t)$ 表[有限维速度方程](center.md#结论)中的一维 $D_*(t)$。在邻近不动场它正是对称簇内真实根减三。此处也可取全立方不变带内的根。它在充分近的不动场保持单重，内部和空间连续群均不变，确实内部有界荷可用[模板投影基](renew.md)的表示连续性，三附近有限自旋内无别的全立方不变量。下面只需有限群筛选后的单重实根。

## 两端及精确系数

各条充分晚的轨道都有不动端点。记 $d_\pm=d(\pm\infty)$。有 $l\to0$，$l\sim h=\int a(t)\,dt$，并且
$$
 \boxed{\begin{gathered}
        d_-\le0\le d_+,\qquad c\le0,\\
        d(t)=c(l/2-x(t))+o(l),\\
        v(t)=\big(-c/2+o(1)\big)\,x(t)(l-x(t)).
       \end{gathered}}                                              \tag{1}
$$
最后两行对整轴一致，包括任意接近两端。特别
$$
     \sup_t\sqrt{A(\Phi(t))}=\big(-c/8+o(1)\big)h^2,\qquad
         \int_{\mathbb R} A(\Phi(t))\,dt
                             =\big(-c/12+o(1)\big) h^3.            \tag{2}
$$

确实 $v=Z+o(a)$，$|v|\sim a>0$ 在全轴一致。故在每条轨道上符号恒定，取子列即可统一。以 $e$ 为单位，$Z=\partial_t X$ 也是同号，且 $Z/v\to1$ 一致。逐段积分，$X$ 的振幅趋零给 $\int v<\infty$ 及 $l\to0$。由[全峰](../pairball/peak.md#迹自身成为包络) $a$ 不能在无穷远处留下孤立尖峰，因而两端 $a\to0$。任意固定磁矩的变化都由 $C a$ 控制，故两个端点的全部矩均有极限。场律紧性与[磁矩决定律](spectrum.md)给两端的极限场，由 $A=0$ 知不动。

若 $d_+<0$，则充分晚时 $(\log v)'=-d+O(v)$ 严格大于一个正常数，违反 $v\to0$。反向时间同理排除 $d_->0$。用 $x$ 作参数，$x'=v>0$，得到
$$
                       d_x=-c+o(1),\qquad
                       v_x=-d+O(v).
$$
$[0,l]$ 两端 $v=0$，故
$$
      d_-= c l/2+o(l)+O(\sup v),\qquad
      \sup v\le C l\big(|d_-|+l+\sup v\big).
$$
相互代入得 $\sup v=O(l^2)$，从而 $d_-=c l/2+o(l)$，给 $c\le0$。现在 $v_x=c(x-l/2)+o(l)$。从近端积分，误差至多 $o(l)\min(x,l-x)$，这正给 (1) 的相对形式。取最大值、或用 $dx=vdt$ 积分，便得 (2)。

## 非零三点值时

若 $c\ne0$，两端严格跨过三，$d_-<0<d_+$。取 $x(t_0)=l/2$，在重标度变量 $s=|c|l(t-t_0)/2$ 中有
$$
 \frac{x(t)}l=\frac{1}{1+e^{-s}}+o(1),\qquad
       \frac{v(t)}{l^2}
           =\frac{|c|}{8\cosh^2(s/2)}+o(1)
$$
在整个实轴一致。事实上 $\partial_s\log(x/(l-x))=1+o(1)$ 一致，先取有界 $s$，再由两端的同一指数上盖即可。$c=0$ 时 (1)–(2) 仍给相应小量，本页没有从这种更慢的过渡推出静止。
