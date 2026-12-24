# 部分置换中的温度方向与相邻次数

研究推导，待复核。固定 $N\ge3$，记 $\alpha=N/2$。从[球面模型与 $\alpha$ 积和式](../../../ising-to-o-n/work/continuity/permanent.md)转向齐次磁化率时，可以保留传递性，考察一张矩阵在等行和方向上的导数。下文对任意大小的矩阵证明正号延伸到一段长度与阶数成正比的次数区间。磁化率所需的是另一端的相邻两项，尚未打通。

## 模型与结论

取 $n$ 阶实对称矩阵 $U=BB^{\mathsf T}$，$B$ 逐项非负，$U\mathbf1=\mathbf1$，保持 $U$ 的同时行列置换在指标上可迁。允许 $U$ 奇异。对 $0\le j\le n$，在这 $n$ 点上取所有有 $j$ 条有向边的部分置换，即各点入度和出度分别至多一。自环计一边。定义
$$
 a_j(U)=\sum_{\pi:\,|\pi|=j}\alpha^{c(\pi)}
               \prod_{i\to l\,\in\pi}U_{il},\qquad a_0=1,
$$
$c$ 是有向圈数，含自环。每个 $a_j>0$，因对角严格正。$a_n=\operatorname{per}_\alpha U$。记 $D_v$ 表示沿矩阵 $vv^{\mathsf T}$ 的一次导数，无须整条直线都满足模型假设。

存在 $\epsilon_N,c_N>0$，一致于 $U,n$。对 $v\perp\mathbf1$ 和 $1\le j\le\epsilon_N n$，
$$
 \boxed{\qquad D_v\log\frac{a_j}{a_{j-1}}\ \ge\ \frac{c_N}{n}\|v\|_2^2.\qquad}       \tag{1}
$$
因此在这段次数内，若 $U$ 沿任一光滑路径在半正定序下递减，保持本节假设，则 $a_{j-1}/a_j$ 递增。实际上只需按段积分 (1)，因为导数的负号矩阵可在常量正交补作谱分解。

## 共同平移和开链

取高斯向量 $g_i\in\mathbb R^N$，均值零，协方差 $U_{il}I_N$。实向量 $u_i$ 只在第一、二轴有分量，记 $p_i=(u_i^1+\mathrm i u_i^2)/\sqrt2$，$q_i=(u_i^1-\mathrm i u_i^2)/\sqrt2$，之后多项式延拓。设
$$
 P(U;p,q)=\mathbb E\prod_i\frac{|g_i+u_i|^2}{2}
$$
其中每个点的因子为 $|g_i+u_i|^2/2$。有
$$
 P(U;p,q)=\sum_\pi \alpha^{c(\pi)}\prod_{i\to l\,\in\pi}U_{il}
             \prod_{i:\,\deg^-(i)=0}p_i\prod_{i:\,\deg^+(i)=0}q_i .      \tag{2}
$$
确实，前两轴取复高斯坐标，按共轭变量向非共轭变量配对。每个剩余的实坐标只产生闭圈。把实坐标中每个未定向圈的 Wick 配对和改成两个方向，每个方向给权 $1/2$。长度一时唯一自配对对应因子 $1/2$，长度二时两种配对乘 $1/4$ 也给 $1/2$。合计圈权为 $1+(N-2)/2$。这就证明了 (2)。

将 $P$ 在 $p=q=\mathbf1$ 和一般齐次平移处分别记作
$$
 W(t)=P(tU;\mathbf1,\mathbf1)=\sum_{j=0}^n a_j t^j,
 \qquad F(y)=P(U;y\mathbf1,\mathbf1)=\sum_{j=0}^n a_j y^{n-j}.
$$
则有 $\rho_l>0$ 使
$$
                F(y)=\prod_{l=1}^n(y+\rho_l),
          \qquad W(t)=\prod_{l=1}^n(1+t\rho_l).                         \tag{3}
