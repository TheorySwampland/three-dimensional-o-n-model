# 首达层的定量移点与质量增益

采用[首达后的削弱点数](../large-charge/thin.md)的三维最近邻模型，固定 $\beta=\beta_\chi$。令 $G$ 为全格零场自由态点积，$g(s)=G(se_1)$，$Y_R=\sum_{z\in[-R,R]^2}G(0,z)$，$X_R=\sum_{x\in Q_R}G(x)$。正齐次场 $h>0$ 下记
$$
 M=M(h),\qquad \chi=M/h,\qquad m=m_T(h),\qquad A=\chi m .
$$
下文 $h$ 足够小，故 $m,M\to0$、$\chi\to\infty$，且[吸收下界](../large-charge/absorption.md)给 $A\ge c>0$。

## 有限半径比较

取正整数 $D,b,R$ 满足 $mD\le1/4$，$2(b+R+1)\le D$。有只依赖临界模型的 $c,C>0$ 使
$$
 \boxed{\quad
 b^2(A+M^2 R^2)
 \ \ge\ c Y_R
  \left(1-C A\sum_{k=b}^{b+D}g(k)\right)
  -C R^2 D^2 g(\lfloor D/3\rfloor)^2 .
 \quad}                                                               \tag{1}
$$
与所引削弱点数论证相比，这里让 $b,D,R$ 同时变化。移到第 $b$ 层的损失为 $b^2$，不需逐键支付指数损失。

**首达条件律。** 在[吸收过程](../large-charge/absorption.md)中，从原点走到充分远的正时间层 $t$。记 $i$ 为首达点、$p$ 为此刻的径向削弱参数。可以在足够大的有限自由盒中条件于首达且首达点周围 $Q_D(i)$ 在盒内，选取该条件事件使以下结论成立。令 $N_k$ 为时间层 $t-k$ 在首达前被削弱的格点数，令 $G_p$ 是当前弱化图上的零场点积。写 $\mathbb E_*$ 为条件期望。对每个 $1\le k\le D$ 及任一固定横向偏移 $y_0$，有
$$
 \mathbb E_* N_k\le C A,\qquad
 \mathbb E_*\sum_{y\in S_R(x)}G_p(i,y)\le C(A+M^2R^2),
 \qquad x=i+(b,y_0),                                                    \tag{2}
$$
其中 $S_R(x)=x+\{0\}\times[-R,R]^2$，只需 $|y_0|_\infty\le b$。

