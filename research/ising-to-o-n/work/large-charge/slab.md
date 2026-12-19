# 单一温度的平板刚度与中性剩余力

取三维最近邻铁磁 XY 模型，固定 $0<\beta<\infty$。采用[平板记号](force.md)。横截面 $B_R=[-4R,4R]^2\cap\mathbb Z^2$ 有 $M$ 个点，侧壁自由。轴向从 $0$ 到 $n$，端层的层内边权各计一半。记 $Z_n(\varphi)=K^n(\mathbf0,\boldsymbol\varphi)$，$t_n=-(\log Z_n)''(0)$，先固定长度再取横向极限，写
$$
 s_n=\lim_{R\to\infty}\frac{t_n}{M},\qquad a_n=n s_n.
$$
沿用[中性力](force.md)中的
$$
 d_n=\lim_{R\to\infty}M^{-1}\log
 \frac{Z_n(0)}{\lambda_0^n\psi_0(\mathbf0)^2},\qquad
 \Pi_n=d_n-d_{n+1},\qquad
 d_n=\sum_{j\ge n}\Pi_j\le 2\log(2)s_n.
$$
其中 $\lambda_0,\psi_0$ 是正传递核的最大特征值与正单位首向量，$\Pi_n$ 非负递减。这些量的存在及上述比较只用有限耦合、平铺、谱矩和角零点界，不要求亚临界性。长度一也可以直接定义 $s_1=\beta$。记 $g_\beta$ 为[纯虚偏移增压](../lee/potential.md)。

## 结论

有如下三个刚度读数的恒等式，
$$
 \boxed{\displaystyle
 \rho:=\lim_{n\to\infty}a_n=\inf_{n\ge1}a_n
 =\lim_{\mu\to0}\frac{2g_\beta(\mu)}{\mu^2}
 =\lim_{h\downarrow0}\frac{h^2}{2}
       \sum_x x_1^2\langle\sin\theta_0\sin\theta_x\rangle_{\beta,h}.}        \tag{1}
$$
最后一项取全格齐次纵场自由穷竭，由[正场刚度与增压](../continuity/pressure.md)给出。特别地，在**一个固定温度**上有等价性
$$
 \boxed{\displaystyle
 \sup_R\mathcal T_R<\infty
 \quad\Longleftrightarrow\quad
 \rho=0\quad\text{且}\quad\sup_{n\ge2}n^3\Pi_n<\infty .}                  \tag{2}
$$
右侧的 $\rho=0$ 也可仅换成 $\liminf_R\mathcal T_R/R=0$。前一[温区判据](force.md)在亚临界开区间上一致要求中性力界，这里在 $\beta_\chi$ 本身只须该界与一个次线性子列。尚未证明临界点满足这两项。

以下给出更定量的含义。仅假定 $Y=\sup_{n\ge2}n^3\Pi_n<\infty$，对所有 $n\ge2$ 及 $0<|\mu|\le1/4$ 有
$$
 \begin{aligned}
 0&\le a_n-\rho\le C\frac{\log^5(2n)}n,\\
 0&\le g_\beta(\mu)-\tfrac12\rho\mu^2
       \le C|\mu|^3\log^5(2/|\mu|).                                      \tag{3}
 \end{aligned}
$$
二进长度时第一式的五次方可改为四次方。若 $\rho=0$，两行均可去掉全部对数。若 $\rho>0$，则 $\mathcal T_R\asymp_{\beta,\rho} R$。式 (3) 中 $C$ 只依赖 $\beta,Y$。

## 固定中间层与极限

在长度 $n+m$ 的柱体的第 $n$ 层，给各点添加同一强度的场，场角为 $b\varphi$，$b\in\mathbb R$。由[相位 Rayleigh 单调性](../lee/phase/rayleigh.md)，曲率不减。场趋于无穷后，中间层锁定，故
$$
 t_{n+m}\le b^2 t_n+(1-b)^2 t_m.
$$
固定有限截面时，先将新增场的 von Mises 权归一化，再换元消去场角，原边因子及其前两阶导数一致有界，故可在取极限后微分。优化 $b$ 即得 $1/t_{n+m}\ge1/t_n+1/t_m$。独立时间链给 $s_n>0$，均摊角差给 $a_n\le\beta$。取横向极限，$1/s_n$ 超可加，故 $n s_n$ 趋于其下确界。这也可直接写 $n=km+r$ 后用 $1/s_n\ge k/s_m$，固定 $m$ 令 $n$ 趋于无穷。

