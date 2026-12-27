# 幂次个指定符号对其余定次读数的影响

**研究推导，待复核。** 用[确定分离位置表](twinpoly.md)的三维 $N=3,4$、偶周期磁化率端点原温度极限、两份独立零场样本及 $U,V$。在以下的分离条件下，本页允许先指定随格距增长的位数，任意固定它们的值，再看其余符号的任意定次多项式。主估计是**逐份取值**的相对误差，不付指定这些值的概率倒数。无需 W 或余核消失。

## 结论

固定 $\rho=1+\eta,\ 0<\eta\le1/100$，取二荷纪录 $b=b_R$，$Y=R^3 b^2$。确定符号位置表 $S$ 和另外两点 $i,j$，全体直径 $O(R)$，互距至少 $m$，$m^3\ge Y$。令
$$
         x=1\wedge (|i-j|_\infty/R),\qquad
          X=\frac{x^{2\rho}}{b^2}\mathbb E[V_iV_j\mid U]\ge0 .
$$
在 $S$ 读条件独立的符号，$\Pr(\xi_v=\pm1\mid U)=(1\pm\theta U_v)/2$，$0<\theta\le1/(2\sqrt2)$。任取 $A\subset S$，
$$
       |A|\le L_R=R^{1/2-3\eta}.
$$
给出任意指定值 $\sigma\in\{-1,1\}^A$。对 $Z=1$ 或 $Z=X$，$f$ 为只读 $S\setminus A$ 的符号的实多项式，次数至多固定 $d$，有
$$
  \boxed{\quad
    \left|2^{|A|}\mathbb E[Z\mathbf1_{\{\xi_A=\sigma\}} f^2]
                           -\mathbb E[Z f^2]\right|
                           \le C_{d,\eta} R^{-\eta/2}\mathbb E f^2 .
             \quad}                                                 \tag{1}
$$
特别对 $f=1$，这批符号的联合律相对公平独立签律的密度为 $1+O_\eta(R^{-\eta/2})$，且 $\mathbb E[X\mid\xi_A=\sigma]=\mathbb E X+O_\eta(R^{-\eta/2})$。后式是绝对误差。

## 先把次数截在固定处

记 $B=S\setminus A$，$g(U)=\mathbb E[f^2\mid U]$。置
$$
      L=\prod_{v\in A}(1+\theta\sigma_v U_v),\qquad
      D_E=\left.\partial_E
        \frac{\exp(t\cdot U_B)}{\mathbb E\exp(t\cdot U_B)}
                                          \right|_{t=0},
       \qquad c_E=\mathbb E[Z(L-1)D_E],\quad E\subset B .
$$
对逐坐标至多一次的 $g$，按生成函数有
$$
           \mathbb E[Z(L-1)g(U)]
                   =\sum_{|E|\le2d} c_E\mathbb E\partial_E g(U).
