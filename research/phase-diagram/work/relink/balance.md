# 首达时体积得分的严格正号与余图角积分的严格负号

研究推导，待复核。固定 $N\ge3$，沿用[两处访问的次序](sequence.md)的单条通场路、$r,s,A$ 与有序紧逆温区间。在有限正场取初始预算 $q=\beta/2$，$Q=Q_\tau$ 是跑完这一条路的剩余表，$Q^\sigma=Q_{\sigma_t}$ 是[首达](stop.md)事件 $E_t=\{T_y>t q\}$ 发生时的停止表。记 $\mathbb E^t=\mathbb E_x(\,\cdot\mid E_t)$，星导数 $\partial_v$ 仍只改 $q_v$，不改场强系数和步权。

## 两项各比所求答案大两阶

有限图上的终值得分为
$$
     P_v(Q)=\partial_v\log H(Q)
        =\frac{\alpha-1}{Q_v}+C_v(Q),\qquad
                   C_v(Q)=\partial_v\log Z_h(Q).
$$
$Z_h$ 只含角积分，不含球面径向体积幂。设
$$
   V_R=(\alpha-1)(\mathbb E^t-\mathbb E_x)Q_v^{-1},\qquad
   L_R=(\mathbb E_x-\mathbb E^t)C_v(Q),\qquad
   W_\beta=\sum_{j\ge1} j p_j\,\frac{\alpha-1}{\alpha+j-2}.
$$
三者均用正场先体积后撤场的次序，$V_R,L_R$ 还依赖于几何和门槛 $t$。有 $\sigma>0$ 使对全部 $0\le t<1$ 一致，
$$
 \boxed{\begin{aligned}
   V_R&=\frac{W_\beta}{2\pi\rho q}\,
                  \frac{A+r-s}{r s}+O(R^{-1-\sigma}),\\
   L_R&=\frac{W_\beta}{2\pi\rho q}\,
                  \frac{A+r-s}{r s}+O(R^{-1-\sigma}),\\
   V_R-L_R&=-\frac{\rho'}{2\pi\rho}\,
        A\,\frac{(x-v)\cdot(y-v)}{r^3 s^3}+O(R^{-3-\sigma}) .
 \end{aligned}}                                                     \tag{1}
$$
因此当三角不等式 $A+r\ge s$ 有固定比例余量时，达到远点会提高 $v$ 的体积得分，同时压低角积分得分。后者是**有界变量**，没有体积项的负矩困难。两项的严格符号与 $\rho'$ 的正负无关。首达的时间门槛甚至可随温度和距离变化。

特别在 $v=0,\ x=-y=R\mathbf e_1$，
$$
  \boxed{\qquad
       R^2\left(1-\frac{L_R}{V_R}\right)
                       =\frac{q\rho'}{W_\beta}+O(R^{-\sigma}) .
             \qquad}                                                \tag{2}
$$
这给出带腿正号与真实得分的一个有量级的比较。在此几何下，[带一枚原点腿的严格正号 (1)](tag.md#结论)乘 $2/\beta$ 为 $1/(\pi\rho R^3)+O(R^{-3-\sigma})$，用未另加腿的同一条路也能读出它，取 $q V_R/(W_\beta R^2)$ 即可。相较这一项，无腿得分还需扣掉 $L_R$ 在二阶相对精度内的影响。

## 体积项

写 $u=T_v/q$。由[次序和全密度 (1)](sequence.md#结论)，对于 $f(z)=z/(1-z)$ 有
$$
   \mathbb E^t f(u)=
       \frac{A+r}{2\pi\rho\,r s}
                       \int f\,d\lambda+O(R^{-1-\sigma}).
$$
对未给定的均值，用[一点首达 (2)](stop.md#全部门槛的同一响应)的尾概率，乘 $f'$ 积分得
$$
   \mathbb E_x f(u)=
       \frac1{2\pi\rho r}\int f\,d\lambda +O(R^{-1-\sigma}).
$$
固定 $R$ 时可先按[时间负矩 (4)](score.md#剩余图上的一处得分)作一致可积截断。$t<1$ 固定时条件概率的极限为正，随后再用对全部门槛一致的估计。由于
$$
            (\alpha-1)\int f\,d\lambda
               =(\alpha-1)\sum_{j\ge1} j p_j(\alpha+j-1)
                           \int_0^1 z(1-z)^{\alpha+j-3}\,dz
               = W_\beta ,
$$
并且 $q/Q_v=1+f(u)$，得到 (1) 首式。要求 $\alpha>1$ 的原因正在这里。

## 角积分项

对任意剩余表 $0<Q_i\le q$ 有
$$
     0\le C_v(Q)\le
             \frac1N\left(h_v+\sum_j J_{vj}\sqrt{2q}\right)^2 .
                                                                    \tag{3}
$$
在给定邻点后写局部向量场为 $B$。均匀球面关于实际半径的单点积分为
$$
                   \Phi(Q_v)=\sum_{n\ge0}
                        \frac{(Q_v|B|^2/2)^n}{n!(\alpha)_n}.
$$
逐项比较 $0\le\Phi'\le |B|^2\Phi/(2\alpha)$，对邻点再作平均即得。场系数 $h_v$ 在齐次计算中为 $h/\sqrt\beta$。热得分的总差由[首达得分 (1)–(2)](stop.md#全部门槛的同一响应)给出，且可在终时读取，故 $L_R$ 的极限及余下两式均成立。这并未要求两份减时表上的整个条件自旋律存在统一热力学极限。

若要求只跑到 $y$ 的停止时刻，则定义
$$
   V_R^\sigma=(\alpha-1)
              \left(\mathbb E^t (Q_v^\sigma)^{-1}-q^{-1}\right).
$$
此处减初值，对未停止时的可知事件不再另作改权。无交替时只有 $v\prec y$ 给出非零耗时，有交替时用全耗时作上界，由[次序 (1)](sequence.md#结论)得
$$
       V_R^\sigma=\frac{W_\beta}{2\pi\rho q}
                             \frac A{r s}+O(R^{-1-\sigma}).
$$
剩余得分应读 $\partial_v\log(Z_h M_y)(Q^\sigma)$ 减去 $\partial_v\log(Z_h M_x)(q)$ 在 $\mathbb E^t$ 下的均值。它恰等于 $-V_R^\sigma+(V_R-L_R)$，因得分是鞅。这里没有把带 $M_y$ 的读数也用 (3) 上界。反向共线等距时，停止时刻的体积项与 (1) 终时的体积项首项相同。

## 温区积分

在任意正紧温区，$p_1\le W_\beta\le\eta$，靠近有序集边界时由[次数尾](../rigidity/visit.md#每个次数的下界与相对误差)知 $W_\beta/\eta=1+O(m^2)$。因此
$$
              \frac{W_\beta}{q\rho}\asymp D^{-1}
$$
且靠近零磁化集合时一致趋零，见[扩散速度 (1)、(4)](speed.md)。若有序分支有有限右端 $b$，取固定内点 $a_0$，反向共线等距，则
$$
    \lim_{z\uparrow b}\lim_{R\to\infty}
        \int_{a_0}^z \frac{W_\beta}{q\rho}\,
                R^2\left(\frac{L_R}{V_R}-1\right)_+\,d\beta
                       =+\infty .
$$
只用 (2) 及端点的刚度消失。非负权在端点趋零，三、四分量时还可用[温度幂界](orthogonal.md#两个远点的温度模)。所以只要在这两个正数的比上控制超过一的部分，允许先乘这一消失权再积分，就能排除退序。尚无该二阶相对比较。
