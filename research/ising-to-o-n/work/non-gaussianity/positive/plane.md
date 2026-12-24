# 一张反射面上，两枚真根相对一枚平滑根的密度有伸缩指数尾

**研究推导，待复核。** 三维最近邻零场铁磁单位球面，固定有限 $N\ge2$，取[偶周期磁化率端点](../../continuity/endpoint.md)的平移不变态。以下只用反射正性、联合谱锥、红外点值界及[逐缝二荷锥](../plateau/seamfield.md#每张缝的二荷锥)。这里先处理[内盒比较](../summable/pivot.md)的单张反射面版本。

## 结论

取一张半整坐标反射面，在充分大的偶周期盒上作[实横场割缝](../plateau/seamfield.md#平面副本与实高斯变量)，包括对径处的另一张面。用 $A,B$ 表示两侧净二荷积分，$d\omega$ 含全图配分的倒数。以下极限统一表示先固定格点位置和窗，再取周期长度趋于无穷的上极限。$P$ 是一侧的任意有限支撑格点概率，离所用反射面至少 $cR$，$c>0$。取固定充分小的 $\rho>0$，$l=\lfloor\rho R\rfloor$，以 $\mathcal C=[-l,l]^3\cap\mathbb Z^3$ 上的平移平均为
$$
       Q=\frac1{|\mathcal C|}\sum_{x\in\mathcal C}\tau_x P,
             \qquad \|Q\|_\infty\lesssim R^{-3}.
$$
取对面非负有限支撑窗 $U$，只要求
$$
                   \limsup\|B(U,U)\|_{L^2(d\omega)}\le C R .
$$
例如总质量 $O(R)$、与面相隔 $cR$ 的任一对侧小帽均可。记 $H=A(P,P)/A(P,Q)$，零除零取零。存在 $a>0$ 使
$$
   \boxed{\qquad
       \limsup\int A(P,P)\exp(a H^{1/3}) B(U,U)\,d\omega\lesssim1 .
             \qquad}                                                \tag{1}
$$
故对任意固定 $p>1$，$\limsup\int A(P,Q) H^p B(U,U)\,d\omega\lesssim_p1$。取 $Q$ 为逐点支配所给平均的固定正份额的体积概率也可。若只有少量投影资料可读，按两份测度投影后的密度亦有所有这些矩，由条件 Jensen 即得。

## 单侧积分的格点展开

写 $m(x)=A(\tau_x P,\tau_x P)$。第一坐标正向取为远离镜面，$x_*=(-l,-l,-l)$，$\nabla^\alpha$ 表三向单位前差分的乘积。对非负多指标 $\alpha$，$n=|\alpha|$，有
$$
       \limsup\|\nabla^\alpha m(x_*)\|_{L^2(d\omega)}
                 \le C_0 R^{-1}(C_1/R)^n n! .                      \tag{2}
$$
确实平方后是 $\tau_{x_*} z_P^2$ 的整词平移差分的物理反射平方。将反射面向根移动 $\lfloor cR/4\rfloor$ 格，未作差分的反射范数至多 $C_0/R$，因同侧两腿皆同号，按[逐对抽取](../reconnect/exchange.md#结论)及分离二点上界即可。相同的论证给出结论中 $U$ 的例子。在移动余量上用[平移联合谱](../plateau/spread.md#整体平移)，法向乘子为 $e^{-E}-1$，两个横向乘子为 $e^{\mathrm i k_j}-1$，模均至多 $C E$。用 $E^n e^{-c'R E}\le n!/(c'R)^n$ 即得 (2)。此处谱估计只对已取极限的物理反射平方使用，每个 $R$ 所用差分有限。

在有限图上逐份记录置
$$
       M=\sum_{0\le\alpha_i\le2l}
             \frac{(16l)^{|\alpha|}}{\alpha!}
                         |\nabla^\alpha m(x_*)| .
$$
将 $\rho$ 取得使 $48\rho C_1\le1/2$，由 (2) 和多项式展开有 $\limsup\|M\|_2\le2C_0/R$。格点上恰有
$$
       m(x)=\sum_{0\le\alpha_i\le 2l}
              \prod_{i=1}^3\binom{x_i+l}{\alpha_i}
                         \nabla^\alpha m(x_*).
$$
这是对三向平移各自使用二项式定理。保留 $|\alpha|\le k$ 的项，所得实多项式记作 $p_k$。在整个实立方体 $[-l,l]^3$ 上有 $|p_k|\le M$，在其中的格点上 $|m-p_k|\le 8^{-k}M$。确实每个广义二项式分子的各因子模至多 $2l$。特别 $0\le m(0)\le M$。

## 从局部最大值回到一枚平滑根

只需看 $m(0)>0$ 的记录。令 $k=\lceil\log(16M/m(0))\rceil$，在实立方体上取多项式
$$
                  p(x)=p_k(x)\prod_{i=1}^3(1-x_i^2/l^2)^{2k}.
$$
在原点 $p(0)\ge15m(0)/16$，而在有一个 $|x_i|\ge0.9l$ 的地方 $|p(x)|\le M(0.19)^{2k}\le m(0)/16$。设绝对最大值为 $S$，则它在内区达到。每个方向的次数至多 $5k$，在所有 $|x_i|\le0.95l$ 处
$$
                            |\nabla p|\le C k S/l .
$$
这里是普通微分。固定其它两个坐标，令 $x_i=l\cos\theta$，就得到实轴上模至多 $S$ 的次数 $5k$ 三角多项式。在复平面其模至多 $S e^{5k|\Im\theta|}$，由乘上相应最高次幂后在单位圆内外分别用最大值原理。取半径 $1/(5k)$ 作 Cauchy 估计，再用内区的 $|\sin\theta|$ 下界即可。

故在某个半径 $c_1l/k$ 的小立方体上 $|p|\ge S/2$。若 $c_1l/k\ge1$，至少有 $c_2|\mathcal C| k^{-3}$ 个格点满足 $|p_k|\ge S/2$，从而 $m(x)\ge m(0)/4$，因为 $m\ge0$ 且逼近误差至多 $m(0)/16$。若 $c_1l/k<1$，只用原点仍有同样的计数下界，取 $c_2$ 足够小即可。于是由[二荷锥](../plateau/seamfield.md#每张缝的二荷锥)
$$
       A(P,Q)\ \ge\ \frac{\sqrt{m(0)}}{|\mathcal C|}
                  \sum_{x\in\mathcal C}\sqrt{m(x)}
                     \ \gtrsim\ k^{-3}m(0).
$$
所以 $H^{1/3}\lesssim 1+\log(M/m(0))$。取 $a$ 足够小，(1) 的被积函数至多 $C M B(U,U)$，用二阶 Cauchy 即得 (1)。

这里只用一张平面分割。对有界内盒的全部出盒边同时给定时，(2) 左边的平方积分还没有同样的物理反射表示。特别，(1) 尚不能直接用于包围根的整张径向壳。
