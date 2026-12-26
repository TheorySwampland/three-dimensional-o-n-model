# 真实角流在完整外部下的条件均值及其高斯尾

**研究推导，待复核。** 三维最近邻铁磁 XY，取 $\beta_\chi$ 处零场自由态。令 $Q$ 为边长 $R$ 的格立方，$\mathcal E$ 包含 $Q^c$ 上的全部真角，以下取它们生成的事件域。对正向边 $e=(x,x+e_i)$ 取
$$
      j_e=\beta_\chi\sin(\theta_{x+e_i}-\theta_x),\qquad
      J_Q(b)=\sum_{e\cap Q\ne\varnothing} b_e j_e ,
$$
即内边和碰到边界的键都计入。$b_e$ 是确定的实数。先给任意 $b$ 的有限图估计，后给缓变 $b$ 的尺度结论。

## 准许任意方向的边试验

在有限铁磁 XY 图中给定任意点表的真角。将这些点全部钉零，保留其余点积分，对各边施加整数流的实角相位 $t b_e$。以 $K_{\rm pin}(b)$ 表在 $t=0$ 的负对数配分二阶导数，$K(b)$ 表未钉扎时的对应二阶导数。则对真实给定表的条件均值 $m=\mathbb E[J(b)\mid\mathcal E]$，
$$
 \boxed{\begin{aligned}
      \log E e^{t m}
         &\le \tfrac12 t^2 K_{\rm pin}(b)
                      +\log[Z(t b)/Z(0)]
          \le \tfrac12 t^2 K_{\rm pin}(b),\qquad t\in\mathbb R,\\
      E m^2 &\le K_{\rm pin}(b)-K(b).
 \end{aligned}}                                                       \tag{1}
$$
$Z$ 指未给定真角的原图配分，$J(b)$ 也按相应边的强度定义。约定相位使配分对数的一阶导数为正向角流的均值。