设
$$
 F_n(A)=\lim_{R\to\infty}\frac1M
          \log\frac{Z_n(-\mathrm i A)}{Z_n(0)},\qquad A\in\mathbb R .
$$
这是固定端的整数流矩母函数按面积取对数。对每个实 $A$，极限等于各自由截面读数的上确界。可用平铺、[纯虚增压随耦合单调](../lee/potential.md)和剩余区域的非负增压证明，且由[相对角乘积](../lee/phase/angle.md)知有统一上界。固定角外腿可等价视为接到同一零角标签的边，偏移放在右端的边上。

取极限前，按[整数电流的超二次界](../continuity/cumulant.md)，对数矩母函数至少为 $A^2 t_n/2$。直接的证明是两独立流的和与差在给定编号边重数后同分布且独立，把两者上的相同实指数相乘，再用条件均值的平方的期望大于等于无条件均值的平方，得到 $\log M_n(2A)\ge4\log M_n(A)$，此处 $M_n(A)=Z_n(-\mathrm i A)/Z_n(0)$。反复对半趋零即得。上界由相对角乘积逐因子取 $\log(1+x)\le x$。因此
$$
 \tfrac12s_n A^2\le F_n(A)\le s_n(\cosh A-1).                              \tag{4}
$$

在实参数的纯虚偏移 $A,B$ 下亦可向中间层加场并用纯虚单调性，得到
$$
 F_{n+m}(A+B)\le F_n(A)+F_m(B).                                         \tag{5}
$$
为避免对复场作集中极限，可先把 $A,B$ 分别放到两段内部的时间键上，再加实场锁住中间层。各段的纯虚偏移和决定相应的端角偏移，因整数流在相邻时间割上净量相同。有限图中被积分的其余因子有界，归一化场集中于零，正的分母不消失。

[传递谱与体压强比较](proof.md)的荷求和及[中性力 (4)](force.md)给
$$
 F_n(A)\le d_k-d_n+(n-k)g_\beta(A/(n-k)),\qquad
 g_\beta(\mu)\le F_n(n\mu)/n,\quad 2\le k<n.                              \tag{6}
$$
第二式可直接在[化学势压强 (4)](../lee/potential.md)中保留整个虚角对数，端角平均损失除以面积趋零。第一式逐荷使用 $b_q(n)\le\lambda_q^{n-k}b_q(k)$ 即得。

令 $\rho_0=\lim_n a_n$。由 (4)、(6) 对每个固定 $n$ 先送 $\mu\to0$，得到 $\limsup 2g_\beta(\mu)/\mu^2\le \rho_0$。反向取 $0<\epsilon<1$，固定 $A>0$，$k=\lfloor\epsilon n\rfloor$。由 (4)、(6) 及 $d_k\le 2\beta\log(2)/k$ 有
$$
 a_n\le \frac{4\beta\log(2)n}{k A^2}
       +\frac n{n-k}\,
         \frac{2g_\beta(A/(n-k))}{(A/(n-k))^2}.
$$
随 $n$ 增大，$n-k$ 经过全部充分大的整数。$g_\beta$ 在非负轴不减，且相邻两个取样点之比趋一，故该列商的下极限即全下极限。先令 $n\to\infty$，再令 $A\to\infty$，最后令 $\epsilon\downarrow0$，得全下极限不小于 $\rho_0$。这证明 (1)。全体整数流超二次界也适用于周期柱，故 $g_\beta(2\mu)\ge4g_\beta(\mu)$，迭代并用 (1) 得 $2g_\beta(\mu)\ge\rho\mu^2$。

## 二进比较中的常数项

从此假定 $Y<\infty$，因而 $d_n\le C Y/n^2$。定义在零点按连续性延拓的偶函数
$$
 H_n(z)=\frac{2nF_n(z)}{z^2},\qquad
 B_n(z)=n[H_n(z)-H_{2n}(2z)] .
$$
特别地 $H_n(0)=a_n$，$B_n(0)=n(a_n-a_{2n})$。由 (5)，实轴上 $B_n\ge0$。

对固定有限截面，在时间长度 $l$、虚角 $l\mu$ 的点上有
$$
 \log Z_l(-\mathrm i l\mu)
 =\log\sum_{q,j}c_{q,j}(\lambda_{q,j} e^{q\mu})^l,\qquad c_{q,j}\ge0.
