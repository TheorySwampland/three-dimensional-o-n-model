# 有限阶逆 $M$ 矩阵的 $\alpha$ 积和式与两条有向边

研究推导，待复核。本页给 [Sra，*A Koteljanskii inequality for permanents*，第 4 节 (c)](https://hexagonmath.org/pdf/2610.00727v1#page=6) 所问的固定阶阈值一个线性上界。允许非对称逆 $M$ 矩阵、任意实 $\alpha>0$。还同时控制标记高斯积分在两条边方向上的对数混合导数。对球面两键问题的用处与局限见最后一节。

## 陈述

设 $D$ 为实非奇异 $M$ 矩阵，$A=D^{-1}$，指标集 $I$ 有限。即 $D$ 非对角非正、$A$ 逐项非负。可先设 $A$ 逐项正。对 $S\subset I$，记
$$
 p_S=\sum_{\pi\in\mathfrak S(S)}\alpha^{\#\mathrm{cyc}(\pi)}
                    \prod_{x\in S} A_{x,\pi(x)},\qquad
 Z_S=(\det D)^{-\alpha}p_S,\qquad p_\varnothing=1 .
$$
写 $\partial_{ij}$ 为把 $D_{ij}$ 减少 $t$ 后在零处的导数，**不**同时改动 $D_{ji}$。置
$$
 H^S_{ij}=\alpha^{-1}\partial_{ji}\log Z_S,\qquad
 R^S_{ij;kl}=\partial_{kl} H^S_{ij},\qquad
 \kappa_S=\max_{a,b:\,A_{ab}>0}\;
             \sum_{x\in S}\frac{A_{ax}A_{xb}}{A_{xx}A_{ab}} .
$$
$A_{xx}>0$。杀去 $x$ 后的格林核 $A_{ab}-A_{ax}A_{xb}/A_{xx}$ 非负，因为是 $D$ 删去 $x$ 的主子矩阵的逆，向 $x$ 补零。因此 $\kappa_S\le |S|$。允许所有端点重合、在 $S$ 中或在其外。令 $q=\kappa_S/\alpha$。则
$$
 \boxed{\begin{aligned}
 q\le 4/9\quad\Longrightarrow\quad
   & A_{ij}\le H^S_{ij}\le A_{ij}/(1-q),\\
   & \left[1-\frac{q}{(1-q)(1-q^2)}\right]A_{ik}H^S_{lj}
                      \le R^S_{ij;kl}
                      \le H^S_{ik}H^S_{lj}.
 \end{aligned}}                                                      \tag{1}
$$
括号最小为 $1/325$。特别对 $i,j\notin S,\ i\ne j$，
$$
 \boxed{\quad
  p_{S+i+j}p_S-p_{S+i}p_{S+j}
               \ge \frac{\alpha}{325} A_{ij}A_{ji}\,p_S^2 .
       \quad}                                                        \tag{2}
$$
这里 $S+i$ 表示并入新指标。故当 $|I|=n\ge2$ 时，$\alpha\ge9(n-2)/4$ 足以使全部主 $\alpha$ 积和式在集合格上对数超模。另一方面，[Sra，附录 A](https://hexagonmath.org/pdf/2610.00727v1#page=9) 的有向图表明，统一允许非对称时，阶数的线性量级不能降低。

## 一条简单路径

取内部标记互异的有序列 $\gamma=(x_1,\ldots,x_r)$，$x_i\in S$。端点 $i,j$ 按外标签看，不禁止在内部再出现同一位置。写
$$
  A_{i\gamma j}= A_{ix_1} A_{x_1x_2}\cdots A_{x_rj},\quad
  A_{i\varnothing j}=A_{ij},\qquad
  w^S_{ij}(\gamma)=A_{i\gamma j}\frac{p_{S\setminus\gamma}}{p_S}.
$$
于是
$$
      H^S_{ij}=\sum_\gamma w^S_{ij}(\gamma)
       = A_{ij}+\sum_{x\in S}
                  \frac{A_{ix} H^{S-x}_{xj}}{\alpha H^{S-x}_{xx}} .  \tag{3}
$$
事实上 $\partial_{kl} A_{uv}=A_{uk}A_{lv}$，对行列式部分求导给空列。对某个置换中的一弧求导，沿该弧终点至起点读完所属圈即得非空列，圈权 $\alpha$ 约去外面的分母。对 $x\notin T$ 将 $T+x$ 的置换按穿过 $x$ 的圈展开给
$$
                       p_{T+x}=\alpha p_T H^T_{xx}.                  \tag{4}
$$
所以 (3) 最后一步只需提出路径首个标记。这里也允许 $A$ 有零项，无需除以任何非对角元。

由单点圈得 $p_{S\setminus\gamma}/p_S\le\prod_{x\in\gamma}(\alpha A_{xx})^{-1}$。对恰有 $r$ 个标记的路径和去掉互异限制，逐个求和得至多 $A_{ij}q^r$，使用 $\kappa_S$ 的定义。$A_{ij}=0$ 时经任意点转接也仍为零。因此 $q<1$ 时已得 (1) 的第一行。

## 经过指定点的三项比较

对任意 $T\subseteq S$ 和任意 $x$，证明
$$
        \frac{H^T_{lx} H^T_{xj}}{H^T_{xx}}
                     \le \frac{H^T_{lj}}{1-q^2} .                   \tag{5}
$$
固定 $T$，略去上标。由 (3) 有 $H=A+A W A$，其中 $W$ 逐项非负，具体按非空列的首末标记分组即可。令 $L=A_{lx}/A_{xx}$、$B=A_{xj}/A_{xx}$。杀去 $x$ 后的行列非负性给
$$
 \begin{aligned}
    H_{lx}&\ge L H_{xx},\qquad H_{xj}\ge B H_{xx},\\
    H_{lj}-L H_{xj}-B H_{lx}+LB H_{xx}
      &=(A_{lj}-L A_{xj})+
           (A_{l\cdot}-L A_{x\cdot})W(A_{\cdot j}-B A_{\cdot x})\ge0 .
 \end{aligned}
$$
若左侧乘积的任一因子为零，(5) 显然。否则置 $v=L H_{xx}/H_{lx}$、$w=B H_{xx}/H_{xj}$。由第一行及 (1) 已证部分，$1-q\le v,w\le1$。第二行给 $H_{lj}H_{xx}/(H_{lx}H_{xj})\ge v+w-vw\ge1-q^2$。

## 两条有向边

对 $|S|$ 归纳证明 (1) 第二行。空集即 $\partial_{kl}A_{ij}=A_{ik}A_{lj}$。设真子集的两界均已证明。对每个 $x\in S$ 取 $T=S-x$。由 (4) 和导数的对称性，
$$
   H^S_{lj}-H^T_{lj}=
            \frac{R^T_{xx;kl}}{\alpha H^T_{xx}}\ge0 .              \tag{6}
$$
先得单调才作下述两种展开。

对 (3) 最右式直接求导，得
$$
 R^S_{ij;kl}= A_{ik}H^S_{lj}
       +\sum_{x\in S}\frac{A_{ix}}{\alpha H^T_{xx}}\left(
               R^T_{xj;kl}-\frac{H^T_{xj} R^T_{xx;kl}}{H^T_{xx}}
                                                     \right).
$$
丢掉括号第一项，对第二项先用归纳上界，再用 (5) 及 (6)，得到
$$
   R^S_{ij;kl}
    \ge A_{ik}H^S_{lj}
        -\frac{H^S_{lj}}{1-q^2}\sum_{x\in S}
                    \frac{A_{ix}H^T_{xk}}{\alpha H^T_{xx}}
    = H^S_{lj}\left(A_{ik}-\frac{H^S_{ik}-A_{ik}}{1-q^2}\right).
$$
(1) 的第一行即给欲证下界。

为证上界改对 (3) 的整条路径展开求导。在任一弧上求导，将路径拆成从 $i$ 到 $k$ 和从 $l$ 到 $j$ 的两个内部标记列，标记彼此不交。先对第二列求和，得
$$
 R^S_{ij;kl}
 =\sum_\gamma w^S_{ik}(\gamma) H^{S\setminus\gamma}_{lj}
    -\alpha\sum_\gamma w^S_{ij}(\gamma)
                        \big(H^S_{lj}-H^{S\setminus\gamma}_{lj}\big).
$$
第二项来自配分比的导数，行列式项相消。(6) 及真子集上的同一步骤使第二项非正，第一项至多 $H^S_{ik}H^S_{lj}$，归纳闭合。

最后，(4) 给
$$
   p_{S+i+j}p_S-p_{S+i}p_{S+j}
                 =\alpha p_S^2 R^S_{ii;jj}
$$
即 (2)。任意两集合的比较由逐个并入指标相乘。附录 A 反例的条件在 $n=k+2$ 时是
$$
        k>\frac{\log(1+1/\alpha)}
                   {-\log(1-1/(\alpha+1)^2)}
                   =\alpha+O(1).
$$
故任取 $0<\epsilon<1$，充分大的 $n$ 已有 $\alpha=(1-\epsilon)n$ 的非对称反例。这里没有证明常数最优。

## 球面问题中的标记数

在 $A$ 对称、$N=2\alpha$ 为整数时，对应给协方差 $A$ 的 $N$ 列独立实高斯表，在 $S$ 的各行乘平方长度后归一化。行内积的协方差用两个相应的对称边导数读取，见[标记高斯的推导](../../../ising-to-o-n/work/continuity/trace.md#只需完全标记矩阵)。每个对称方向只是本页两个有向方向相加。因此当 $\kappa_S\le2N/9$ 时任意两条边有正关联，另有 (1) 的逐项定量下界。允许行指标重复标记，只要给各副本单独的指标，先加独立的正小对角，再按连续极限传递。在需要等号的 $\kappa_S$ 边界，可先将 $\alpha$ 微增后按积和式连续通过。

要由此达到[单位球面的两键比较](../../../ising-to-o-n/work/continuity/permanent.md#等价定理)，还需让每点的平方长度标记次数趋于无穷而分量数固定。即使对称图，(1) 也没有给出这一极限。
