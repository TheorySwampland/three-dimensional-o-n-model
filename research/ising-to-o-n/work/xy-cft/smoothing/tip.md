# 中间加场后贯穿路径的全部前段

**条件归约，研究推导待复核。** 在[中间正场检验](../wall.md)中假设[标准柱曲率](../../os/vector/twist.md)有界，写 $a_s^2=X_s/s^3$，$X_s$ 为[全格自由磁化率](scale.md)在半径 $s$ 处的部分和。用 $h_s=1/(s^3 a_s)$。取
$$
      u\text{ 支于 }Q_R,\qquad v\text{ 支于 } Q_{8R-1}^c,\qquad
      w=h_s\mathbf1_{Q_{6R}\setminus Q_{2R}},\qquad H=u+v+w .
$$
$u,v$ 非负，均可在最后取硬钉扎。先在足够大的有限自由盒工作，允许削弱普通边。$X=\cos\theta,\ Y=\sin\theta$，$K_H$ 为横向核。记
$$
      \mu=\mu_{uv,H},\qquad \mu(1)=T=u^{\mathsf T}K_Hv .
$$
这是从 $u$ 到 $v$ 的[实色路径](../arm/vacuum.md)及其全部振幅标记的未归一测度。在路径位置 $i_n$ 到达时、读取新标记以前，用 $p_n$ 表已经产生的振幅。用 $p_*$ 表走完且读过终点后的振幅。记 $G_p$ 为余图零场**单分量**二点，$K_{p,H}$ 为余图的带场横向二点，$m_{p,H}$ 为余图磁化，均将振幅计入读数、边及场。特别是 $K_{p,H} H=m_{p,H}$。

下面的所有结论也可将路径倒读，沿倒读次序重新抽取标记。不要求两套逐步标记相同。与[首达正场的局域探针](../../large-charge/patchprobe.md)相比，这里只用有界长宽比的硬端，检验的是一条硬贯穿在每一带内**全部访问的最大值**。还可在路径选定以后读取任意多个同时成立的局部估计。

## 一段可使用的场和后续终点

