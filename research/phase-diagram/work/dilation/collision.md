# 两次抽取端点的同址概率与真实温导数

研究推导，待复核。用[正中心估计](compass.md)的三维最近邻周期记号，$N\ge3$。本页把原温度下的一次导数改写成同一份随机矩阵样本的两个量。两份端点先抽到 $i,j$，再问各自的另一端落在同一个位置的概率。比较 $i=j$ 与 $i\sim j$ 时有一项可单独计正号。

## 一份随机矩阵

写 $X=\chi_L$ 为点积磁化率，$G_{ij}=\langle s_i\cdot s_j\rangle$，
$z_i=s_i^1+\mathrm i s_i^2$，$S=\sum_i z_i$，
$\Lambda=\langle |S|^4\rangle$，$\lambda=(N-2)/(2N)$。取[任意图两份行列式 (1)](../inequality/frame.md#结论)的秩二情形。复坐标的常数归一在比值中约去。每个样本有
$$
    a_i\ge0,\qquad |\xi_i|\le1,\qquad
    \sum_i a_i=1,\qquad\sum_i a_i\xi_i=0.
$$
$\xi_i$ 可取在 $\mathbb R^5$，$N\ge4$ 时可取在 $\mathbb R^3$，$N\ge6$ 时还可取在 $\mathbb R^2$。事实上写
$$
             M_i=a_i\begin{pmatrix}1+x_i&y_i\\
                                      \bar y_i&1-x_i\end{pmatrix},
        \qquad \xi_i=(x_i,y_i)
$$
并把四元数、复数或实数 $y_i$ 写成实向量，$a_i=0$ 时取 $\xi_i=0$。可将样本律按格对称性平均。定义
$$
   B_{ij}=a_i a_j(1-\xi_i\cdot\xi_j),\quad
   p_i(k)=a_k(1-\xi_i\cdot\xi_k),\quad
   \tau=\sum_i B_{ii}.
$$
$B$ 是一份有序端点对的概率表，行和为 $a$，$p_i$ 是首端为 $i$ 时另一端的位置分布。在样本上再抽两份条件独立端点对。由行列式的系数极化，有
$$
    \boxed{\quad \Lambda\,\mathbb E B_{ij} B_{kl}
                         =\langle z_i z_j\bar z_k\bar z_l\rangle .
          \quad}                                                     \tag{1}
$$
例如 $\Lambda\,\mathbb E B_{ij}=\langle z_i z_j\bar S^2\rangle=:n_{ij}$，而 $\Lambda\,\mathbb E a_i a_j=\langle z_i S\bar z_j\bar S\rangle$。这里不要求样本律唯一，也不对它求导。

## 对角收缩

任意 $i,j,k$ 有
$$
 \boxed{\begin{aligned}
      \Lambda\,\mathbb E B_{ik} B_{jk}
                  &=\frac4{N^2}G_{ij}+\lambda\Lambda\,\mathbb E B_{ij}B_{kk},\\
      \Lambda\,\mathbb E a_i a_j
                  &=\frac4{N^2}\left[VX G_{ij}+C_{ij}\right]
                                         +\lambda n_{ij},\\
        C_{ij}&=\operatorname{Cov}(s_i\cdot s_j,|\textstyle\sum_l s_l|^2).
   \end{aligned}}                                                    \tag{2}
$$
前式在 **每个固定位置 $k$** 分别成立。两式均来自[四阶张量 (4)](compass.md#以原点与全盒作两个端窗)，分别让另两枚标签同在 $k$ 及同取全一表。尤其前式用到单点自旋长度固定。$C_{ii}=0$，在每条近邻键上 $C_{ij}=X'/3$。

给样本定义
$$
   R_{ij}=1-X\sum_k p_i(k)p_j(k)
                 -\lambda(1-X\tau)(1-\xi_i\cdot\xi_j),\qquad
   R_i=R_{ii}.
$$
$R$ 中的和正是已经指定两个首端后的同址概率。第一式对 $k$ 求和再乘 $X$，从第二式减去，得
$$
              \Lambda\,\mathbb E a_i a_j R_{ij}=\frac4{N^2}C_{ij}.
                                                                    \tag{3}
$$
特别地，在样本律乘 $a_i^2$ 再归一后，$R_i$ 的期望恰好为零。$-\lambda(1-X\tau)(1-|\xi_i|^2)$ 是这一精确中心化的修正。

## 近邻差的平方

令 $o$ 为原点，$j$ 为任一近邻，
$$
           \ell_o=\frac1{6a_o}\sum_{l\sim o}a_l ,
$$
零分母时取零。用 $\mathbb E_o$ 表示按 $a_o^2$ 重权再归一的期望。对真实温度导数，
$$
 \boxed{\begin{aligned}
 \frac{4X'}{3N^2\Lambda}
    ={}&(\mathbb E a_o^2)\operatorname{Cov}_o(R_o,\ell_o)\\
       &+\frac X2\,\mathbb E a_o a_j
            \left[\sum_k(p_o(k)-p_j(k))^2
                           +\lambda\tau|\xi_o-\xi_j|^2\right]\\
       &-\frac\lambda2\,\mathbb E a_o a_j|\xi_o-\xi_j|^2 .
 \end{aligned}}                                                     \tag{4}
$$
这只用 $R_{oj}-(R_o+R_j)/2$ 的差平方展开，及 (3) 的两处用法。每次出现 $\mathbb E a_o a_j[\cdots]$ 时取的是整个乘积的期望。首项是普通局部端点比的协方差，其符号未定。

最后一行的绝对值乘 $\Lambda$ 至多 $\lambda n_{oj}$，因为
$$
     1-\xi_o\cdot\xi_j=
       \tfrac12\left[ (1-|\xi_o|^2)+(1-|\xi_j|^2)
                                      +|\xi_o-\xi_j|^2\right].
$$
另两项还给
$$
        \Lambda\,\mathbb E a_o a_j
                    \left(\sum_k|p_o(k)-p_j(k)|\right)^2
                            \le 2 n_{oj}.                            \tag{5}
$$
确实总变差和至多 $|\xi_o-\xi_j|$。又 $n_{oj}\le 2(2X/N)^2$，由[同号源比较](../doubling/charge.md#均匀两枚端点标签)。所以若沿正紧温区间的一列周期有 $-X'/X^2\to+\infty$，则必须有
$$
        \boxed{\qquad
          -\frac V X\,\operatorname{Cov}_o(R_o,\ell_o)\to+\infty .
             \qquad}                                                \tag{6}
$$
用 (2) 的 $i=j=o$ 知 $\Lambda\,\mathbb E a_o^2\asymp_N VX$，因 $X\le V$。关于所用权的分母还有 $\mathbb E_o\ell_o^2\le1$，而
$\mathbb E_o\ell_o=g+O_N(X/V)$，前式由 Jensen 及平移，后式用 (2)。这里 (5) 没有给第二行中的 $X$ 因子，故不能用它直接得到正向温导数上界。

## 所有位移同时读出

对于不一定相邻的 $i,j$，设 $\mathbb Q_{ij}$ 是样本律乘 $a_i a_j$ 再归一后的律。$G_{ij}>0$ 时分母正。由 (2)–(3)，
$$
 \begin{aligned}
  \frac4{N^2}C_{ij}
      ={}&\Lambda\,(\mathbb E a_i a_j)
               \left[1-X\,\mathbb E_{\mathbb Q_{ij}}
                           \sum_k p_i(k)p_j(k)\right]
                 -\lambda n_{ij}
            +\lambda X\sum_k\langle z_i z_j\bar z_k^2\rangle .
 \end{aligned}                                                       \tag{7}
$$
第二行两项分别不超过 $C_N X^2$，因为对任意 $k$，
$0\le\langle z_i z_j\bar z_k^2\rangle\le 2G^z_{ik}G^z_{jk}$，其中 $G^z=2G/N$。这是[同号两枚标签](../doubling/twin.md#结论)给非负窗的上界，交换两荷后仍可用。对 $k$ 求和，用 $G_{jk}\le1$ 即可。因而 (7) 右端的首项也给出对单个虚边温导数的双侧检验。$i=j$ 时这份权下的同址概率为 $1/X+O_N(1/V)$。

(4)–(7) 关注真实增温与两份条件端点分布的关系。尚未控制 (6) 的协方差，也未从单点自旋长度固定推出 (7) 中不同首端时的同址概率足够接近对角情形。
