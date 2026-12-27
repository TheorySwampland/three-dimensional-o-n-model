# 一根固定腿上的二次谐波

研究推导，待复核。取有限零场铁磁单位球面图，整数 $N\ge3$。用三根不同的真实轴 $Y,X,W$。在点集 $S$ 上给定记录 $U_i=Y_i+\sigma\xi_i$，噪声独立标准实高斯，$\sigma>0$ 固定。尖括号记条件律，$\mathbb E$ 还平均记录。取 $a=\mathbf1_S$，$v=|S|\ge1$，写 $X_a=\sum a_i X_i$ 等，令
$$
 \begin{gathered}
   K_{ij}=\langle X_i X_j\rangle,\quad b_i=(Ka)_i,\quad
    A=a^{\mathsf T}K a,\quad
   M_{ij}=\langle X_i W_j X_a W_a\rangle,\\
    H_{ij}=\langle X_i W_i W_j X_a\rangle,\qquad
    q_{ij}=H_{ij}/b_j,\qquad L_i=\sum_{k\in S} K_{ik}^9 .
 \end{gathered}
$$
下文各端点均在 $S$。条件图在 $X,W$ 平面仍有共同正交对称。这里 $K_{ii},b_i$ 严格正。各四点非负可固定平面外分量后用两轴的符号，$M_{ij}$ 留 $X_i^2 W_j^2$ 即严格正。

## 结论

有
$$
 \boxed{\begin{aligned}
       M_{ii}&\ge b_i^4/A,\qquad M_{ij}\ge M_{ii} b_j/(2b_i),\\
       \sum_j H_{ij}&=M_{ii},\qquad
                   H_{ij}\le\min\{b_j/2,2 b_i K_{ij}\},\\
       \sum_{i:q_{ij}>\lambda} L_i^{-1}
                  &\le C\lambda^{-9}\log^{36}(2v/b_j),
                             \qquad 0<\lambda\le1,\\
        \mathbb E L_i &\le C\sum_{k\in S} G_{ik}^3,\qquad
                       G_{ik}=\mathbb E X_i X_k .
 \end{aligned}}                                                       \tag{1}
$$
求和全在 $S$。第三行对每一份记录分别成立，权 $L_i$ 也在同一张图上计算。这里的三次方来自三次谐波。

## 对角的下界

写 $z=X+\mathrm iW$。由平面内配对或旋转，
$$
    \langle z_i^2 \bar z_j\bar z_a\rangle=8H_{ij}
                  =4\langle (X_i^2-W_i^2)X_j X_a\rangle.            \tag{2}
$$
再给定所有点的平面外坐标，用帽号记此时有实际半径的圆周图均值。对整数荷 $2i-u-w,w-u$ 用[双角 Gram 式](../../../ising-to-o-n/work/embedding/charge-axis.md#整数电荷的二次幂下界)，两者和、差的一半分别是 $i-u,i-w$。补回半径，得到
$$
 \widehat{z_i^2\bar z_u\bar z_w}\ \widehat{z_u\bar z_w}
       \ \ge\ (\widehat{z_i\bar z_u}\ \widehat{z_i\bar z_w})^2 .
$$
确实右端在 $i$ 处多两次半径，所有标签按编号计入。对两端求和，Cauchy 得 $\widehat M_{ii}\widehat A\ge\widehat b_i^4$。继而
$b_i^2\le\langle\widehat b_i^2\rangle\le\sqrt{M_{ii}A}$。

由[记录下的两轴比较 (4)](../anisotropy/virtual.md#实场比较及标签)，$bb^{\mathsf T}-M\succeq0$ 且 $H_{ij}\le2 b_i K_{ij}$。这里零场可直接用真实 $X$ 作所引配对标签。二阶主子式及 $1-\sqrt{1-x}\ge x/2$ 给 (1) 的非对角下界。行和由定义即得。

## 固定一列后用正权

固定 $j$。给定除 $X$ 的符号以外的全部自旋数据，因 $X$ 符号是零场铁磁 Ising，
$$
      D_j=\langle X_j X_a\mid |X|,\text{其余轴}\rangle/b_j
           \quad\text{满足}\quad 0\le D_j\le v/b_j,\quad
                            \langle D_j\rangle=1 .
$$
对任意 $c_i\ge0$，用 (2) 得
$$
          2\sum_i c_i q_{ij}=\Big\langle D_j\sum_i c_i(X_i^2-W_i^2)\Big\rangle .
                                                                    \tag{3}
$$
这给 $q_{ij}\le1/2$，并且
$$
      \sum_i c_i q_{ij}
             \le C\log^4(2v/b_j)
                      \left(\sum_{i,k} c_i c_k K_{ik}^2\right)^{1/2}. \tag{4}
$$
给出阶数依赖。在本条件律中，[置换圈 (1)–(2)](../center/cycle.md#一个有限图的系数估计)给任意正偶数 $n$，
$$
       \left\|\sum_i c_i (X_i^2-W_i^2)\right\|_n
          \le C n^4\left(\sum_{i,k} c_i c_k K_{ik}^2\right)^{1/2}.
$$
记录只多出 $Y$ 的实线性场和负二次惩罚，故所用的球面锥源逼近成立。具体地，取任意 $n$ 枚 $Z_l=z_{i_l}$ 或 $\bar z_{i_l}$，$B_{lk}=\langle Z_l Z_k\rangle$。对 $t_l\ge0$ 有 $\langle e^{\sum t_l Z_l}\rangle\le\exp(t^{\mathsf T}Bt/2)$，由所引有限图证明且此时一次项为零。系数非负。按该证明用正数补入 $B$ 并缩放到各行和一，取平方单项的系数上界，给 $2^n e^{n/2}/\prod_l t_l^2$。所取置换的缩放后各元至少 $1/(2n^2)$，撤去补数得
$$
      \langle\prod_l Z_l^2\rangle
          \le (C n^2)^n\sum_{\pi}\prod_l B_{l,\pi(l)} .
$$
不动点的权为零，其余每个圈按 $B_{lk}\le2K_{i_l i_k}$ 取加权矩阵幂迹，付相应幂的 Hilbert–Schmidt 范数。连同 $n!$ 种置换及实部展开仍满足上述四次幂估计。在 (3) 用 Hölder，选 $n$ 为至少 $\log(2v/b_j)$ 的最小正偶数即可。

在 (4) 中将 $c$ 限制于 $q_{ij}>\lambda$，再以权 $c_i c_k$ 对 $K^2$ 用 $9/2$ 次幂的 Jensen，得
$$
      \lambda^9(\sum c_i)^2\le C\log^{36}(2v/b_j)
           \sum_{i,k}c_i c_k K_{ik}^9
        \le C\log^{36}(2v/b_j)\sum_i L_i c_i^2.
$$
在此集上取 $c_i=1/L_i$ 即证第三行。

## 三次谐波

在上面的条件圆周固定实际半径，仍由[整数荷 (2)](../../../ising-to-o-n/work/embedding/charge-axis.md#整数电荷的二次幂下界)有
$\widehat{z_i^3\bar z_k^3}\ge(\widehat{z_i\bar z_k})^9$。先回到记录用 Jensen，再撤去记录，即得
$$
        2^9\mathbb E K_{ik}^9
               \le \mathbb E z_i^3\bar z_k^3\le C G_{ik}^3 .
$$
最后一步用无记录时同一锥源上界，将 $\mathbb E\exp(t(z_i+\bar z_k))\le\exp(2t^2 G_{ik})$ 的六次项在 $t=G_{ik}^{-1/2}$ 处提出。$G_{ik}=0$ 时送 $t\to\infty$。求和给 (1) 末行。
