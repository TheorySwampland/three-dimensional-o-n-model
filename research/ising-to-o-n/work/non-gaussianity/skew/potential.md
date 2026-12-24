# 用二维受益块把齐次振幅响应推进到三十二分之一次幂

**研究推导，待复核。** 采用[双场](field.md)的三维最近邻铁磁单位球面，$N=3,4$，$\beta=\beta_*$ 或任一 $m_\beta=0$ 的正温度参数。记 $D$ 为固定实对称无迹矩阵，
$$
        P_D(h)=\lim_{L\to\infty}L^{-3}
                 \log\mathbb E_L\exp\!\left(h\sum_i s_i^\mathsf T D s_i\right)
$$
为零场偶周期立方体的相对压强。则对 $|h|\le1$，
$$
             \boxed{\qquad
                    0\le P_D(h)\lesssim_D |h|^{1+1/32},
                           \qquad |P'_{D,\pm}(h)|\lesssim_D |h|^{1/32}.
               \qquad}                                              \tag{1}
$$
不假设磁场 Wick。这里保留普通磁场中的局部二荷估计，用[可见投影的方差界](../../center-kernel/projection.md#一模型和结论)支付一段单点凹势的变化。对两块振幅，这给[薄层场](../cascade/surface.md)中的 $\sigma=2/33$，仍小于[稀疏累加所需的速度](../cascade/plate.md)。

## 先只取二维块上的正场

取 $A$ 为二维平面，$B=A^\perp$，$X,Z$ 是 $A$ 内相互垂直的实单位轴。写
$$
      q_i=|P_A s_i|^2-2/N=(N-2)/N-|P_B s_i|^2,\qquad
      p_L(h,t)=L^{-3}\log\mathbb E_L
                       e^{\sum_i(hq_i+tX_i)}.
$$
在本节取 $h\ge0,t>0$，记 $m_L(h,t)=\partial_t p_L(h,t)$。隐去 $X,Z$，余下坐标 $y_i=P_B s_i$ 的附加单点势是 $-h|y_i|^2$，在闭球上凹。取整图的 $F=\sum_i|y_i|^2$，有 $|\partial_{y_i} F|\le2$，由[投影 Poincaré (1)](../../center-kernel/projection.md#一模型和结论)直接有
$$
       \boxed{\qquad
         \partial_h^2 p_L(h,t)
            =L^{-3}\operatorname{Var}_{h,t}F\le4m_L(h,t)/t.
              \qquad}                                               \tag{2}
$$
这里的 $m_L$ 是对给定 $y$ 后的条件磁化先取期望再按全体积平均的值。到这一步任意 $N\ge3$ 都可用。

给定振幅 $|P_A s_i|^2$，两块各自是 Ising 或 XY 图。$t$ 由零增至正值时，振幅边缘随机递增，由[带场振幅格条件](../spur/lock.md#第一枚根不能单独消失)及[带场角配分比](../cascade/power.md#有限图的随机支配)即得。$h$ 倾斜是振幅单点因子的乘积。因而
$$
    \partial_h p_L(h,0)
       \le\partial_h p_L(h,t)
       \le\partial_h p_L(0,t)+\frac4t\int_0^h m_L(u,t)\,du .        \tag{3}
$$
左边这个比较是本页使用维数上限的地方。

在没有振幅场时，其余 $N-1$ 根轴同分布。令 $Y$ 为其中任一根，则
$$
       \partial_h p_L(0,t)
                 =\frac{N-2}{N}\,\mathbb E_{0,t}(X_0^2-Y_0^2).
$$
取固定 $t\in(0,1/4]$ 送 $L\to\infty$，由[横向平方和与状态方程 (1)](../../uniform-phase-diagram/ordering/bubble.md#结论)，上式极限至多为 $C t^{4/125}$，普通磁化 $M_0(t)$ 至多为 $C t^{1/125}$。另一方面，$p_L(u,t)\ge0$，由凸性及 Cauchy 有
$$
       m_L(u,t)
         \le \frac{p_L(u,2t)}t
         \le \frac{p_L(0,4t)+p_L(2u,0)}{2t}
         \le \frac{p_L(0,4t)+2h}{2t}
                        \qquad(0\le u\le h).
$$
这里末项只用 $q_i\le1$。于是 (3) 给
$$
      \limsup_L\partial_h p_L(h,0)
          \lesssim t^{4/125}+h t^{-124/125}+h^2/t^2 .
$$
取 $t=h^{125/128}$，三项分别是 $h^{1/32},h^{1/32},h^{3/64}$。这对充分小的 $h>0$ 适用，其余 $h$ 用有界性。有限体积压强从零积至 $h$ 也可直接由 $h\partial_h p_L(h,0)$ 上控，取极限得到正向二维平面的压强界。

## 任意无迹二次型

给定正交基，写 $Q_a=(s^a)^2-1/N$，$Q_{ab}=Q_a+Q_b$。有
$$
               Q_a=\frac1{N-2}\sum_{b\ne a} Q_{ab}.
$$
对 $D$ 或 $-D$ 取特征基，特征值为 $\lambda_a$。因迹为零且 $\sum_a Q_a=0$，
$$
                  s^\mathsf T D s
                      =\sum_a(\lambda_a-\min_b\lambda_b)Q_a .
$$
因此正负两个方向都能改写成有限份二维读数的非负线性组合。对各份用 Hölder，参数只乘依赖 $D,N$ 的常数，得到两侧压强界。下界由 Jensen。最后凸性从 $h$ 到 $2h$ 的割线给导数界，负侧同理。这证明 (1)。