$$
这是对 $K^l$ 在全零角的谱展开，系数是对应单位特征函数在该点的模平方，见[传递谱](../lee/spectrum.md)。使用 Hölder 得长度对数凸性。减去中性线性项和首向量常数、除以面积再取极限，于是 $d_l+F_l(l\mu)$ 关于整数 $l\ge2$ 凸。用 $n=\tfrac23(n/2)+\tfrac13(2n)$，取 $\mu=A/n$，得偶数 $n\ge4$ 时
$$
 F_n(A)-\tfrac12 F_{2n}(2A)
 \le F_{n/2}(A/2)-\tfrac12 F_n(A)
       +d_{n/2}-\tfrac32 d_n+\tfrac12d_{2n}
 \le F_{n/2}(A/2)-\tfrac12 F_n(A)+d_{n/2}.
$$
从而对全部实 $A\ne0$，
$$
 0\le B_n(A)\le B_{n/2}(A/2)+C Y/A^2.                                   \tag{7}
$$
这里 $A^{-2}$ 使逐点送 $A$ 到零不可行。关键是 $B_{n/2}$ 前的系数恰为一。

## 用统一解析半径补足零点

由[相对角乘积](../lee/phase/angle.md)，$F_n(z)$ 在 $|z|\le1$ 上有解析延拓且模至多 $C s_n|z|^2$。确实，每个有限图的多项式逼近取
$\sum_j\log[1+p_j(\cosh z-1)]$，$0\le p_j\le1/2$，$\sum_jp_j\to t_n$。在圆盘内 $|p_j(\cosh z-1)|\le(\cosh1-1)/2<1$，可取零点处值为零的对数分支，并在略大的圆盘上保持估计。先送多项式阶数，再取横向极限，两步中的正规族都由实区间极限唯一确定。因此 $|B_n(z)|\le C\beta n$ 于 $|z|\le1/2$。

取 $r=1/8$，$U_n=\sup_{|x|\le r,\ x\in\mathbb R} B_n(x)$。有
$$
 \sup_{|x|\le r/2}|B_n''(x)|
 \le C_\beta\log^2(2n)(1+U_n).                                         \tag{8}
$$
证明时取次数 $m=\lceil C_0\log(2n)\rceil$ 的 Taylor 多项式 $P$。Cauchy 系数界 $C\beta n\,2^j$ 给出实区间 $[-r,r]$ 上的余项及前两阶导数界 $C\beta n(m+1)^2 4^{-m}$，取绝对常数 $C_0$ 足够大可使其至多 $C\beta$。故 $P(r\cos t)$ 在实轴上的模至多 $U_n+C\beta$。这是次数至多 $m$ 的三角多项式，复 $t$ 时模至多 $(U_n+C\beta)e^{m|\Im t|}$，因为乘 $e^{\pm imt}$ 后可分别在单位圆内用最大模原理。以半径 $1/m$ 的圆在实轴上用 Cauchy 估计，一、二阶导数各至多 $C m(U_n+C\beta)$、$C m^2(U_n+C\beta)$。在 $|r\cos t|\le r/2$ 时 $|\sin t|\ge\sqrt3/2$，按链式法则换回 $x$，再加余项即得 (8)。

写 $L=\log(2n)$，$\epsilon=\delta L^{-3/2}$，$\delta>0$ 为只依赖 $\beta$ 的小常数，令 $\epsilon<r/2$。实区间上当 $\epsilon\le |x|\le r$ 时由 (7) 得
$$
 B_n(x)\le U_{n/2}+ C Y\delta^{-2} L^3 .
$$
当 $|x|<\epsilon$ 时，偶性给 $B_n'(0)=0$，由 (8)
$$
 B_n(x)\le B_n(\epsilon)+ C_\beta\delta^2 L^{-1}(1+U_n).
$$
取 $\delta$ 使 $C_\beta\delta^2\le1/4$。合并可得，$n=2^j,\ j\ge2$ 时
$$
 (1-1/(4L))U_n\le U_{n/2}+C_{\beta,Y} L^3 .
$$
这给出
$$
 U_n\le C_{\beta,Y}\log^4(2n)\qquad (n=2^j,\ j\ge1).                     \tag{9}
$$
具体地，$L^4-(L-\log2)^4\ge(\log2)L^3$，故代入常数乘 $L^4$ 可吸收左边的损失与右边的误差，初值由圆盘上界控制。

