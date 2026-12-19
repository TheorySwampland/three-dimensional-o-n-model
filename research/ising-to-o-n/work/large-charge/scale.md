# 自选尺度的首投影与自由柱能隙

取 $\beta=\beta_\chi$，零场最近邻铁磁 XY。横截面为 $B_R=[-4R,4R]^2\cap\mathbb Z^2$，侧壁自由。采用[主文](proof.md)中的原格点时间步、层内各半权的传递算子。以下是全尺度下界，
$$
 \boxed{\displaystyle E_q(R)\ge \frac{c|q|}{R^{5/3}\sqrt{\log(2R)}}
       \qquad (q\in\mathbb Z,\ R\ge1).}                                  \tag{1}
$$
常数只依赖模型。这把[距离权下界](profile.md)中的指数 $7/4$ 降为 $5/3$，与虚角平摊的 $c q^2/R^2$ 相比，在 $1\le |q|\ll R^{1/3}/\sqrt{\log(2R)}$ 有幂或发散因子的改进。

## 远距离振幅迫使自由盒有较大响应

写 $G_\infty$ 为全格自由态点积，$G$ 为无限长自由柱的点积。取
$$
 m=E_1(R),\quad a_x=\langle\psi_1,e^{\mathrm i\omega_x}\psi_0\rangle,
 \qquad a_*=\max_{x\in B_R}a_x,\qquad S=\sum_x a_x^2 .
$$
首向量取非负 Fourier 系数且归一。若 $m>1/(10R)$，(1) 由荷凸性立得。以下令 $m\le1/(10R)$，取 $k=\lfloor1/m\rfloor$ 和
$$
 H=k\,G_\infty(ke_1).
$$
则 $k\ge 4R+1$ 且 $0<H\le C$。对每个 $x$ 取一荷首投影、增边至全格给
$$
 a_x^2 e^{-km}\le G((0,x),(k,x))\le H/k,\qquad
 a_*^2\le C m H .                                                       \tag{2}
$$

记 $Q_r=[-r,r]^3\cap\mathbb Z^3$，$Y_r$ 为以零为中心、半径 $C_0 r$ 的自由立方盒内，从零到 $Q_r$ 中零层各点的点积之和，$C_0$ 为[软截断传递 (2)](transfer.md)中的常数。对每个整数 $1\le r\le 4R+1$，同一个 $k$ 给出
$$
 H\le C Y_r^{3/2}/r,\qquad Y_r\ge c(r H)^{2/3}.                          \tag{3}
$$
此处无需比较相邻自由盒的读数比。若 $H$ 较小，则 (3) 较弱，但 (2) 也会压低首投影。

## 用侧壁深度补偿首达

记 $d(y)=1+\operatorname{dist}_\infty(y,\partial B_R)$，边界为最外一圈，令 $f_y=d(y)^{-2/3}$。有
$$
 \min_i\sum_y f_y G((0,i),(0,y))\ \ge\ c H^{2/3},\qquad
 \sum_y f_y\le C R^{4/3}.                                               \tag{4}
$$
事实上在 $d(i)\ge4 C_0$ 时可用 $r=\lfloor d(i)/(2C_0)\rfloor$ 将 (3) 的盒放入自由柱，以 $d(y)\le2d(i)$ 和增边得到第一式。在其余点取 $y=i$ 一项，用 $H\le C$。第二式用每一深度至多 $C R$ 个点。

由[改换终点的权重估计 (2)](profile.md)和[访问次数 (5)](passage.md)，$S\ge c$，并且
$$
 \begin{aligned}
 c H^{2/3}
 &\le C a_* \Big(\sum_y a_y f_y\Big)
                    (1+S\log(2R))\\
 &\le C R^{10/3} a_*^4 \log(2R)
 \le C R^{10/3}m^2 H^2\log(2R).
 \end{aligned}
$$
故得到带有实际全格轴值的较强估计
$$
 \boxed{\displaystyle m\ge
 \frac{c}{R^{5/3}\sqrt{\log(2R)}}\, H^{-2/3}
 \qquad\text{若 }m\le(10R)^{-1}.}                                      \tag{5}
$$
再用 $H\le C$ 和[整数凸性](../lee/spectrum.md)即得 (1)。这里先在每个固定 $R$ 的柱上取无限长度和一荷首投影，再选 $k$。$q$ 只在最后引入，各常数没有随 $q,R$ 变化。

临界性具体用于全格自由态的红外上界、[两尺度估计](../infrared/scale.md)及其在 (3) 中的应用。一般有序相不具备这些上界。若只计 $R$ 的幂，(5) 对 $H$ 不衰减的情形仍给 $5/3$。达到固定大荷的目标还需要补上尺寸损失并证明电荷共处产生超线性代价。
