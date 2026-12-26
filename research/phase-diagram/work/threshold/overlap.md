# 荷曲率、两份记录熵与同表符号路的交叠

研究推导，待复核。沿[换一条线](exchange.md)的有限图及记号，$N\ge3$，端点 $a\ne b$，$q\ge1$。在给定的 $r=|U|$ 表上，取一份带 $a,b$ 的 Ising 符号路。具体地，以边强 $J_{ij} r_i r_j$ 作有编号的实展开，计入两枚端号后各点配对均匀。配对中有唯一的 $a$ 到 $b$ 路，记
$$
          \ell_i(r)=\text{该路在点 $i$ 的配对访问数的条件均值}.
$$
端标签的一对也计作一次。写 $K(r)=r_a r_b C_r(a,b)$。下文 $\lambda_j$ 是第 $j$ 荷的**记录律**，$\sigma_q$ 是用 $K$ 倾斜 $\lambda_{q-1}$ 后的记录律；$r^+,r$ 采用 (2) 的耦合。相对熵记作 $\mathsf D$。

## 结论

$$
 \boxed{\begin{aligned}
      &\log\frac{(q+1)Z_q^2}{q Z_{q-1} Z_{q+1}}
          +\mathsf D(\sigma_q\Vert\lambda_{q-1})
          +\mathsf D(\lambda_q\Vert\sigma_{q+1})\\
      &\hspace{12mm}
        =\mathbb E\log\frac{K(r^+)}{K(r)}
        \ \le\ 2\sum_i \sigma_q[\ell_i^2].
 \end{aligned}}                                                     \tag{1}
$$
右端在同一份 $r^+\sim\sigma_q$ 上另取两份条件独立的真实符号路，乘配对访问数。没有将记录平均后的访问均值取平方。

若为横宽固定、时间长 $H$ 的自由时间柱，端点位于首末层同一横向位置，则
$$
     \log\frac{(q+1)Z_q^2}{q Z_{q-1} Z_{q+1}}=
        H(E_{q+1}+E_{q-1}-2E_q)+O(1).
$$
这里 $E_j$ 为零场荷首能量，误差可依赖横截面、$q$ 和耦合，由[首态投影](../../../ising-to-o-n/work/continuity/charge-face.md#转移和接触直线)直接得到。因而 (1) 除以 $H$ 后左端首项趋于严格正的荷曲率。有限图上未取极限时不需要这一项有固定符号。

## 对数差

由[换色恒等式 (1)](exchange.md#相邻荷的两份记录)，
$$
 \begin{aligned}
    \sigma_q \log K
           &=\log(Z_q/(2qZ_{q-1}))+\mathsf D(\sigma_q\Vert\lambda_{q-1}),\\
    \lambda_q \log K
           &=\log(Z_{q+1}/(2(q+1)Z_q))-\mathsf D(\lambda_q\Vert\sigma_{q+1}).
 \end{aligned}
$$
这证明 (1) 中的等式。各相对熵有限。沿任意确定的正边路径 $\gamma:a\to b$，由 Griffiths 有 $C_r(a,b)\ge\prod_{ij\in\gamma}\tanh(J_{ij}r_i r_j)$。每张固定有限图中，带角荷标签的归一整表边缘相对于无相互作用的球面边缘有有限上界，由直接估计带插入积分的模即可。故各点负对数可积。

## 降低给定半径

对任意确定的 $0<x_i\le y_i\le1$，
$$
        0\le \log K(y)-\log K(x)
              \le 2\sum_i \ell_i(y)\log(y_i/x_i).                  \tag{2}
$$
左式为 Griffiths。证明右式时，在给定的 Ising 路上记每处的访问数为 $k_i$，并取一张 $v$ 表，$0\le v_i\le1$。单点先验用 $\operatorname{Beta}(k_i,1/2)$，$k_i=0$ 时取零。对每条路径及 $v$，在强度表 $y$ 上带端标积分除以真空的权具有以下因子，
$$
           \prod_i y_i^{2k_i}
             \frac{Z_{\rm Ising}(y\sqrt{1-v})}{Z_{\rm Ising}(y)}.
$$
其余因子非负，且都与 $y$ 无关。$Z_{\rm Ising}(w)$ 表边强 $J_{ij}w_i w_j$ 的符号配分。此式就是[完整剥离的配对分母](../center/erase.md#条件构造)取一分量，剥离的是一条带两枚端标的开路。给出分母的直接计算。若余图在点 $i$ 有 $l$ 对，则
$$
     [2^{k_i+l}(1/2)_{k_i+l}]^{-1}
       =[2^{k_i}(1/2)_{k_i}]^{-1}
          \frac{\mathbb E(1-v_i)^l}{2^l(1/2)_l}.
$$
端点外置的 $y_a y_b$ 恰将这两点的 $y$ 次数补到 $2k_i$。按顺序选出开路所用的边副本时，下降阶乘和边阶乘相消，余下普通配分。上式对全部 $k_i$ 及路径积分恰得 $K(y)$。

对固定 $v$，配分比在各个半径上不增。确实以各个 $\log y_i$ 为变量，它的对数导数是相邻边强乘号的二点在两图上的差，缩小后的每一项都不增。故在 $y$ 的路径及 $v$ 概率下有
$$
             \frac{K(x)}{K(y)}
                   \ge\mathbb E_y\prod_i(x_i/y_i)^{2k_i}.
$$
Jensen 即给 (2)。

## 给定换色后的表

在 (2) 代入 $y=r^+,\ x=r$，有
$$
        \mathbb E\!\left[\left.\log\frac{r_i^+}{r_i}
                            \,\right|r^+\right]\le \ell_i(r^+).
                                                                    \tag{3}
$$
事实上在[指定一条线](exchange.md#指定一条线)的耦合中，改色为 $U$ 后，整张图在 $U$ 色上恰有两枚端标签。给定 $r^+$ 后，这份有标号配对的 $U$ 图就是条件 Ising 图上另有两端插入的展开。可以直接先把全部边按 $U$ 与其余颜色分开，副本分配数将阶乘分为两份，角荷标签以及其余坐标的积分都不再含任何 $U$ 配对。此时唯一的开路就是刚指定的线。记在 $i$ 它的配对访问数为 $k_i$，其余 $U$ 配对数为 $l_i$。按同一 Dirichlet 分割，条件于染色、配对及 $r^+$，有
$$
       \frac{r_i^2}{(r_i^+)^2}
           \sim \operatorname{Beta}(l_i+1/2,k_i).
$$
$k_i=0$ 时比值为一。故 $\log(r_i^+/r_i)$ 的这一条件均值是
$$
       \frac12\sum_{j=0}^{k_i-1}\frac1{l_i+1/2+j}
                   \le k_i .
$$
可直接对 Beta 矩在零处求导。条件回 $r^+$ 即得 (3)。把它乘 $\ell_i(r^+)$ 求和，结合 (2) 完成 (1)。
