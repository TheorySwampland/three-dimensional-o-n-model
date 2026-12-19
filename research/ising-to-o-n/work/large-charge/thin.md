# 每层削弱点数与横向质量的发散增益

取三维最近邻铁磁 XY 模型，$\beta=\beta_\chi$，有限盒取自由边界。$G(x)$ 是全格零场自由态的点积二点函数，$g(k)=G(k e_1)$。指数中加 $h\sum_x\cos\theta_x$，$h>0$，全格磁化为 $M(h)$，横向核为 $K_h(x)=\langle\sin\theta_0\sin\theta_x\rangle_h$，写
$$
 \chi=\chi_T(h)=M(h)/h,\qquad
 m=m_T(h)=\sup\{s\ge0:\sum_x e^{s|x_1|}K_h(x)<\infty\}.
$$

## 结论

有以下条件改进
$$
 \boxed{\quad\sum_{k\ge1}g(k)<\infty
 \quad\Longrightarrow\quad
 \lim_{h\downarrow0}\chi_T(h)m_T(h)=\infty.\quad}                 \tag{1}
$$
[吸收概率界](absorption.md)直接给出的只是正的下极限。这里的假设由任何 $g(k)\le C k^{-1-\epsilon}$、$\epsilon>0$ 推出。若 $\beta_\chi<\beta_m$，则[温度微分估计 (1)](../os/temperature.md)也给出该假设。本文没有假定两个阈值分离。

用到的临界事实是 $M(h)\to0$、$\chi\to\infty$（见[吸收概率界](absorption.md)末节），以及
$$
 Y_R=\sum_{|z|_\infty\le R,\ z\in\mathbb Z^2}G(0,z)
 \ge c\log(1+R)                                                  \tag{2}
$$
（见[自由二点下界 (2)](../infrared/scale.md)）。只在单层上求和对于 (2) 已经足够。

## 远层条件律

假定相反，取 $h_j\downarrow0$，$\chi_jm_j\le A<\infty$，故 $m_j\to0$。以下 $C_A$ 可依赖 $A,\beta$，与盒子、各层和半径无关。定义全格尾函数
$$
 H_j(t)=\chi_j^{-1}\sum_{x_1\ge t}K_{h_j}(x).
$$
由[横向平面谱](../lee/screen.md)，$H_j(t)$ 在 $t\ge0$ 是 $z^t$ 的有限正混合，支撑上端为 $e^{-m_j}$。具体地对平面和的谱测度乘 $\chi_j^{-1}/(1-z)$ 即可，支撑上端由指数矩确定。故 $H_j(t+1)/H_j(t)\uparrow e^{-m_j}$，这里用正矩的对数凸性及其 $t$ 次根极限。

选整数 $b_j\to\infty$ 使 $b_jm_j\to0$。固定 $j$ 后取 $t_j\ge2b_j$ 足够远，使所有 $t\ge t_j-b_j$ 都有 $H_j(t+1)/H_j(t)\ge e^{-2m_j}$。于是对 $|k|\le b_j$，
$$
 H_j(t_j+k)-H_j(t_j+k+1)\le C m_j H_j(t_j).                       \tag{3}
$$

在以原点为心的有限自由盒内，从原点运行[正场吸收过程](absorption.md)。其状态 $(p,i)$ 记录当前点 $i$ 和各点削弱量 $0\le p_x\le1$，初值为 $1$。每步只能削弱出发点并移至邻点，或立即停在原地。记终点为 $Z$。耦合和外场分别为 $\beta p_xp_y$ 和 $h_jp_x$ 的模型有磁化 $m_p$ 和横向核 $K_p$。从任意实际状态出发，终点律为 $h_jp_y K_p(i,y)/m_p(i)$，每一步吸收概率至少 $\delta_j=(1+6\beta\chi_j)^{-1}$，且 $m_p(i)\le M(h_j)$。

先取 $D_j\ge t_j$ 足够大，使首达 $t_j$ 层而首达点在 $[-D_j,D_j]^3$ 之外的概率至多 $H_j(t_j)/8$，这是总步数的几何尾给出的。再取半径大于 $D_j+2b_j$ 的自由盒足够大，使 $t_j-b_j$ 到 $t_j+b_j+1$ 各处 $\Pr(Z_1\ge t)$ 与 $H_j(t)$ 之差均至多 $m_jH_j(t_j)/10$。固定 $j$ 后自由穷竭时的尾收敛同样来自几何尾及核的逐点极限。

记 $E_j$ 为抵达 $t_j$ 层且首达点在 $[-D_j,D_j]^3$ 内，恰好在首达点吸收也算。该事件可以在首达时直接判定，$\Pr(E_j)\ge H_j(t_j)/2$ 对充分大的 $j$ 成立。写 $\mathbb E_j$ 为此条件下的期望，$(p,i)$ 为首达状态。由 (3) 有
$$
 \frac{\Pr(Z_1=t_j+k)}{\Pr(E_j)}\le C m_j,\qquad |k|\le b_j.        \tag{4}