确实，固定观测角 $y$ 的配分 $Z_y(t b)$ 与全钉零配分只差一个实边相位背景。由[任意实背景的相位 Hessian 上界 (3)](../../continuity/cumulant.md#四阶张量)，对数的二阶导数不低于 $-K_{\rm pin}(b)$，故
$$
              \log [Z_y(t b)/Z_y(0)]
                     \ge t m(y)-t^2 K_{\rm pin}(b)/2 .
$$
指数化后按真实表平均，分母恰被消去。$Z(t b)\le Z(0)$ 来自非负 Fourier 系数。在零点比较两次导数便得第二行。这个推导没有把单次固定角背景的协方差上界换成零场值。若只改碰到 $Q$ 的边，则真角条件核只用外邻点，有限自由穷竭即给全格第一行的最后一界。也可再对所给外部用任意私有通道，按条件 Jensen 保留高斯尾。

## 边界仿射速度

用[标准柱曲率](../../os/vector/twist.md)记
$$
                  B_R=1+\sum_{\substack{l=2^k\le R\\k\ge0}}\mathcal T_l .
$$
先取 $b_e=a_i$，$a\in\mathbb R^3$。则
$$
                       K_{\rm pin}(b)\le C R^2 B_R |a|^2 .             \tag{2}
$$
更一般，当 $b$ 是某个顶点函数的梯度，且在全部外邻点 $z$ 上该函数的限制 $f$ 关于最大范数为 $D$-Lipschitz，右侧也可换成 $C R^2 B_R D^2$。

以 $S$ 为外邻点表，每条接触外邻点的边独立给一个标签也可以。略去外部固定点间的边。作内部角变量代换，只留下外角速度 $f$。在 $Q$ 内记 $u_z(x)=J_{xz}$，$h=\sum_{z\in S}u_z$，以 $K_h(x,y)$ 表纵场 $h$ 下的横向二点。由[旋转等式](../../lee/response.md#正场与分离源)，有
$$
              K_{\rm pin}(b)
              =\tfrac12\sum_{z,z'\in S}
                    (f(z)-f(z'))^2 u_z^{\mathsf T} K_h u_{z'}.          \tag{3}
$$
具体地，外角对数配分的负 Hessian 非对角项为 $-u_z^{\mathsf T}K_hu_{z'}$，行和为零，故得此式。各项非负。

按距离 $s\le|z-z'|_\infty<2s$ 分成二进档。$s$ 有界时利用 $\sum_{z'}u_z^{\mathsf T}K_hu_{z'}\le\sum_x u_z(x)$，合计 $O(D^2R^2)$。其余每档把 $S$ 分入半径 $l=s/32$ 的 $O((R/s)^2)$ 只盒，$l$ 取二次幂。对其中一片 $A$，可作配对的另一片并 $B$ 都在它的四倍盒外。以 $u_A,u_B$ 表相应场和。因横向核随正场逐项不增，
$$
               u_A^{\mathsf T} K_h u_B
                \le u_A^{\mathsf T} K_{u_A+u_B}u_B
                \le C\mathcal T_l .
$$
末步先恢复 $B$ 各点为外标签，再补足缺边及将两端放大，使用[接线增边](../../lee/phase/rayleigh.md)和[六面比较](../../os/vector/twist.md#把三维环带压到一个标准柱体)。这里 $A,B$ 外的其它标签可以先按删去它们的图理解。相乘后每档贡献至多 $C D^2 R^2\mathcal T_l$。证明了 (2)。

## 一般缓变的边表

设 $R$ 为二次幂，$b_e$ 由 $b_i(x/R)$ 或相应的边中点值给出，$b$ 是三个 $C^\gamma$ 函数，$1/2<\gamma\le1$。则
$$
   \boxed{\qquad
     \log E\exp\{t\,\mathbb E[J_Q(b)\mid\mathcal E]\}
               \le C_\gamma t^2 R^2 B_R \|b\|_{C^\gamma}^2 .
   \qquad}                                                           \tag{4}
$$
先只取起点 $x\in Q$ 的边，额外 $O(R^2)$ 条边的费用用 $K_{\rm pin}(b)\le\beta_\chi\sum b_e^2$。对 $Q$ 逐级二分，作各个分量的分块常数近似。最粗档是常数方向，其余边长 $l$ 的一档中，每块的三分量向量大小至多 $C\|b\|_{C^\gamma}(l/R)^\gamma$。

对一档，在每个子盒的最外两层把自旋都钉零，由相位 Rayleigh 比较只增加曲率。两端都钉住的边取裸二次型，共 $O((R/l)^3 l^2)$ 条。每个子盒内剩下的图对本档的方向恒定，可分别用 (2)；它们已相互独立。最小几个尺度直接用裸界即可。故在 $K_{\rm pin}$ 的半范数下各档费用至多
$$
         C R\sqrt{B_R}\,\|b\|_{C^\gamma}(l/R)^{\gamma-1/2}.
$$
求和后平方，再用 (1)，得 (4)。边长不是二次幂而测试紧支于某个内区时，可将支撑拆给固定个边长为二次幂的内盒，用光滑分割和条件 Jensen。常数可依赖支撑的相对余量。

## 在临界点的两个尺度

由[临界柱曲率的严格幂](../intersect/stiff.md)，$B_R\le C R^{1-\delta}$，某个 $\delta>0$。故体积平方根单位下，完整外部对任一固定缓变角流窗的预测在 $p$ 阶至多 $C\sqrt p R^{-\delta/2}$。若标准柱曲率一致有界，则在原格角流和上得到 $C\sqrt p R\sqrt{\log(2R)}$。尚未由 (4) 在这个前提下去掉平方根对数。

特别地，记 $c=\beta_\chi E(s_0\cdot s_{e_i})$。对边长 $R$ 的立方体及全部接触该盒的同向边，(1)–(2) 给出
$$
       0\le c(R+1)R^2-
           E\operatorname{Var}(J_Q(e_i)\mid\mathcal E)
                         \le C R^2 B_R .                             \tag{5}
$$
事实上左边是 $K(e_i)+E m^2$。由此[重采方差判据](../../ward/rod.md#角曲率的局部方差扣除)中的 $v=c$ 在 XY 成立。本页没有把任意背景的相位 Hessian 比较推至球面自旋，也不在此断言高分量的同一结论。
