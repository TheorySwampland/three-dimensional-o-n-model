# 近邻能量的临界单位与只向较低逆温作有限窗展开

**研究推导，待复核。** 三维零场自由 XY，取[真二荷升温窗](warm.md)。本页不要求柱界。记 $E_e=\cos\nabla_e\theta$，$\bar E_B=\langle E_e\rangle_B$ 是齐次逆温 $B$ 的单键均值，$h_R=\sqrt{Y_R/R^3}$，$\Gamma_R=R^3 h_R$，$b_R=\sqrt{K(Re_1)}$。盒中心可任意平移。正向边 $e$ 的中点记为 $m_e$。

## 单键的全半径估计

任意整数 $R\ge2$，$\beta_\chi/2\le B\le\beta_\chi$。若 $0\le J_e\le B$，以被测边 $e_0$ 为中心的 $Q_{MR}$ 内部有 $B-J_e\le\tau$，$M\ge4$，则
$$
       \boxed{\quad
       0\le\bar E_B-\langle E_{e_0}\rangle_J
           \le C h_R(M^{-1}+\tau M\Gamma_R).
              \quad}                                                \tag{1}
$$
若全格满足耦合差，任一 $0\le\tau\Gamma_R\le1$ 得右端 $C h_R\sqrt{\tau\Gamma_R}$。对 $L<\infty$ 及 $\tau\Gamma_R\le L$ 则有 $C_L h_R$。前一估计还可在两图的**单个普通桥**上读全变差，桥的两端取被测边两点。

