# 正场中一个源的两个配对终点

在有限 $XY$ 铁磁图上取 $h_i\ge0$，场沿 $X$。记 $K_{ij}=\langle Y_iY_j\rangle$，$C_{ij}=\operatorname{Cov}(X_i,X_j)$，$m_i=\langle X_i\rangle$。导数 $\partial_i$ 指纵向场 $h_i$。已知[横向响应](response.md#正场与分离源)给
$$
 0\le C_{ij}\le K_{ij},\qquad
 \mathcal J(i;j,k):=-\partial_i K_{jk}
 =m_i K_{jk}-\langle X_iY_jY_k\rangle\ge0,\qquad
 \sum_k h_k\mathcal J(i;j,k)=K_{ij}-C_{ij}.                              \tag{1}
$$
最后一式对 $m_j=\sum_k h_k K_{jk}$ 微分得到。且 $\langle X_iY_jY_k\rangle\ge0$，因给定分量幅度时两色符号各成铁磁 Ising，故 $\mathcal J(i;j,k)\le m_i K_{jk}$。

## 两次独立配对

取独立双份同场，令 $\theta=u+v,\theta'=u-v$。外场视为通往同一零角幽灵点的边。逐条展开 $2J_e\cos(\nabla_e u)\cos(\nabla_e v)$ 和 $2h_i\cos u_i\cos v_i$。给定全部带标号的次数，在两角层分别取独立均匀定向，要求所有格点守恒。除幽灵点外，每处独立均匀配对入出半边。每条源边副本叫作一个端点，位置记为 $x_\alpha$。它必与另一端点相连。给定次数 $n$，写 $p_{\alpha\gamma}(n)$ 为任一角层中该配对的概率，令 $p_{\alpha\alpha}=0$。这是对称的随机转移矩阵。给定无向配对，各开放迹的方向独立且公平。因此对不同端点 $\alpha,\gamma$，
$$
 p_{\alpha\gamma}(n)=-\mathbb E[\sigma_\alpha\sigma_\gamma\mid n],
$$
其中 $\sigma$ 按源边一致参考方向读该角层中的正负定向。

令 $n_i$ 为 $i$ 处源边总数，$\sum_{i,j}^{*}$ 表示 $x_\alpha=i,x_\gamma=j$ 的互异有序端点求和。三下标时相应地取三条互异端点，第三条记为 $\delta$。有
$$
\begin{aligned}
 \mathbb E n_i&=2h_i m_i,\\
 \mathbb E \sum_{i,j}^* 1&=2h_i h_j(C_{ij}+2m_i m_j),\\
 \mathbb E \sum_{i,j}^* p_{\alpha\gamma}&=2h_i h_j K_{ij},\\
 \mathbb E \sum_{i,j}^* p_{\alpha\gamma}^2&=2h_i h_j C_{ij},\\
 \mathbb E \sum_{i,j,k}^* p_{\alpha\gamma}p_{\alpha\delta}
       &=2h_i h_j h_k\mathcal J(i;j,k).                                 \tag{2}
\end{aligned}
$$
这些公式包括位置重合的情形。

**证明。** 标记源边副本并去除其阶乘。在两角层都不读方向时，插入 $2h_i\cos u_i\cos v_i=h_i(X_i+X_i')$。只读 $u$ 方向时，插入 $\mathrm i h_i(Y_i+Y_i')$，只读 $v$ 方向时为 $\mathrm i h_i(Y_i-Y_i')$，两个方向都读时为 $h_i(X_i-X_i')$。前四式立得。末式在 $\alpha$ 读两向，在 $\gamma,\delta$ 分别只读一个方向，故除去 $h_i h_j h_k$ 后读
$$
 -\mathbb E[(X_i-X_i')(Y_j+Y_j')(Y_k-Y_k')]
 =2(m_iK_{jk}-\langle X_iY_jY_k\rangle).
$$
以上操作只对给定重数的有标号副本进行，故不同角层的独立性可直接使用。

由 (2) 的二阶 Cauchy–Schwarz 立得
$$
 \boxed{\qquad K_{ij}^2\le C_{ij}(C_{ij}+2m_i m_j).\qquad}                \tag{3}
$$
零场坐标可先添严格正的小场再取极限。式 (3) 也可直接用双角展开证明。其等价式为
$\langle\cos(\theta_i-\theta_j)\rangle\langle\cos(\theta_i+\theta_j)\rangle\ge m_i^2m_j^2$。

## 终点位移与曲率

任取实函数 $u_i$，这里 $u$ 改表确定性检验。令
$$
 \mathcal V(h)=\tfrac12\sum_{i,j}h_i h_j K_{ij}(u_j-u_i)^2,\qquad
 \mathcal C(h)=\tfrac12\sum_{i,j}h_i h_j C_{ij}(u_j-u_i)^2 .
$$
用一条根端点 $\alpha$ 和两角层的独立配对终点 $\gamma,\delta$，记 $d_{\alpha\gamma}=u_{x_\gamma}-u_{x_\alpha}$。则
$$
 \boxed{\quad
 \sum_i h_i\partial_i\mathcal V
 =\tfrac12\mathbb E\sum_\alpha
     \left(\sum_\gamma p_{\alpha\gamma} d_{\alpha\gamma}\right)^2,\qquad
 4\mathcal C-2\mathcal V
 \le\sum_i h_i\partial_i\mathcal V\le 2\mathcal V .
 \quad}                                                                 \tag{4}
$$

确实，$\mathbb E\sum_{\alpha,\gamma}p_{\alpha\gamma} d_{\alpha\gamma}^2=4\mathcal V$，且用 $p^2$ 替代 $p$ 时为 $4\mathcal C$。从 (2) 的末式得到
$$
 \sum_i h_i\partial_i\mathcal V
 =2\mathcal V-\tfrac14\mathbb E
   \sum_{\alpha,\gamma,\delta}p_{\alpha\gamma}p_{\alpha\delta}
              (d_{\alpha\gamma}-d_{\alpha\delta})^2 .
$$
此式允许两终点相同，因平方差自动为零。展开即得等式。上界用 Jensen，下界用 $\gamma\ne\delta$ 的项上
$2d_{\alpha\gamma}d_{\alpha\delta}\ge-d_{\alpha\gamma}^2-d_{\alpha\delta}^2$。

取有限自由盒内齐次正场，从内部原点的全部源端中按计数加权选一个根，归一化常数 $2h m_0$。在其两层分别读取终点位置 $Y,Z$。则
$$
 \mathbb P(Y=x)=h K_{0x}/m_0,\qquad
 \mathbb P(\gamma=\delta,\ Y=x)=h C_{0x}/m_0,\qquad
 \mathbb P(\gamma\ne\delta,\ Y=x,Z=y)=h^2\mathcal J(0;x,y)/m_0 .
$$
$\gamma=\delta$ 是同一条副本，不能仅比较位置。三个概率由固定 $h$ 的指数衰减和实矩极限传到无限体积。对第三个概率只需逐项收敛，再用已得的两个边缘可和性保证总质量不损失。无限体积只定义这三个读数的联合律，不据此假设有无限配对过程。特别地
$$
 \mathbb P(\gamma=\delta)=\frac{h M'(h)}{M(h)} .
$$
这里 $M'(h)=\sum_x C_h(x)$。在任一严格正的紧场区间由 $0\le C_h\le K_h$ 和[统一衰减](screen.md#正场统一衰减)，有限盒导数可先积分后取极限。限核关于场连续，因[Lee–Yang 的半平面估计](slit.md#复场的一致有界性)同样控制平行协方差，故上式逐点成立。

## 全空间读数

在全空间三维模型令 $u_x=x_1$，置
$$
 \rho(h)=\tfrac{h^2}2\sum_x x_1^2 K_h(x),\qquad
 \rho_L(h)=\tfrac{h^2}2\sum_x x_1^2 C_h(x).
$$
有
$$
 h\rho'(h)=h M(h)\,\mathbb E[Y_1 Z_1],\qquad
 4\rho_L(h)-2\rho(h)\le h\rho'(h)\le2\rho(h).                             \tag{5}
$$
将 (4) 除以体积，先在任意严格正的紧场区间沿 $\log h$ 积分，再取自由盒极限。左侧的单位体积读数由统一衰减和内点夹逼趋向所列量，右侧平方项用根端表示，两个边缘位移有一致指数尾，故内点极限可按位置求和。$\mathcal J$ 是局部矩组合，关于正场连续可由前述半平面估计再用 Cauchy 估计得出，对三个场偏导时只需额外在一个场变量的小圆上取界。故极限右侧连续，积分等式可逐点微分。式 (5) 给出[正场刚度](stiffness.md#正场刚度)随场变化时的一个方向读数。

若 $m_i m_j$ 相对 $K_{ij}$ 很小，则 (3) 强迫 $C_{ij}$ 接近 $K_{ij}$。但在 $m_i m_j$ 占优时，(3) 只给出量级 $K_{ij}^2/(2m_i m_j)$ 的下界。它没有提供反向上界。这个区别直接影响[二阶矩体积判据](volume.md)。