## 和式与两种情形

由 (1)、(9)，在二进长度上
$$
 0\le a_n-\rho=\sum_{j\ge0}\frac{B_{2^jn}(0)}{2^jn}
        \le C_{\beta,Y}\frac{\log^4(2n)}n .                              \tag{10}
$$
若 $\rho=0$，在相邻二进长度间用 $s_n$ 递减即可。若 $\rho>0$，把 $n$ 写成不同二进整数 $k$ 的和，由超可加性
$$
 n\left(\frac1\rho-\frac1{a_n}\right)
 \le\sum_{k} k\left(\frac1\rho-\frac1{a_k}\right)
 \le \frac{C_{\beta,Y}}{\rho^2}\log^5(2n).
$$
为使上界不损失 $1/\rho$，注意若 $n_0$ 是不超过 $n$ 的最大二进整数，则
$a_n\le2a_{n_0}\le2\rho+C_{\beta,Y}\log^4(2n)/n$。当 $\rho$ 不超过最后的误差项时直接完成估计，否则 $a_n/\rho$ 有统一上界，乘回 $\rho a_n$ 即证 (3) 第一行。长度一的项直接用 $a_1=\beta$。

对充分小的 $|\mu|>0$，取最大二进整数 $n$ 使 $n|\mu|\le r$。由 (8)、(9) 和偶性，实 $|x|\le r$ 有
$$
 |B_k(x)-B_k(0)|
 \le C_{\beta,Y}\log^4(2k)
       \min\{1,x^2\log^2(2k)\}\qquad(k\ge2\ \text{二进}).
$$
其中 $|x|>r/2$ 可直接放大常数用 (9)。沿 $k=2,4,\ldots,n/2$ 对 $H_k(k\mu)-H_{2k}(2k\mu)$ 望远镜求和，并在 $0$ 再做一次，得到
$$
 |H_n(n\mu)-a_n|\le C_\beta\mu^2+
   C_{\beta,Y}\sum_k\frac{\log^4(2k)}k
        \min\{1,k^2\mu^2\log^2(2k)\}
 \le C_{\beta,Y}|\mu|\log^5(2/|\mu|).
$$
起始项用 $H_2$ 的解析偶性。末步把对数放大为 $L=\log(2/|\mu|)$ 的常数倍，在 $k=1/(|\mu|L)$ 前后分别求二进几何和。用 (6) 的 $2g_\beta(\mu)/\mu^2\le H_n(n\mu)$ 和 (10)，即得 (3) 第二行。离开零的剩余紧区间用 $g_\beta(\mu)\le\beta(\cosh\mu-1)$。

最后，若 $\rho=0$，在[中性力 (5)](force.md)中取 $K=64$，写 $x_n=n^2s_n$，则
$$
 x_n\le C Y+\tfrac14 x_{64n}\qquad(n\ge4).
$$
该有限尺度式本身不使用亚临界性。刚证得 $x_l=O_{\beta,Y}(\log^4(2l))$，故 $4^{-j}x_{64^j n}\to0$，迭代得到 $\sup x_n\le C(\beta+Y)$。再由 (4)、(6) 取 $n$ 与 $1/|\mu|$ 同阶，得 $g_\beta(\mu)=O_{\beta,Y}(|\mu|^3)$。这说明 (2) 的充分性。必要性用[有限自由侧壁与平板的双向比较](force.md)，$\sup_R\mathcal T_R<\infty$ 推出 $\sup_n n^2s_n<\infty$，故 $\rho=0$ 且 $Y<\infty$。若 $\rho>0$，则由 $g_\beta(\mu)\ge\rho\mu^2/2$ 和[化学势压强 (5)](../lee/potential.md)取 $\mu=1/R$、柱长 $8R$ 得 $\mathcal T_R\ge c\rho R$，反向均摊角差给 $\mathcal T_R\le C\beta R$。这也证得 (2) 中所述的子列替换。

这里把温度区间缩到了单点，代价是要排除正体刚度。对于 $\beta<\beta_\chi$，零场指数衰减保证 $\rho=0$。在 $\beta_\chi$，磁化率发散给出的[全尺度下界](../lee/series.md)只有 $\mathcal T_R\ge c$，并未排除线性增长。即使有 $\rho=0$，仍须独立控制中性剩余力。