事实上取 $x,y$ 为 $e_0$ 两端。使用[逐轨迹损失](../thermal/window.md#多端路径上的删减)。走出盒须触及某坐标镜面，在对称自由图上由[二阶球谐触面界 (4)](../../../ising-to-o-n/work/continuity/real-wick.md#反射图和二阶球谐)，以 $\vartheta$ 记该面反射，触面质量至多
$$
       \big\langle z_x z_y \bar z_{\vartheta x}
                            \bar z_{\vartheta y}\big\rangle_B^{1/2}
                         \lesssim b_{\lfloor MR\rfloor}.
$$
最后一步先增边到临界，再用[局部移荷 (3)](../../../ising-to-o-n/work/embedding/energy.md#有界电荷的局部换位)把两对近邻各自移至一处，最后用轴值比较。留盒步数的积分由[一访与次数 (6)](../../../ising-to-o-n/work/large-charge/twotrail.md#单点次数与访问概率)及同一局部移荷至多
$$
       C\sum_{w\in Q_{MR}}
                     \langle z_xz_y\bar z_w^2\rangle_{\beta_\chi}
                            \lesssim Y_{\lceil MR\rceil}.
$$
每步损失至多 $C\tau$，用[远半径估计 (4)](warm.md#六面与步数)即得 (1)。这一步将短桥的出盒价格保留为 $h_R/M$。

## 齐次能量与体压强

在[共同复返列](quadrupole.md#同时读两种增长与返回)写 $B_R(t)=\beta_\chi-t/\Gamma_R$，$p(B)$ 为每站对数配分的热力学极限。记
$$
 \begin{aligned}
   a_R(t)&=3(\bar E_{\beta_\chi}-\bar E_{B_R(t)})/h_R ,\\
   P_R(t)&=R^3\{p(B_R(t))-p(\beta_\chi)
                         +3t\bar E_{\beta_\chi}/\Gamma_R\}.
 \end{aligned}
$$
与磁盒平均 $X_R/R^3$ 区分，本页仅以带参数的 $a_R(t)$ 表示热响应。齐次温度的能量密度给 $P_R(t)=\int_0^t a_R(s)\,ds$。可先对大自由盒取每站导数，固定格距下，距边界趋于无穷的键均值由自由小盒和全格 Ginibre 夹逼，沿温度用有界收敛。因此 (1) 给
$$
    |a_R(t)-a_R(s)|\le C |t-s|^{1/2}\qquad(|t-s|\le1).
$$
在全正半轴可再取共同列，$a_R\to a,\ P_R\to P$ 于紧段分别一致及 $C^1$ 收敛，$P'=a$ 连续不减，$a(0)=0$。

在复返选表时把 $a_R(t)$ 的正有理坐标一并保留即可，所有足够大的下标上值在给定 $t$ 一致有界。于是有以下二分。

* $P=a=0$。
* 每个 $t>0$ 都有 $a(t),P(t)>0$，且在 $t\downarrow0$ 和 $t\to\infty$ 两端同时有
  $$
           a(t)=t^{y/(3-y)+o(1)},\qquad
           P(t)=t^{3/(3-y)+o(1)}.                                  \tag{2}
  $$

令 $r=2^j$，$I_j=1$，$D_j=\lim_R\Gamma_{rR}/\Gamma_R$。按定义有 $a(t)=D_j r^{-3} a^{(j)}(tD_j)$，上标指平移后的表。用 $tD_j\le1$ 的最后标志及上述共同上界即得上幂。若某个有理剂量读数有正下界，由[带门槛的复返](onset.md#在平移表中保留温度)，这个事件在两方向均有正频率，用 $tD_j$ 超过该有理剂量的第一处满足门槛的标志得到下幂。再用 $ta(t/2)/2\le P(t)\le t a(t)$。这用到 $1<q<y<3/2$，特别 $3/(3-y)<2$。

## 温度标量与有限剂量

在 $B_R(t_R)$ 下取 $t_R\to t\ge0$。令
$$
     D_R(f)=\Gamma_R^{-1}\sum_e f(m_e/R)(E_e-\bar E_{B_R(t_R)}).
$$
取[联合局域标量](replica.md)中的任一联合律和矩聚点，记温度分量为 $D$。对固定紧盒有界非负实 $f$，下式可从连续测试扩至格胞权弱星收敛的表，三方向不同时取算术平均。对每个固定 $u\ge0$，
$$
     \boxed{\quad
         0\le\log\mathbb E\,e^{-uD(f)}
               \le C_f \int_0^u [a(t+C_f v)-a(t)]\,dv .
            \quad}                                                   \tag{3}
$$
对 $0\le u\le t/C_f$，改成 $\log\mathbb E\,e^{uD(f)}$ 时右边把方括号换成 $a(t)-a(t-C_f v)$。特别任一正剂量处，能量场的局部矩母函数有双向正半径且自身的律由矩决定。在临界点也有整个负半轴的实指数矩。任一非零的 $D$ 都非高斯，因为 (3) 在大 $u$ 至多为 $u^{3/(3-y)+o(1)}=o(u^2)$，而某个非负窗有严格正方差。

为证，在原格从给定的齐次温度只按 $-v f/\Gamma_R$ 修改。对数矩母函数的导数是权 $f_e/\Gamma_R$ 乘单键期望的下降之和。用 Ginibre 把每项压在整格同剂量最大幅度的变化下，即得 (3)。向反方向也一样，直至碰到临界。严格内区可用稍大参数取一致可积。恰到临界则先取严格内区，再用导数上界及 Jensen 过到边界，具体对非负尾单调收敛，对另一侧支配收敛。若 $t_R$ 变动，端点的格点剂量也应相应取到 $t_R/C_f$ 以内。

说明弱星使用。先对紧支有界表 $f_R$ 弱星趋零，任一齐次 $B_R\le\beta_\chi$，由[能量协方差 (5)](../../../ising-to-o-n/work/embedding/energy.md#对邻边的结论)，格胞核除以 $h_R^2$ 后有 $C(1+|x-y|^{-2\sigma})$ 的局部可积支配，坐标和面对角空带给分离紧性，如[温度窗的弱星证明](count.md#温度窗的弱星极限)。因此 $D_R(f_R)\to0$ 于 $L^2$，此步不用柱。三方向之差用[无迹键模板的协方差](../../../ising-to-o-n/work/xy-cft/channel/axis.md#一条切向差足以可和)，其 (3)–(4) 证明仅用同温镜面对称及 $K_B\le K$ 的一致上界，故变温仍为 $O(R^3/\Gamma_R^2)$ 的方差。结合固定阶高矩即得关于三向平均的结论。若 $D$ 非零，轴向反射正谱使其分离二点在每个距离严格正，因为由 (1) 所需的同一可积上盖，没有只在原点的方差。

## 体压强分支的一个判据

若某个正剂量 $t$ 有 $D=0$，则 $a(s)=0$ 于 $0\le s\le t$。事实上取固定 $M\ge4$，在 $Q_{MR}$ 内部把本温度恢复到临界，盒外保留较热的原温度。此图按 (1) 与临界比较，内区 $Q_R$ 每键的差至多 $C h_R/M$。另一方面，此次紧支变化在按 $h_R$ 归一的内区均值上是 $o(1)$。说明为何碰到正向剂量的上端也成立。令 $W$ 为按 $\Gamma_R$ 归一的 $Q_{MR}$ 内部中心化能量和，$V$ 为 $Q_R$ 的同一量。$D=0$ 给 $\mathbb E V^2\to0$。在任意严格小于 $t$ 的恢复幅度，(3) 与 Hölder 给倾斜后 $\mathbb E V\to0$。直至 $t_R$ 的导数是两者的协方差，由[固定模板的二荷支配](../../../ising-to-o-n/work/xy-cft/channel/double.md)或[局部协方差](../../../ising-to-o-n/work/xy-cft/channel/quadrupole.md)在全部删弱图上一致有界，常数可依赖 $M$。先固定 $M$ 再把恢复幅度推至端点，就有 $a(t)\le C/M$，再送 $M$。单调性即得结论。按上述选表，因而只有 $P\equiv0$ 或每个正剂量的 $D$ 都非零两种可能。

反之 $P\equiv0$ 使 (3) 右边恒零，所有剂量上 $D=0$。特别在 (2) 正分支，$D$ 的方差在每个正剂量严格正并有严格次二次的负向增压。这里仍允许正分支在**临界本身**的温度标量消失。