$$
这包括 $D_\varnothing=1$。由[条件平方的展开](twinpoly.md#不用估计高阶范数)，只需对每个 $0\le k\le2d$ 证明
$$
                   \left(\sum_{|E|=k} |c_E|^2\right)^{1/2}
                                  \le C_{d,\eta} R^{-\eta/2}.        \tag{2}
$$
在这些期望中 $X$ 可换回 $x^{2\rho}V_iV_j/b^2$。

由纪录 $b\gtrsim R^{-1-\eta}$，所以 $m\gtrsim R^{(1-2\eta)/3}$。对点表 $A\cup E\cup\{i,j\}$ 使用[任意长度的绝对和 (3)](twinword.md#确定点表)，相应的 $a$ 至多 $C_d L_R^{2/3}/m\lesssim_d R^{-4\eta/3}$。固定 $E$，把 $D_E$ 展成有界个单项式，系数因 $k$ 固定、$U$ 有界而一致有界。将 $L-1$ 展为非空子集 $D\subset A$ 对应的词。对 $|D|>K$ 的部分，即使去掉其它点须为给定位置的限制，仍可按绝对和估计。因此每个 $E$ 上这部分至多
$$
              C_{d,\eta} b^{-2}
                    \sum_{h>K}(C_d R^{-\eta})^h .
$$
$K$ 可取充分大的固定数，只依赖 $d,\eta$，使得即便乘 $C_d R^{3d}$ 也为 $O(R^{-2})$。这样高阶余项已满足 (2)。

## 余下的混合求和

固定 $1\le h=|D|\le K$。在
$\mathbb E[Z\prod_{v\in D}U_v D_E]$ 中，按普通累积量分块。$D_E$ 使完全留在 $E$ 内的块消去，这是由定义中除以 $U_B$ 的矩母函数得到的。单点块为零。若有两根 $V_i,V_j$，它们因交换对称必须同块，称为根块。所有其它块至少带一枚 $D$。每个非零块的累积量都是单份 $q$ 的累积量乘绝对值至多一的常数，由双样本独立即得。

写 $M_{uv}=b(R/(|u-v|_\infty\wedge R))^\rho$，只用不同点。对任一固定顶点 $u$ 有
$$
  \begin{aligned}
     \sum_{v\in A,\ v\ne u} M_{uv}
          &\lesssim b(R/m)^\rho L_R^{1-\rho/3}
                                      \lesssim R^{-3\eta/4},\\
     \left(\sum_{v\in B,\ v\ne u} M_{uv}^2\right)^{1/2}
          &\lesssim \sqrt{Y/m^3}\lesssim1,\\
     \left(\sum_{v\in B,\ v\ne u} M_{uv}^4\right)^{1/2}
          &\lesssim b^2(R/m)^{2\rho}.
  \end{aligned}                                                       \tag{3}
$$
这些界只用分离后的球内点数。第一行代 $b\lesssim1/R$ 及 $m\gtrsim R^{(1-2\eta)/3}$，所得幂为 $-5\eta/6+5\eta^2/3$。还有
$$
     L_R b^2(R/m)^{2\rho}\lesssim R^{-1/7},
                                                                    \tag{4}
$$
因为右侧所用的尺度幂为 $-1/6-\eta/3+4\eta^2/3$。

对各块用[振幅生成树](../cascade/tree.md#模型和结论)，最短距离的小幂对**所有块合计**取至多 $R^{\eta/8}$，因块数至多 $K+2d+2$。每条树边权为 $M$，另有一份直径权。先按 $D$ 的位置作绝对和，再对 $E$ 的位置按平方和开根，依下列规则估计。

* 根块按[固定两根](twinpoly.md#两根的平方和)删去连接 $i,j$ 的路上最长边，与直径权合在一起由 $C b^2 x^{-2\rho}$ 控制，抵消 $X$ 的归一。余下两树分别从 $i,j$ 出发。每一枚 $D$ 用 (3) 首行，每一枚 $E$ 用次行。
* 其它块取其中一枚 $D$ 为根。若有 $E$，将直径权和任一指向 $E$ 的边权并在一起，以这条边的 $M^2$ 上控。该边用 (3) 末行，其余边用前两行。根本身的求和只付 $L_R$，因此至少有 (4) 的节省。若没有 $E$，该块至少有两枚 $D$，也将直径权和第一条边合并。

具体对没有 $E$ 的块，直接利用 (3) 的同一堆积计算，
$$
     \sum_{u\in A}\sum_{v\in A,v\ne u} M_{uv}^2
          \lesssim b^2(R/m)^{2\rho} L_R^{2-2\rho/3}
                                      \lesssim R^{-3\eta/2}.
$$
故这类块的首边连同根一起支付后也有足够节省。树的逐叶估计可按子树归纳。固定其父点，一枚 $D$ 用三角将它的求和移到后代的二阶范数外，一枚 $E$ 用平方求和。不同子树上的位置限制可放宽为仅沿边不同，各自的二阶范数相乘。这样并未把 $D$ 的位置求和误作平方和。

因此至少一枚 $D$ 保证至少 $R^{-3\eta/4}$ 的节省，付完短距的 $R^{\eta/8}$ 后足以得到 (2)。固定阶项对分拆及树形求和的常数只依赖 $d,\eta$。这证明 (1)。
