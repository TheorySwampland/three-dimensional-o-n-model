# 用独立相遇的二阶幂尾恢复高次矩

**研究推导，待复核。** 采用[独立普通桥相遇](intersection.md)的三维临界模型、外磁窗、内盒 $I$ 和实际时间。对于每个固定 $p\ge1$，存在 $\rho_p>1$，使在 $B(R)\le C_0 b_R$、包络指数 $1<\rho\le\rho_p$ 时
$$
   W_i=T_i T_i'/Y_R,\qquad Z=\sum_I W_i,\qquad
   \boxed{\qquad \mathbb E Z^p\lesssim_p1 .\qquad}                   \tag{1}
$$
这里 $Y_R=R^3 b_R^2$，尺度条件依赖所要求的阶数。若沿一列对每个固定 $\rho>1$ 都有相应的快纪录上界，常数可依赖 $\rho$，则每个固定阶的结论在同一列成立。没有取得指数矩。

## 只在相互分开的插入上付一个小幂

先取固定整数 $m\ge2$，任给 $\epsilon>0$。包络指数充分接近一时，对 $1\le l\le R$，
$$
        \mathbb E\sum_{\substack{i_1,\dots,i_m\in I\\
                              |i_j-i_k|\ge l\ (j\ne k)}}\prod_j W_{i_j}
                    \ \lesssim_{m,\epsilon}\ (R/l)^\epsilon .      \tag{2}
$$
证明只把一条桥换成矩上界。在另一条桥上放正测度 $\nu_i=T_i'/(R^3 b_R)$。任取小 $\delta>0$，令 $s=3-\rho-\delta$。存在随机 $A\ge1$，矩 $\mathbb E A^m$ 一致有界，且
$$
      \nu(I)\le A,\qquad
      \sup_x\nu(x+Q_r)\le A(r/R)^s\quad(1\le r\le R).                 \tag{3}
$$
确实各二进半径用 $O((R/r)^3)$ 个边长 $O(r)$ 的盒覆盖全部这些球，每个球包含在某个盒中。在[局部时间矩 (4)](intersection.md#一访和高次时间)中取整数 $k>m+3/\delta$，每个盒的质量 $k$ 次矩至多 $C_k(r/R)^{k(3-\rho)}$。对最大值用求和，再对二进半径求和即可。总质量另用 $r=R$。

给定第二条桥，对互异的 $i_1,\ldots,i_m$，以第一条桥的[互异点上界](intersection.md#一访和高次时间)得
$$
       \mathbb E\prod_j T_{i_j}\ \lesssim_m\ \prod_j B(d_j)
         \ \lesssim_m\ b_R^m
             \prod_{j=1}^m\Big(1+\sum_{k\ne j} (R/|i_j-i_k|)^\rho\Big).
$$
$d_j$ 取最近标记距离并上截到与磁窗间隙相比足够小的固定倍数 $R$。所以 (2) 的条件期望由右侧的乘积括号对 $\nu^{\otimes m}$ 的积分控制，在核中用 $l\vee|i-j|$ 代替距离后可以放掉分离限制。

置 $P(i,j)=(R/(l\vee|i-j|))^\rho$。按 (3) 分壳，取 $\rho$ 充分近一、$\delta$ 充分小，有
$$
     \sup_i\sum_j \nu_j P(i,j)\lesssim A,\qquad
     \sup_i\sum_j \nu_j P(i,j)^2\lesssim A(R/l)^{3\rho-3+\delta}.
$$
因 $s>\rho$、$2\rho-s=3\rho-3+\delta>0$。逐项展开括号，每个顶点至多一条出边。每个叶子用第一式。每个剩余的有向圈在一个点上用 Cauchy 及第二式，余下的链再用第一式，长度二的圈同样处理。圈数至多 $m/2$。选 $(3\rho-3+\delta)m/2<\epsilon$ 并对 $A^m$ 取期望即得 (2)。重复点合并到低阶，用 $W_i\le1/Y_R$ 及 $Y_R\gtrsim1$，同时对 $1,\dots,m$ 应用 (2) 在 $l=1$ 的界，可得粗估计 $\mathbb E Z^m\lesssim R^\epsilon$。

## 在尾事件上选分隔半径

先固定一个 $1<\rho_*<7/6$，从[二阶幂尾 (1)](intersection.md#记号与结论)得到固定 $\eta>0$。下面在 $\rho<\rho_*$ 的快纪录上使用该界合法，因为增大包络指数只减小包络。令 $k>0$ 使 $2+k\eta>p$，取整数 $m>p+1$ 及 $\epsilon>0$ 使 $m-k\epsilon>p$，再按 (2) 选择 $\rho_p$。对 $u\ge1$ 若 $R/u^k<1$，粗估计和 Markov 直接给
$\mathbb P(Z>u)\lesssim u^{-m+k\epsilon}$。否则取 $l=\lfloor R/u^k\rfloor\ge1$，令
$$
         J_l=\sum_{i,j\in I:\,|i-j|\le l} W_iW_j .
$$
在 $Z>u$ 且 $J_l<u^2/(2m^2)$ 上，由 $Z^m$ 扣掉至多 $\binom m2 J_l Z^{m-2}$，剩下的全分离项至少为 $Z^m/2$。故
$$
 \mathbb P(Z>u)
      \ \lesssim\ u^{-2}(l/R)^\eta + u^{-m}(R/l)^\epsilon
      \ \lesssim\ u^{-2-k\eta}+u^{-m+k\epsilon}.
$$
积分得到 (1)。这里用二阶界筛出密集的样本，避免把分离估计的小幂损失付到最小格距。

另对每个固定整数 $p\ge2$，若取独立相遇的 $(p+2)$ 阶所需的快纪录，有
$$
    \sum_{\substack{i_1,\ldots,i_p\in I\\\min_{j\ne k}|i_j-i_k|\le l}}
       \frac{(\mathbb E\prod_j T_{i_j})^2}{Y_R^p}
          \le \binom p2\,\mathbb E[J_l Z^{p-2}]
          \ \lesssim_p (l/R)^{\eta/p}.
$$
最后一步用 $0\le J_l\le Z^2$，从 $J_l$ 中取 $1/p$ 次幂作 Hölder，余项至多需要 $(p-2/p)/(1-1/p)\le p+2$ 阶矩。这是时间插入多点密度平方的对角紧性。