$$

## 两个单层上界

在首达状态，所有 $y_1\ge i_1$ 的点都还未削弱。对 $1\le k\le b_j$ 记 $N_k=\#\{z:z_1=i_1-k,\ p_z<1\}$。每一削弱点至少访问过一次。无条件地，每次访问该层有至少 $\delta_j$ 的概率立即吸收，故全程访问该层的期望次数至多 $\delta_j^{-1}\Pr(Z_1=t_j-k)$。先用此无条件上界再除以事件概率，由 (4) 得
$$
 \mathbb E_j N_k\le C m_j(1+6\beta\chi_j)\le C_A .                \tag{5}
$$
这里无需首达历史的条件过程仍有相同吸收率。

固定正整数 $b,R$，置 $x=i+b e_1$，
$S_R(x)=\{x+(0,z):z\in[-R,R]^2\cap\mathbb Z^2\}$。当 $b,R\le b_j$ 时，首达后的终点落在这个随机贴片上必有 $Z_1=t_j+b$。由终点律、$m_p(i)/h_j\le\chi_j$ 和 (4)，
$$
 \mathbb E_j\sum_{y\in S_R(x)} K_p(i,y)\le C\chi_jm_j\le C_A.
$$
令 $G_p$ 表示同一耦合下零场点积。由[横向比较 (4)](../lee/phase/stop.md)，$G_p(i,y)\le 2 K_p(i,y)+m_p(i)m_p(y)$。因 $M(h_j)^2(2R+1)^2\to0$，
$$
 \limsup_{j\to\infty}\mathbb E_j\sum_{y\in S_R(x)} G_p(i,y)\le C_A. \tag{6}
$$
(6) 的常数独立于每个先固定的 $b,R$。

## 削弱对前方贴片的影响

给定整数 $D>b+R$，先将图限制到 $Q_D(i)=i+[-D,D]^3$，其边界自由。这只会减小零场点积，且对大 $j$ 该盒在原盒内。在小盒内把各边从 $\beta$ 线性插值到 $\beta p_z p_w$。由[能量协方差 (1)](../embedding/energy.md)、[复 Wick 界 (2)](../loop/overlap.md)和 Ginibre 单调性，沿插值有
$$
 0\le \partial_{J_{zw}} G_J(x,y)
 \le \tfrac12\{G(x-z)G(y-w)+G(x-w)G(y-z)\}.                       \tag{7}
$$
右侧全用未削弱的全格零场点积。根据[逐坐标反射比较](../infrared/scale.md)，任意 $w$ 都有 $\sum_{y\in S_R(x)}G(y-w)\le Y_R$。事实上先将时间差压到零，再对两个横向坐标依次将长度 $2R+1$ 的区间移到原点对称处，每次求和都不会降低。

每条变动边至少有一端 $z$ 被削弱，设 $z_1=i_1-k$，$1\le k\le D$。因 $w$ 与 $z$ 相邻，有 $G(x-z),G(x-w)\le g(b+k-1)$。对 (7) 在贴片上求和、沿插值积分，再把每条变动边计到其削弱端点，至多每点六条边，得到
$$
 \sum_{y\in S_R(x)}G_p(x,y)
 \ge \sum_{y\in S_R(x)}G_{Q_D(i)}(x,y)
       -6\beta Y_R\sum_{k=1}^{D}N_k g(b+k-1).                  \tag{8}
$$
右侧第一项是未削弱的小盒读数，平移后为确定量。先对 (8) 取条件期望，固定 $D,b,R$ 送 $j\to\infty$，用 (5)；再送 $D\to\infty$，得
$$
 \liminf_{j\to\infty}\mathbb E_j\sum_{y\in S_R(x)}G_p(x,y)
 \ge Y_R\left[1-C_A\sum_{n\ge b}g(n)\right].
$$
由轴向可和性可一次固定 $b$ 使方括号至少 $1/2$。连接 $i$ 到 $x$ 的 $b$ 条轴向边均未削弱，故[有限荷局部换位 (3)](../embedding/energy.md)逐步给出 $G_p(x,y)\le C(\beta)^b G_p(i,y)$。由 (6) 有 $Y_R\le 2C(\beta)^b C_A$ 对所有固定 $R$ 成立。最后送 $R\to\infty$ 与 (2) 矛盾，证毕。

(1) 仍未给出达到 $m_T\gtrsim(hM)^{1/3}$ 所需的增益速度。仅由 $g(k)\lesssim1/k$ 也不能使 (8) 中的尾和任意小。