取 $w'\le w$，令 $a=H-w'$，对任何余振幅 $p$ 记
$$
 \begin{aligned}
      L(p)&=\log \frac{Z_1(H)Z_p(a)}{Z_1(a)Z_p(H)},\\
      \varepsilon_n&=
               \frac{(K_{p_n,H}w')_{i_n}}{m_{p_n,H}(i_n)},\qquad
      b=(u^{\mathsf T}K_H w').
 \end{aligned}
$$
路径实际到达处的分母为正。$L(p)\ge0$ 且随各振幅减小而增大，由 Ginibre 沿补场积分。则
$$
 \boxed{\begin{aligned}
     \int (e^{L(p_*)}-1)\,d\mu
         &=u^{\mathsf T}(K_a-K_H)v\le b,\\
     \mu\{\max_n\varepsilon_n>\lambda\}
         &\le b/\lambda \qquad(0<\lambda\le1).
 \end{aligned}}                                                     \tag{1}
$$
首行等式为逐路配分比。上界用两标签 $u$ 和 $v+w-w'$，向后者补 $w'$ 时[角曲率只升](../../lee/phase/rayleigh.md)，原先从 $u$ 到 $w-w'$ 的项却只降。注意补场前后比较的是整个曲率，未对三标签读数使用增边单调性。

第二行将 $\mu$ 扩大到从 $u$ 至所有场腿的正测度，起点 $i$ 的质量为 $u_i m_{1,H}(i)$，按[保留削弱历史的吸收过程](../../large-charge/absorption.md#保留削弱历史的概率转移)行进，把 $H$ 逐点拆成带标签的场腿。该证明中的常场只须改为当前位置与终点的相应剂量，逐步恒等式及所有前段的质量分解不变。每次到达时，终点标签属于 $w'$ 的条件概率恰为 $\varepsilon_n$。在首次超过 $\lambda$ 时停住，所涉前段的质量至多 $b/\lambda$，只留终点 $v$ 即得结论。这个界不付起始总质量 $u^{\mathsf T}m_{1,H}$，它可以在硬极限中发散。

特别地，取任何有限组 $w_j\ge0,\ \sum_j w_j\le w$，各自作为 $w'$，在 (1) 的左侧求和，得到
$$
 \boxed{\qquad
  \sum_j\int(e^{L_j(p_*)}-1)\,d\mu
      +\lambda\sum_j\mu\{\max_n\varepsilon_{j,n}>\lambda\}\le C .
       \qquad}                                                     \tag{2}
$$
只需 $u^{\mathsf T}K_H w\le T(u,w)\le C$，用两组有固定相对间隙的场端及柱曲率。另有 $T\le C$。反向读用 $v^{\mathsf T}K_H w$，有同一上界。

## 厚环内的任意小表

取 $s\le l\le R/100$，以中心半径 $d_j\in[3R,5R]$、间隔 $5l$ 取 $N\asymp R/l$ 个环
$$
       S_j=\{x:||x|_\infty-d_j|\le 2l\},\qquad
       D_j=\{x:||x|_\infty-d_j|\le l\}.
$$
用 $w_j=h_s\mathbf1_{S_j}$。对一份余振幅 $p$ 及一枚根 $i$，置
$$
   B_j(p,i)=\sup_{\substack{E\subset D_j\\ |E|\le A s^3}}
              \frac{h_s\sum_{y\in E}G_p(i,y)}{m_{p,H}(i)},\qquad
   V_j(p)=\sup_{\substack{E\subset D_j\\ |E|\le A s^3}}
              h_s^2\sum_{x,y\in E}(G_1-G_p)(x,y).
$$
$A\ge1$ 固定。令 $d>1/2$ 为[小接线指数](pin.md)，必要时减小使 $d<1$。有
$$
 \boxed{\begin{aligned}
     \sum_j\mu\left\{\max_{n} B_j(p_n,i_n)>
                  C_A\big(\lambda+(s/l)^d\big)\right\}
                        &\le C/\lambda,\\
     \sum_j\int\Big(V_j(p_*)-C_A(s/l)^{2d}\Big)_+\,d\mu
                        &\le C_A .
 \end{aligned}}                                                     \tag{3}
$$
左侧的 $\sup$、$\max$ 都在积分以前，$E$ 没有直径要求。$V_j(p_*)$ 可同时放大所有前段的 $V_j(p_n)$。

给出两个误差项的计算。固定 $j$，撤去 $S_j$ 中全部场后记余场为 $a$。对 $y\in D_j$，
$$
       m_{p,a}(y)\le W_{\lfloor l/2\rfloor}
                   \le C a_s(s/l)^d,\qquad
       m_{p,H}(y)\le C a_s .                                      \tag{4}
$$
首个上界用全正边界及[两尺度严格上界](scale.md)，后者用[自然剂量内点磁化](bias.md#计数触及小盒的开路)。对任何根 $i=i_n$ 和当前 $p=p_n$，
$$
      0\le m_{p,H}(i)-m_{p,a}(i)
               \le (K_{p,H}w_j)_i=m_{p,H}(i)\varepsilon_{j,n}
$$
由磁化和横向响应的相反单调性及 Ward 给出。令 $U=h_s\sum_{y\in E}p_y X_y$。沿 $a$ 补上 $E$ 上原场时，$\langle e^U\rangle_{p,a}\le e^{C A}$，由 (4) 直接积分。按[逐个系数正性](../../large-charge/patchprobe.md#逐个系数的正性)，
$$
   h_s\sum_{y\in E}\operatorname{Cov}_{p,a}(p_i X_i,p_y X_y)
              \le \operatorname{Cov}_{p,a}(p_i X_i,e^U)
              \le e^{C A}m_{p,H}(i)\varepsilon_{j,n}.
$$
增场后点积不减，同号二荷非负，故 $G_p(i,y)\le E_{p,a}[p_i X_i p_y X_y]$。乘积项用 (4)，得 $B_j(p_n,i_n)\le C_A(\varepsilon_{j,n}+(s/l)^d)$。用 (2) 即得 (3) 首行。

对 $E$ 中两枚格点，未削弱和削弱两图在 $a$ 场下的各复荷矩之差非负。在 $\langle e^U\rangle_{1,a}-\langle e^U\rangle_{p,a}$ 中只留二次、异号项，得到
$$
  \frac{h_s^2}4\sum_{x,y\in E}
      \Big(\langle s_x\cdot s_y\rangle_{1,a}
              -\langle p_xs_x\cdot p_y s_y\rangle_{p,a}\Big)
                     \le e^{CA}(1-e^{-L_j(p)}) .
$$
这里部分补场的对数配分损失至多为全部补场的损失。用未削弱点积在 $a$ 场下至少为 $2G_1$、削弱点积至多为 $2G_p+m_{p,a}m_{p,a}^{\mathsf T}$，得 (3) 次行。后一不等式见[纵向与横向核](../arm/vacuum.md#记号与抽路)。与[零场列表比较 (3)](../../large-charge/cavitymoment.md#从撤场图回到零场)合用还可把 $V_j$ 换成全部中性荷列表的差，权重为 $U$ 的指数展开，仍只损失 $C_A(s/l)^{2d}$。

## 一个足够的根比较

每道 $D_j$ 的中间半径在硬贯穿上都被首次达到。到达时该层和前方完整未削弱。现固定小常数 $c>0$。若对至少固定正比例的 $j$，在至少 $c$ 比例的归一化贯穿上，存在任意一次访问 $i_n$ 和一只邻近体窗 $E\subset D_j$，$|E|\le A s^3$，使
$$
         \frac1{s^3}\sum_{y\in E}G_{p_n}(i_n,y)
                           \ge c a_s\,m_{p_n,H}(i_n),                \tag{5}
$$
则取 $l/s$ 为足够大的固定常数，$\lambda>0$ 足够小，由 (3) 第一行有 $T\lesssim_{c,A} s/R$。更准确地，(5) 需在这些选定的环和比例上成立。也可把 (5) 的要求限于 $V_j(p_n)$ 小于一个给定正常数的情形，因第二行把其余情况的总质量控制为常数。该论证允许从两端各读一次后择优。尚未证明 (5)。

反过来，若 $\mu(1)$ 有正下界而 $n_0=R/s\to\infty$，任取 $0<\nu<d/(1+d)$，可选 $l/s\asymp n_0^{1/(1+d)}$ 并取 $\lambda=n_0^{-\nu}$。在等概取环、按 $\mu$ 归一取贯穿的联合律中，除去趋零的质量，所有前段均有 $B_j(p_n,i_n)\le C_A n_0^{-\nu}$，且 $V_j(p_*)\le C_A n_0^{-\nu}$。这使任意一次到达的根对整个环中至多 $A s^3$ 点的自由磁响应都极小，同时该路径几乎保留同一批点的全体积方差。只用体积方差保留，不能直接在被选中的根上排除这样的退化。

若另加[非零全格距](../normalization.md)，$a_s$ 与轴向点积平方根同阶且正则变化指数为 $-\Delta$。固定 $n_0$ 先送 $R$ 趋于无穷，$s=\lfloor R/n_0\rfloor$，则 $h_s/h_R\to n_0^{3-\Delta}$。将剂量换成仅依赖 $n_0$ 的倍数只须保持在固定正倍内，(1)–(5) 的常数相应调整。因此这正可用于[中间正场检验 (2)](../wall.md#只在中间加正场的三荷检验)，不交换两个极限。