具体地，[远层条件律](../large-charge/thin.md#远层条件律)中用的轴尾 $H(s)=\chi^{-1}\sum_{x_1\ge s}K_h(x)$ 满足 $H(s+1)/H(s)\uparrow e^{-m}$。对每个固定 $h,D$ 先取 $t$ 足够远使对 $|k|\le D$ 有
$$
 H(t+k)-H(t+k+1)\le C m H(t).
$$
这里使用 $mD\le1/4$。再用吸收步数的几何尾，把首达位置限在固定大盒，损失至多 $H(t)/8$，并使全盒足够大，保证首达点的 $D$ 邻域完整。取全盒更大，使上面各尾的误差至多 $mH(t)/10$。这给出概率至少 $H(t)/2$ 的条件事件，其下终点落在任一指定的这些层的概率至多 $C m$。每次访问立即停止的概率至少 $(1+6\beta\chi)^{-1}$，先以无条件终点概率控制层访问次数再除以条件事件概率，即得 (2) 首式。另一式由首达后的终点律 $h p_y K_p(i,y)/m_p(i)$、$m_p(i)\le M$ 及 $G_p(i,y)\le 2K_p(i,y)+M^2$。所用贴片属于完整前方，$p_y=1$，其所在时间层固定为 $t+b$。

**不用长链移点。** 在半径 $b$ 的自由立方体，临界[首次越界判据](../infrared/scale.md#首次越界与临界下界)给
$$
 1\le \frac{\beta_\chi}{2}
 \sum_{u\in Q_b,v\notin Q_b,\ u\sim v}G_{Q_b}(0,u).
$$
因六面对称，在第一坐标为 $-b$ 的面上存在一点 $(-b,-y_0)$ 与中心的点积至少为 $c/b^2$。选这个固定偏移 $y_0$，令 $x=i+(b,y_0)$。此时 $Q_b(x)$ 全部在首达点前方，包含 $i$ 且没有任何削弱。增边和[零荷三角乘积](../infrared/charged.md)给出
$$
 G_p(i,y)\ge G_p(i,x)G_p(x,y)\ge c b^{-2}G_p(x,y).                         \tag{3}
$$

**局部损失。** 把原图压到 $Q_D(i)$，用[能量协方差](../embedding/energy.md)的逐边上界
$$
 0\le\partial_{J_{uv}}G_J(x,y)
 \le\tfrac12\{G(x-u)G(y-v)+G(x-v)G(y-u)\}
$$
比较削弱前后。在贴片上求和，$G(y-v)$ 的和至多 $Y_R$，因可将时间位移压到零、再将两横向区间平移到中心。第 $k$ 个后方层里的削弱点最多需要改六条边，另一因子由 $g(b+k-1)$ 控制。因此
$$
 \mathbb E_*\sum_{y\in S_R(x)}G_p(x,y)
 \ge\sum_{y\in S_R(x)}G_{Q_D(i)}(x,y)
       - C A Y_R\sum_{k=b}^{b+D}g(k).
$$
未削弱自由盒还可直接与全格比较，只需删除穿过 $Q_D(i)$ 边界的 $O(D^2)$ 条边。两点都在半径 $D/2$ 内，同一逐边界给出
$$
 0\le G(x-y)-G_{Q_D(i)}(x,y)\le C D^2 g(\lfloor D/3\rfloor)^2 .
$$
先在大盒删边再穷竭即可。合并 (2)、(3) 得 (1)。

## 有轴向幂次增益的情形

若对某个 $0<\eta<1$ 有 $g(k)\le C(1+k)^{-1-\eta}$，置
$$
 r=\left\lfloor c_0\min\{M^{-1},m^{-\eta}\}\right\rfloor,\qquad
 \gamma=\frac{\eta}{2+\eta}.
$$
则当 $h\downarrow0$，
$$
 \boxed{\quad
 \chi_T(h)m_T(h)\gtrsim Y_r^\gamma
 \gtrsim [\log(2+r)]^\gamma .
 \quad}                                                               \tag{4}
$$
取 $D=\lfloor 1/(4m)\rfloor$，$R=r$，$b=\lceil C_0 A^{1/\eta}\rceil$，令 $C_0$ 够大，确保 (1) 中括号至少为 $1/2$。若 $b>D/4$，已有 $A\gtrsim D^\eta$，由 $Y_r\lesssim r$ 得 (4)。否则 $r=o(D)$，所以 (1) 可用。此时 $M^2r^2$ 及末项都有常数上界，$Y_r\gtrsim\log(2+r)$ 来自 $G(x)\gtrsim (1+|x|)^{-2}$。由 $A\gtrsim1$，得 $A^{1+2/\eta}\gtrsim Y_r$。

若同时 $X_R\gtrsim R^{1+\delta}$ 对全部大半径成立，$\delta>0$，则 $Y_r\gtrsim X_r/r$ 给
$$
 \chi_T(h)m_T(h)
 \gtrsim \min\{M(h)^{-1},m_T(h)^{-\eta}\}^{\delta\gamma}.                 \tag{5}
$$
例如采用[正场二阶矩体积有界](volume.md)这一额外输入，会给 $\delta=1/2$、$M(h)\lesssim h^{1/5}$。又由[临界质量上界](series.md#化学势压强与横向质量)，$m_T(h)\lesssim h^{2/5}\log^{2/3}(1/h)$。因此在该额外输入和上述轴向增益下，$m_T/\chi_T^{-1}$ 至少按某个固定正幂的 $1/h$ 增长。这里没有取消对 $\eta$ 的假设，幂次也不足以直接推出所需的 $m_T(h)\gtrsim(hM(h))^{1/3}$。
