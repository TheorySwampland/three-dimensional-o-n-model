# 对角热核估计保留误差的位置

**研究推导，待复核。** 采用[对角测试](diagonal.md#同时用两行磁范数的对角测试)的 $\sigma,L,K$。设矩阵 $U$ 对称、对角为零，满足
$$
       L_i U_{ij}=-a_i K_{ij}+E_{ij},\qquad
                  |U(w,v)|\le B\sigma(w)\sigma(v),
$$
$a_i,E_{ij}$ 有界。若非负表 $e_i,h_i$ 给出
$$
          |E(i,v)|\le e_i\sigma(v)+h_i\|v\|_1,
$$
记 $M_l(u)=\sup_x l^{-3}\sum_{|i-x|\le l} u_i$，最大范数。对 $A\ge1$，
$$
   \boxed{\quad
      \|a\|_\infty\lesssim B/A^2+
          \sum_{1\le l\le 2A,\ l\ {\rm 二进}}
                    [\sqrt l M_l(e)+l M_l(h)] .
   \quad}                                                          \tag{1}
$$
在上面误差界中也可以把右侧 $\sigma(v)$ 换成一，只要求此界对满足 $\sigma(v)\le1,\ \|v\|_1\le\sqrt A$ 的实窗成立。$B$ 的估计仍对任意有限支撑实窗要求。复值 $U$ 可分开处理实虚部。

确实用[有限时间逆核](diagonal.md#有限时间的逆卷积)的 $W_A,P_A$，在相同的
$$
  W_A*a=U(p_{A^2}^{\,\cdot},p_{A^2}^{\,\cdot})+
                    2\int_0^{A^2} J_t\,dt,\qquad
             J_t(z)=\sum_i p_t^z(i) E(i,p_t^z)
$$
上用 $P_A$。终值项与原文一样至多付 $CB/A^2$。令 $l\le\sqrt{1+t}<2l$，$l$ 取二进值。$p_t^z$ 的 $j\le2$ 阶差分满足
$$
 \begin{gathered}
      |\nabla_z^j p_t^z(i)|\lesssim l^{-j-3}(1+|i-z|/l)^{-8},\\
      \|\nabla_z^j p_t^z\|_1\lesssim l^{-j},\qquad
        \sigma(\nabla_z^j p_t^z)\lesssim l^{-j-1/2}.
 \end{gathered}
$$
故在误差项中可以先截到有限支撑，再除以 $C l^{-j-1/2}$，满足所需范数条件。撤去截断只用各行有界。把第一根热核留在原位，按 $l$ 盒覆盖并对距离衰减求和，对乘积的每一种差分分配，都得
$$
       \|\nabla^j J_t\|_\infty
           \lesssim l^{-j}(l^{-1/2}M_l(e)+M_l(h)).
$$
于是[逆卷积 (4)](diagonal.md#有限时间的逆卷积)再给一份 $1/l$，时间长度至多 $4l^2$。求和得 (1)。

同一限制也可用于[对角测试 (2) 第二行](diagonal.md#同时用两行磁范数的对角测试)，此时 $e,h$ 取一致上界，$\|v\|_1$ 允许到 $T^{1/4}$，$T$ 是终时。因为在 $t\le T$ 的积分中，单个热核及两根平移热核之差按上面做同样归一即可。要保留距离 $d$，两根的差按
$C l^{-1/2}\min(1,d/l)$ 归一，使用路径长度至多 $3d$ 的一阶望远镜差分。

以下三种局部项常用。固定任意点 $x$，若 $\sigma(u)\le1$，则
$$
 \begin{aligned}
       M_l(\mathbf1_{\{i=x\}})&=l^{-3},\\
       M_l(|u|)&\lesssim l^{-5/2},\\
       M_l((1+|i-x|)^{-1})&\lesssim l^{-1}.
 \end{aligned}
$$
中间一项因盒内两点距离至多 $2l$，直接用 $\sigma(u)$ 即得。在 $e$ 表三种项都只付常数，在 $h$ 表只有最后一种付对数。
