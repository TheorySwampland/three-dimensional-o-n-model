# 逐轮选择两侧的能量动量

**研究推导，待复核。** 以下有限维不等式把[双侧能量动量的仿射选择](balance.md)用于一串有先后次序的读数。第一侧只须各读数负部的一阶矩小。第二侧只须由总量与前面各轮决定系数时，下一轮的加权均值有下界。

## 读数与结论

固定 $s,t>0,\ s^2+t^2<1$。取一组速度 $v_i$，$1\le i\le n$，如[有限方向的选择](pressure.md#有限方向的仿射选择)，模长等于 $\rho<1$，关于正方形群对称，凸包含半径 $a>\sqrt{s^2+t^2}$ 的闭圆盘。记
$$
      u[w]=u_0+w\cdot u',\qquad (D u)_i=u[v_i],\qquad
      m_s(u)=u_0-s|u'|=\min_{|w|\le s}u[w]
$$
对 $u=(u_0,u')\in\mathbb R^3$。$L$ 为[同一线性公式](pressure.md#有限方向的仿射选择)给出的左逆，$L D=1$，$(L x)_0$ 为各方向读数的平均。

存在仅依赖上述数据的有限整数 $N$ 及 Lipschitz 正齐次函数
$$
           A:(\mathbb R^n)^{N+1}\to\mathbb R^3,\qquad
                x=(x^1,\ldots,x^{N+1}),
$$
满足同时平移律
$$
                A(x+(D u,\ldots,D u))=A(x)+u .                     \tag{1}
$$

对任意总量 $h\in\mathbb R^3$ 有 Borel 系数 $q_{ki}$，仅用 $h$ 和严格早于第 $k$ 轮的读数，非负且总和为一，满足
$$
     \boxed{\quad
        m_s(A(x))\ge-C\sum_{k,i}(x_i^k)_-,\qquad
        m_t(h-A(x))\ge
               \sum_{k,i}q_{ki}(h,x^{<k})\,(h[v_i]-x_i^k).
                          \quad}                                    \tag{2}
$$
两式均为每个样本上的下界。在第二式中，允许使用总量 $h$ 是为了同时控制所有方向的最小值。

## 单轮的选择

取 $s_0>s,\ t_0>t$ 使 $s_0^2+t_0^2<a^2$。对每个 $z\in\mathbb R^n$，定义凸、凹包络
$$
  l_z(w)=\min_{q\in B(w)} q\cdot z,\qquad
  h_z(w)=\max_{q\in B(w)} q\cdot z,\qquad
  B(w)=\{q_i\ge0:\textstyle\sum_i q_i(1,v_i)=(1,w)\}.
$$
取以原点为中心的两个有限凸多边形，分别包含半径 $s_0,t_0$ 的圆盘，但顶点仍在半径 $s_1,t_1$ 的圆盘内，$s_1^2+t_1^2<a^2$。

有 Lipschitz 正齐次函数 $\lambda(z)\in\mathbb R^3$，对每个 $u$ 满足 $\lambda(z+D u)=\lambda(z)+u$，且
$$
    \lambda(z)[v]\ge l_z(v)\quad(|v|\le s_0),\qquad
    \lambda(z)[w]\le h_z(w)\quad(|w|\le t_0).                         \tag{3}
$$
事实上，由[共用重心的两组凸组合](balance.md#共用重心的两组凸组合)，在较大的两个圆盘上存在仿射函数满足同样的不等式。只在两个多边形的顶点施加相应制约，靠凸凹性已够。每个顶点处的包络是有限个线性函数的最小或最大值，因为 $B(w)$ 是多面体。

先只对 $z_*=z-D Lz$ 作选择。在该线性空间内，固定全部顶点所用极值的次序并用坐标符号分区，得有限个有公共面的闭多面锥，其上各包络均线性。将这些锥在一范数单位球面上的截面作相容三角剖分，例如从各面重心向已剖分的边界连锥，维数自低向高。每个顶点选一份可行系数，按单形线性插值后正齐次延拓。所有制约在各锥上线性，故解仍可行。此映射连续、分片线性，因片数有限而 Lipschitz。在原点取零，若空间为零则仅用零值。最后加回 $Lz$，给出 (3) 和所需平移律。

## 各轮最小值

令 $z_i^k=\min_{1\le j\le k}x_i^j$，$z=z^{N+1}$，$\bar z=n^{-1}\sum_i z_i$。取
$$
               \theta=\frac{n}{n+N}
$$
使 $s/(1-\theta)\le s_0,\ t/(1-\theta)\le t_0$，只须 $N$ 固定充分大。定义
$$
            A(x)[w]=\theta\bar z+
                       \frac{1-\theta}{N}\sum_{k=1}^N
                              \lambda(z^k)[w/(1-\theta)] .           \tag{4}
$$
首项不读空间方向。由于速度平均为零，平移 $x$ 后首项增加 $\theta u_0$，后项增加 $(1-\theta)u_0+w\cdot u'$，得 (1)。若所有 $x_i^k\ge0$，(3) 给出 $m_s(A(x))\ge0$。一般情况由 Lipschitz 性得到 (2) 第一式。

对 $1\le k\le N$，取 $w_k$ 在 $|w|\le t/(1-\theta)$ 上极小化 $(h-\lambda(z^k))[w]$，再取 $q^k\in B(w_k)$ 实现 $h_{z^k}(w_k)$。选择可测，$w_k$ 可直接沿一次系数的反方向取，系数为零则取原点。重心权只需在由至多三个仿射无关点给出的有限候选中选择。于是
$$
 \begin{aligned}
    m_{t/(1-\theta)}(h-\lambda(z^k))
      &\ge \sum_i q_i^k(h[v_i]-z_i^k)\\
      &\ge \sum_i q_i^k(h[v_i]-x_i^{k+1})
                                    -\sum_i (z_i^k-z_i^{k+1}),\\
    h_0-\bar z&=\frac1n\sum_i(h[v_i]-x_i^1)
                                    +\frac1n\sum_i(x_i^1-z_i).
 \end{aligned}                                                       \tag{5}
$$
第一行到第二行只用 $x_i^{k+1}\ge z_i^{k+1}$ 和 $q_i^k\in[0,1]$。将 (4) 从 $h[w]$ 中减去，对 $|w|\le t$ 取下确界，其中后 $N$ 项可分别取最小值。以相应系数代入 (5)，因 $\theta/n=(1-\theta)/N$，各轮下降的代价恰好相消。得到 (2) 第二式，第一轮权为 $\theta/n$，第 $k+1$ 轮权为 $(1-\theta)q_i^k/N$。

特别，若有一份作用于 $(x,h)$ 的正算子值概率测度，记其积分为 $M$，并有
$$
              M((x_i^k)_-)\le C I,\qquad
          M(f(h,x^{<k})(h[v_i]-x_i^k))\ge-C I
$$
对每个 $0\le f\le1$ 的 Borel 函数成立，则 $M(m_s(A))$ 与 $M(m_t(h-A))$ 都不低于 $-C' C I$。右端损失只用固定的几何参数。由于先取每个样本上的最小值，再作积分，这也控制[两阶块矩阵](lattice.md#结论)的算子下界。
