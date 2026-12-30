# 保留活动平面的高斯记录与逐点变温

研究推导，待复核。与[标量的角矩计算](scale.md)并列，这里在每点保留两根活动轴，允许全部 $N\ge3$。给定记录后的条件模型是带随机半径的铁磁圆周，单点基权的上尾有显式表达。由此得到同时对角差、纵场和易轴读数适用的相对导数下界。

## 图和缩放

有限图，各点独立单位球面先验，写 $s_i=(X_i,Y_i,V_i)$，$V_i\in\mathbb R^k$，$k=N-2\ge1$。取 $t_i>0$，置
$$
        \sqrt{t_i}(X_i+\mathrm iY_i)=r_i e^{\mathrm i\theta_i}.
$$
在指数中加入
$$
   \sum_i t_i A_i\cdot V_i+\sum_{a} c_a r^{n_a}
                                        \cos(p_a\cdot\theta),
       \qquad n_a\in\mathbb N_0^V,\quad p_a\in\mathbb Z^V,
          \quad c_a\ge0 ,                                          \tag{1}
$$
求和有限，$A_i$ 为任意固定实向量，$a_i=|A_i|$。允许 $p_a=0$。读数 $F$ 是同样的非负系数和。记 $D_i=\partial_{\log t_i}$，$D_i^0$ 为微分时保持 $t_i A_i$ 不变的版本。两者都对显含半径的读数微分。则
$$
   \boxed{\qquad
         0\le \gamma_k(t_i a_i) D_i^0\langle F\rangle
                 \le D_i\langle F\rangle
                 \le D_i^0\langle F\rangle ,
          \quad
          \gamma_k(v)=
             \begin{cases}
                2v/\sinh(2v), & k=1,\\
                c_k/(1+v), & k\ge2 .
             \end{cases}
     \qquad}                                                       \tag{2}
$$
在零处取连续值，$c_k>0$ 仅依赖 $k$。单独降低 $a_i$ 也使期望不减。

## 两维投影的上尾

固定一个点，省略下标，$v=ta$。置
$$
  \Phi_k(w)=\int_{S^{k-1}}e^{w z_1}\,d\sigma(z),\qquad
                   f_k=(\log\Phi_k)' .
$$
相对于 $dx$，半径平方 $x=r^2$ 在尚未乘入第二组作用时的未归一化权可取
$$
       W_{t,v}(x)=(t-x)^{k/2-1}\Phi_k(v\sqrt{1-x/t}),
               \qquad 0<x<t .
$$
因为球面投影长度平方的先验是 $\operatorname{Beta}(1,k/2)$。在固定 $x\in(0,t)$ 记 $y=\sqrt{1-x/t}$，$z=vy$。按 $\Phi_k$ 的球面偶矩逐项积分，得到上尾及危险率
$$
      S_{t,v}(x)=\frac{2}{k}(t-x)^{k/2}\Phi_{k+2}(z),
           \qquad
      H_{t,v}(x)=\frac{k\Phi_k(z)}{2(t-x)\Phi_{k+2}(z)}.
$$
令 $D^0$ 固定 $v$ 对 $\log t$ 求导，$D$ 固定 $a$ 求导。记
$$
       g_k(z)=z(f_k(z)-f_{k+2}(z)).
$$
则
$$
 \begin{aligned}
      -D^0\log H_{t,v}(x)
           &= y^{-2}\big[1-\tfrac12(1-y^2)g_k(z)\big],\\
      -D\log H_{t,v}(x)
           &= y^{-2}\big[1-\tfrac12(1+y^2)g_k(z)\big].
 \end{aligned}                                                       \tag{3}
$$
有 $0\le g_k(z)<1$ 且
$$
             1-g_k(z)=z f_k'(z)/f_k(z)\ge\gamma_k(v).               \tag{4}
$$
在 $z=0$ 连续取值。等号来自 $\Phi_k'(z)=z\Phi_{k+2}(z)/k$。$g_k\ge0$ 由 $\Phi_k$ 对 $\Phi_{k+2}$ 的偶次系数比随次数增加即得。$f_k'$ 是指数倾斜后第一坐标的方差，故严格正。$k=1$ 时用 $f_1=\tanh$ 和 $z\le v$ 即得下界。对 $k\ge2$，紧区间由连续性处理。在 $z\ge4$，第一坐标记为 $U$，则 $w=z(1-U)$ 的倾斜后密度正比于
$$
       w^{(k-3)/2}(2-w/z)^{(k-3)/2}e^{-w}\mathbf1_{0<w<2z}.
$$
其归一化常数有一致上界，只须在 $w\le z$ 用 Gamma 积分，在另一半用指数尾和至多多项式的未倾斜积分。故 $[1/4,1/2]$ 与 $[1,2]$ 上分别有一致正概率，给出 $f_k'(z)\ge c_k/z^2$，再用 $f_k\le1$ 即得 (4)。

由 (3)–(4)，危险率对三种导数 $D^0,D,D-\gamma_k(v)D^0$ 均不增。最后一个导数中 $\gamma_k(v)$ 取当前点的数值。

## 乘入其余作用

上述三种变化的 $t$ 均不减。为使用有限增量，也可先在第三种导数中将系数略减，沿一个足够短的参数区间用同一数值。由危险率比较，各种变化的半径基权在同时乘任一公共的连续非负非降函数后，仍使半径平方随机增大。这是[上尾比的加权规则](../../../ising-to-o-n/work/phase-diagram/signal.md#二上尾比与任意非降乘子)。运用时公共函数只须在两支撑的并集上定义。单独降低 $a$ 时，$\partial_v\log W_{t,v}=y f_k(vy)$ 对 $x$ 非增，直接有似然比序。

给定各半径，第二组作用为圆周上的非负系数余弦和。角配分随每个半径增加，对数超模。事实上非负的单项式一、二阶混合偏导分别乘余弦均值，另外的项是余弦间协方差，均由 Ginibre 非负。$F$ 的条件均值也随半径增加。所以只改变 $i$ 的基权时，其余点在给定 $r_i$ 后满足 FKG 格条件，并且随 $r_i$ 随机增加。把其余点和角度全部积分，留给 $i$ 的配分乘子连续正且不减。前一段的随机序遂能用于 $\langle F\rangle$。取微分并将略减的系数送回原值。所有导数均存在，可直接使用缩放前的单位球面变量检查。

最后 $D_i^0-D_i$ 是降低 $v_i$ 的对数导数，故 (2) 的右侧也成立。

## 实际记录

例如取齐次 $t_i=t$，原铁磁边为 $t J_{ij} s_i\cdot s_j$，$J_{ij}\ge0$。依[横向高斯记录](../../../ising-to-o-n/work/phase-diagram/signal.md#一条件核)，在每条无向边记下
$$
          G_{ij}=\sqrt{J_{ij}}(V_i+V_j)+t^{-1/2}\xi_{ij},
          \qquad A_i=\sum_{j\sim i}\sqrt{J_{ij}} G_{ij},
$$
$\xi_{ij}$ 为独立标准 $k$ 维高斯。给定表后，消去 $V$ 的相互作用，得到 (1)，其中角作用为
$$
     \sum_{ij}J_{ij}r_i r_j\cos(\theta_i-\theta_j)
               +\tfrac12\sum_i\Big(\sum_{j\sim i}J_{ij}\Big)r_i^2.
$$
每点的 $a_i$ 足以确定条件圆周和半径的联合律。低维的 $k=1$ 也包括在比较中。这里没有假定记录表在两个温度下同律，(2) 未能直接移除外层的记录平均。