$$
这里用[波算子闭包](../../../ising-to-o-n/work/continuity/cone-heat.md#陈述)。在第一轴代 $u_i^1=-\mathrm i x_{i0}$，另 $N-1$ 轴代实变量 $x_i'$。起始多项式是各点 $(|x_i'|^2-x_{i0}^2)/2$ 的积，沿未来锥乘积双曲。高斯平均是对 $B$ 各列 $b$ 依次施行
$$
      \exp\!\left(-\frac{s^2}2\left[
           \left(\sum_i b_i\partial_{x_{i0}}\right)^2
         -\sum_{a=1}^{N-1}\left(\sum_i b_i\partial_{x'_{ia}}\right)^2\right]\right),
$$
最后置齐次变量 $s=1$。因 $b_i\ge0$，满足所引闭包的闭球条件。于是 $F(-z^2/2)$ 只有实根，且 $F(0)>0$。

## 不损失点数的系数估计

下文用 $\partial_{p,v}$ 表示在源 $p$ 上沿 $v$ 微分，$q$ 同理。先把 $W$ 对矩阵 $U$ 微分。由高斯 Wick 微分和垂直于第一轴的旋转对称，在 $p=q=\mathbf1$ 有
$$
 D_v W(t)= t\left[\alpha\partial_{p,v}\partial_{q,v} P(tU)
                -(\alpha-1)\partial_{p,v}^2 P(tU)\right].               \tag{4}
$$
事实上高斯微分是 $t/2$ 乘 $N$ 个平移方向的二阶导数和。第一轴的二阶导是 $\tfrac12(\partial_{p,v}+\partial_{q,v})^2$，其它每根轴的值都等于 $-\tfrac12(\partial_{p,v}-\partial_{q,v})^2$。交换 $p,q$ 不改值。多项式恒等式也允许 $U$ 退化。

令 $v\perp\mathbf1$，写
$$
 D_v\log W(t)=\sum_{l\ge1} d_l(v)t^l .
$$
有只依赖 $N$ 的 $C\ge1$，使
$$
 \rho_i\le C,\qquad
 d_1(v)=(\alpha-1)\|v\|^2,\qquad |d_l(v)|\le C^l\|v\|^2 .             \tag{5}
$$
首项由 $a_1=\mathbf1^{\mathsf T}U\mathbf1+(\alpha-1)\operatorname{tr}U$ 得到。关键是其余项不用乘 $n$。

**小圆盘。** 保持 $|p_i-1|,|q_i-1|\le1/2$。将 (2) 中 $P(tU)$ 除以 $\prod_i p_iq_i$，得到边权 $tU_{il}/(q_i p_l)$ 的部分置换和。只保留顶点集 $S$ 上的和记 $Z_S$。当 $|t|\le\delta_N$ 时，对每个 $i\in S$ 证明
$$
                       \left|Z_S/Z_{S\setminus i}-1\right|\le1/2 .
$$
对 $|S|$ 归纳。孤立点给一，其它按含 $i$ 的分支展开。固定分支后删去其余涉及的点，配分比按归纳每删一点至多乘二。长 $l\ge1$ 的开路把 $i$ 放在 $l+1$ 个位置之一，普通边权绝对值的和至多 $(l+1)(4|t|)^l$，因为行列和都是一，可放开路内不重复限制。闭圈从 $i$ 起，给至多 $\alpha (4|t|)^l$。取 $\delta_N$ 使 $\sum_{l\ge1}(l+1+\alpha)(8\delta_N)^l\le1/2$ 即可。这也给出 $W$ 的无零点圆盘和 (5) 中的根界。

**消去一次源导数。** 上述单点比的对数有一致有界解析分支，且 $Z_{S\setminus i}$ 与 $p_i,q_i$ 无关。在 $|p_i-1|,|q_i-1|\le1/4$ 内由一元 Cauchy 估计，$\partial_{p_i}\log P(tU)$ 一致有界，包括所除去的 $\prod p_i q_i$ 的贡献。再在齐次点沿任意复列 $w$、$\|w\|_\infty\le1$ 对另一组或同组源应用一次 Cauchy，给出两个对数 Hessian 的绝对行和上界。对称给出列和。因可迁性，$\partial_{p,v} P=\partial_{q,v}P=0$。将 (4) 除以 $W(t)$ 后，右侧两项都可用对数 Hessian 代替。故 $|D_v\log W(t)|\le C_N|t|\|v\|^2$。再对 $t$ 取系数得 (5)。

## 从小圆盘到相邻两项

置 $b_0=0$，$b_j=a_{j-1}/a_j$，$T=\sum_l\rho_l=a_1\in[n,\alpha n]$。按 $\prod_{i\in S}\rho_i$ 归一抽大小 $k$ 的子集，令 $m_k$ 是选中根参数之和的期望。则
$$
 b_j=\frac{j}{T-m_{j-1}},\qquad 0\le m_k-m_{k-1}\le C .                \tag{6}
$$
第一式数给集合加一个元素的权。每个指标的入选概率随 $k$ 不减，因为其入选对未入选的赔率为 $\rho_i e_{k-1}^{(i)}/e_k^{(i)}$，其中 $e$ 是删去 $i$ 的初等对称函数，连续两项之比的次序由对数凹性给出。端点直接成立。各概率增量和为一，乘上 (5) 的根界即得第二式。

因而在 $1\le j\le n/(2C)$，
$$
 0<b_j\le 2j/n,\qquad (\alpha n)^{-1}\le b_j-b_{j-1}\le C_N/n.
$$
将 $D_v W=W\,D_v\log W$ 取系数，再取相邻差，得到
$$
 D_v\log(a_j/a_{j-1})
   =\sum_{l=1}^j d_l(v)
       (b_j-b_{j-l})\prod_{i=1}^{l-1} b_{j-i}.
$$
其中 $l=1$ 一项至少为 $(\alpha-1)\|v\|^2/(\alpha n)$。余项绝对值和至多为
$$
      \frac{C_N\|v\|^2}{n}\sum_{l\ge2} l C^l(2j/n)^{l-1}.
$$
取 $\epsilon_N$ 充分小即得 (1)。这一步使用 $\alpha>1$。

## 哪个次数给出原模型

在体积 $V$ 的偶环面上，$\mathcal L$ 是正格 Laplace 算子。每点放 $m$ 个指标，取 $n=mV$ 和
$$
 B_\beta=(I+\beta\mathcal L/(2m))^{-1},\qquad
 U_{xi,yl}=B_\beta(x,y)/m\qquad(1\le i,l\le m).
$$
这是满足本文假设的矩阵。确实，$B_\beta^{1/2}$ 是邻接矩阵非负幂级数，由 $(1-z)^{-1/2}$ 的二项式级数得到。指标复制给 $U$ 的非负 Gram 表示，行和仍为一。$U$ 的温度导数半负定，消去常量。

令 $s_x=g_{x1}/\sqrt2$，同点的全部高斯向量几乎必相等。给此律乘 $\prod_x |s_x|^{2m}$ 后归一。其密度正比于
$$
 \prod_x |s_x|^{2m}e^{-m|s_x|^2}
       \exp\!\left(-\frac\beta2\sum_{x\sim y}|s_x-s_y|^2\right),
$$
其中边无向且只计一次。正场 $h\sum_x s_x^1$ 对高斯均值的平移给出
$$
 \mathbb E_{m,\beta}\exp(h\sum_x s_x^1)
       =\exp\big(Vh^2/(4m)\big)\frac{F(h^2/(4m^2))}{F(0)}.
$$
所以这个模型的点积磁化率是
$$
 \boxed{\qquad \chi_{m,V}=\frac{N}{2m}+\frac{N}{2m^2 V}\frac{a_{n-1}}{a_n}.\qquad} \tag{7}
$$
先固定体积送 $m\to\infty$，未加格边时独立的半径平方服从形状 $m+\alpha$、率 $m$ 的 Gamma 律。格边权有界且连续，归一化后恢复单位球面及原磁化率，矩收敛由 Gamma 矩界得到。

因此若能对 (7) 所用的 $j=n$ 沿同样的温度方向证明 (1) 的非负版本，就能推出零场有限周期盒的磁化率单调性。结合[整盒方向的极限](../../../ising-to-o-n/work/phase-diagram/loop.md#局部与整盒的磁化方向)即排除重入，也使 $\mathcal D_N$ 为区间。本文只得到 $j\le\epsilon_N n$，对应开链数至少 $(1-\epsilon_N)n$。$j=n$ 与 $j=n-1$ 则分别对应零条与一条开链。即使得到磁化率单调性，仍须另证零磁化且不可和的温度不能形成非平凡区间。
