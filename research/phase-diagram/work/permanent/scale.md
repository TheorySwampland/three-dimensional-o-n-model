# 固定阶阈值的首项常数

研究推导，待复核。沿用[有向导数](bridge.md)的记号。下面在任意非奇异逆 $M$ 矩阵上证明
$$
 \boxed{\quad
  \alpha\ge |S|+15\quad\Longrightarrow\quad
     \left(1-\frac{|S|}{\alpha}e^{15/\alpha}\right)H^S_{ik}H^S_{lj}
        \le R^S_{ij;kl}\le H^S_{ik}H^S_{lj}.
        \quad}                                                       \tag{1}
$$
实际上首个因子严格正。由[导数与主子矩阵](bridge.md#两条有向边)，$n\ge2$ 时 $\alpha\ge n+13$ 即足以对所有 $n$ 阶逆 $M$ 矩阵得到集合函数 $S\mapsto\operatorname{per}_\alpha(A_{S,S})$ 的对数超模性。令 $\alpha_n$ 为 [Sra 问题 (c)](https://hexagonmath.org/pdf/2610.00727v1#page=6) 中可行阈值的下确界，则
$$
                n-\tfrac72+O(1/n)\le\alpha_n\le n+13.
$$
下界读作 $\alpha_n\ge n-7/2-C/n$。这是因为该文[附录 A](https://hexagonmath.org/pdf/2610.00727v1#page=9)中的条件为
$$
  n-2>\frac{\log(1+1/\alpha)}{-\log(1-1/(\alpha+1)^2)}
                       =\alpha+\frac32+O(1/\alpha).
$$
以下常数 $15$ 仅为方便。没有解决对称矩阵、固定 $\alpha>1$ 时的全阶问题。

## 路径碰到同一个标记

固定 $S$，令 $s=|S|$，$T$ 表示其子集。用[整条路径](bridge.md#一条简单路径)的权 $w^T_{ij}(\gamma)$。以下两条性质将在归纳中一起保持，
$$
 \begin{aligned}
    0\le R^T_{ij;kl}&\le H^T_{ik} H^T_{lj},\\
    H^T_{ix} H^T_{xj}&\le e^{7/\alpha}H^T_{xx}H^T_{ij}.
 \end{aligned}                                                       \tag{2}
$$
对空集均已知。先假定它们在所有真子集成立。由[并入一个标记 (6)](bridge.md#两条有向边)，对 $x\in T$ 和 $U=T-x$ 有
$$
     H^T_{ij}=H^U_{ij}+\frac{R^U_{ij;xx}}{\alpha H^U_{xx}} .
                                                                    \tag{3}
$$
故 $H$ 随集合逐项递增。由 $p_{T+x}/p_T=\alpha H^T_{xx}$（$x\notin T$），$p$ 在 $S$ 的全部子集上对数超模。

置
$$
 B_{ik,lj}=\sum_\gamma w^S_{ik}(\gamma)\,H^{S\setminus\gamma}_{lj}.
$$
即两条内部标记不交的路分别从 $i$ 走到 $k$、从 $l$ 走到 $j$，权中只放一次 $p_{S\setminus(\gamma\cup\tau)}/p_S$。由[整条路径求导](bridge.md#两条有向边)得
$$
     R^S_{ij;kl}=B_{ik,lj}
                    -\alpha\big(H^S_{ij}H^S_{lk}-B_{ij,lk}\big).
                                                                    \tag{4}
$$
对任意两类端点都有 $B_{ik,lj}\le H^S_{ik} H^S_{lj}$。反向时，对不交的两条路，对数超模性给
$$
      p_{S\setminus(\gamma\cup\tau)}\,p_S
                   \ge p_{S\setminus\gamma} p_{S\setminus\tau}.
$$
所以相应的差至多是两路相交的乘积权总和。令 $T_{ij}(x)$ 为 $w^S_{ij}$ 下内部标记含 $x$ 的总权，得
$$
    0\le H^S_{ik} H^S_{lj}-B_{ik,lj}
                          \le\sum_{x\in S}T_{ik}(x)T_{lj}(x).
$$
把含 $x$ 的路径在该处剪开。令 $U=S-x$，有
$$
  T_{ij}(x)=\frac1{\alpha H^U_{xx}}
          \sum_\gamma w^U_{ix}(\gamma)H^{U\setminus\gamma}_{xj}
      \le\frac{H^U_{ix} H^U_{xj}}{\alpha H^U_{xx}} .
$$
因此 $T_{ik}(x)T_{lj}(x)$ 和 $T_{ij}(x)T_{lk}(x)$ 都至多
$$
     \frac{H^U_{ix}H^U_{xk}H^U_{lx}H^U_{xj}}{\alpha^2(H^U_{xx})^2}
                \le \frac{e^{14/\alpha}}{\alpha^2} H^S_{ik} H^S_{lj} .
$$
代入 (4)，用 $1+1/\alpha\le e^{1/\alpha}$ 即得 (1)。$s/\alpha\le1-15/\alpha<e^{-15/\alpha}$，故 (2) 的首行已证。

## 一个只动对角的格林核

为完成归纳需证明 (2) 第二行。核心是把每个列首因子改成**用同一张表**计算。由 (2) 用于 (3) 的增量，
$$
 A\le H^S\le(1+\alpha^{-1} e^{7/\alpha})^s A\le e A
                       \quad\text{逐项}.
$$
末步用 $(s/\alpha)e^{7/\alpha}\le1$。保留首标记 $x$ 时另有
$$
  H^U_{xj}\le H^S_{xj}\le(1+1/\alpha)H^U_{xj}
$$
因为 $i=x$ 时只要使用导数上界。同式适用于 $j=x$。

写 $H=H^S$，$V$ 为对角表 $V_{xx}=\mathbf1_{x\in S}/(\alpha H_{xx})$，$P=A V$，$w=1+1/\alpha$。由[首标记展开 (3)](bridge.md#一条简单路径)的每项，
$$
          w^{-1}P H\le H-A\le w P H\qquad\text{逐项}.
$$
特别 $P H\le w(1-e^{-1}) H$，右侧乘子小于一。用 $H\mathbf1>0$ 即得 $P$ 的谱半径小于一，
$$
              B=(I-P)^{-1} A=(D-V)^{-1}
$$
是逆 $M$ 矩阵。令 $a=(e-1)/\alpha$。由 $H-A\le(e-1)A$ 得
$$
    (1-a)A\le(I-P)H\le(1+a)A,\qquad
                        (1-a)B\le H\le(1+a)B .
$$
对 $B$ 有通常的 $B_{ix}B_{xj}\le B_{xx}B_{ij}$。于是 (2) 的第二行只须
$$
       2\log\frac{1+a}{1-a}
        \le \frac{4a}{1-a^2}<\frac7\alpha
                    \qquad(\alpha\ge15),
$$
这由 $e<2.72$ 即得。归纳完成。允许核的不同连通块和零项，以上证明不以任何非对角元素作除数。
