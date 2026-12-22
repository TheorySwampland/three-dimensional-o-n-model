# 少数公共向量生成的相互作用

**研究推导，待复核。** 对[两横轴的方差问题 (4)](../longitudinal/variance.md#一个有限图判据)，下文给出一个不限制点数、场强或耦合强度的有限图情形。这里小秩指消去独立自旋以前需要的公共向量数，与[高斯积和](../longitudinal/gram.md)中的重复槽数无关。

## 结论

固定 $N\ge3$，$m=N-1$。有限图上取单位球面自旋，作用为
$$
      \sum_{i<j}J_{ij}s_i\cdot s_j+\sum_i h_i X_i ,
$$
$X,Y,Z$ 为两两正交的实坐标，系数允许任意实数。给定顶点集 $C$，$I$ 为其补。假设存在 $\ell_i\in\mathbb R^k$ 使
$$
     J_{ij}=\ell_i\cdot\ell_j\qquad (i,j\in I,\ i\ne j),
     \qquad r=|C|+k\le N-2 .
$$
含 $C$ 中顶点的边没有限制。对任意实表 $v$，令
$A=\sum v_iY_i^2,\ B=\sum v_i Z_i^2$。则
$$
 \boxed{\quad
      \operatorname{Var}(A+B)\le
      \left(1+\frac2N+\frac{r(m-1)(m+2)}{m(m-r)}\right)
                                 \operatorname{Var}(A-B).
       \quad}                                                       \tag{1}
$$
特别地，$N=3$ 时任意星形图和任意 $J_{ij}=\ell_i\ell_j$ 的图都可取常数 $11/3$。对不相交的分量可分别使用 (1) 后取最大常数。这里没有证明常数一，也没有覆盖三维方盒。

## 一点的两种横向读数

记 $z_d(s)$ 为 $d$ 维球面单点在长度平方 $s$ 的实外场下的配分函数。设
$$
       f_d=2z_d'/z_d,\qquad
       f=f_N,\quad c=f f_{N+2},\quad
       d_3=c f_{N+4},\quad d_4=d_3 f_{N+6}.
$$
四项 $f,c,d_3,d_4$ 分别是 $2^j z_N^{(j)}/z_N$，这由
$$
       z_d(s)=\sum_{j\ge0}
           \frac{s^j}{2^j j!\,d(d+2)\cdots(d+2j-2)}
$$
直接可见。$f_d$ 是以上述各项为权的 $1/(d+2j)$ 的平均，故在 $s\ge0$ 递减。由
$2 f_d'=f_d(f_{d+2}-f_d)$ 得 $f_{d+2}\le f_d$。再由
$d f_d+s f_d f_{d+2}=1$ 得
$$
   1\le\frac f{f_{N+2}}=
       \frac{N+2+s f_{N+4}}{N+s f_{N+2}}\le1+\frac2N,\qquad
              0\le\delta:=f^2-c\le\frac2N c .                      \tag{2}
$$

在单点场 $H$ 下写 $s=|H|^2$，$b=|H_\perp|^2$，垂直于 $X$ 的投影用 $\perp$ 表示。直接对场求导，
$$
 \begin{aligned}
 E_H[Y^2]&=f+cH_Y^2,\\
 \operatorname{Cov}_H(Y^2,Z^2)
   &=-\delta+(d_3-fc)(H_Y^2+H_Z^2)+(d_4-c^2)H_Y^2H_Z^2\le0 ,\\
 \operatorname{Var}_H(Y^2-Z^2)
   &=4c+4d_3(H_Y^2+H_Z^2)-(c^2-d_4)(H_Y^2-H_Z^2)^2 .
 \end{aligned}                                                       \tag{3}
$$
只在单点条件分布使用第二式。将 $H_\perp$ 的方向按横向球面平均，最后一行成为
$$
       4c+\frac{4b}m\left(2d_3-\frac{(c^2-d_4)b}{m+2}\right)
                \ge4c .
$$
因为 $sc=1-Nf\le1$ 和 $s d_4=c-(N+4)d_3$ 给
$s(c^2-d_4)\le(N+4)d_3$，而 $2(m+2)\ge N+4$。

## 公共向量的 Gram 变量

取 $r$ 个公共向量 $u_a$。前 $|C|$ 个是 $C$ 上自旋，其余是 $k$ 个标准 $N$ 维实高斯。对 $i\in I$ 置
$$
     H_i=h_i e_X+\sum_{a=1}^r L_{ia}u_a,\qquad
     L_i=((J_{ia})_{a\in C},\,\ell_i).
$$
只保留 $C$ 内的边和场，再加 $\sum_{i\in I}H_i\cdot s_i$。积分高斯得到原作用，差一个与自旋无关的常数。给定 $u$，$I$ 中各点独立。

写 $x_a=u_a\cdot e_X,\ S_{ab}=u_a\cdot u_b,\ W=S-xx^{\mathsf T}$。给定 $x,S$ 后，所有横向向量只剩一次共同的均匀转动。积分 $I$ 中的自旋以后，$x,S$ 的密度为
$$
       \mathrm{const}\cdot e^{\mathcal L(x,S)}
          \det(W)^{(m-r-1)/2}\prod_{i\in I} z_N(s_i),
       \qquad s_i=h_i^2+2h_i L_i x+L_i S L_i^{\mathsf T},           \tag{4}
$$
其中此处的 $s_i$ 表场长度平方。$\mathcal L$ 为仿射函数，来自 $C$ 内的边和场及高斯密度。参考测度是 $S_{aa}=1$（$a\in C$）下的平直体积，域为 $W>0$。确实，对横向向量依次取其在已有向量张成空间的内积和剩余长度平方。加入第 $j$ 个向量时，前一 Gram 行列式给负二分之一次幂，剩余长度平方给 $(m-j-1)/2$ 次幂，后者的底数正是相邻两 Gram 行列式的比。相乘即得 (4)，而硬球约束只固定相应对角元。

置 $F=\sum_{i\in I}v_i f(s_i)$。有
$$
                 \operatorname{Var}F\le
                      E\sum_{i\in I} v_i^2\delta(s_i).              \tag{5}
$$
为证此式，将 (4) 右端的 $z_N(s_i)$ 改为 $z_N(s_i+2t v_i)$，暂不归一。对数在 $t,x,S$ 上联合凹。确实 $s_i$ 对 $x,S$ 仿射，$\log z_N$ 凹，且 $f_N'(0)<0$，可将正性和对数凹性延至一小段负轴，故 $t$ 可在零两侧变化。$W>0$ 等价于
$\left(\begin{smallmatrix}1&x^{\mathsf T}\\x&S\end{smallmatrix}\right)>0$，
其行列式是 $\det W$，而幂次非负。用 Prékopa 定理积分 $x,S$，对所得积分的对数在零处求二阶导数，正是 $\operatorname{Var}F-E\sum v_i^2\delta(s_i)\le0$。有限图上高斯衰减保证可以求导。若 $r=0$，$F$ 本身为常数。

## 只余一个秩亏的横向矩阵

给定 $u$，$A,B$ 的均值分别为 $F+M_{YY}, F+M_{ZZ}$，其中
$$
   M=\sum_{a\in C} v_a u_{a,\perp}u_{a,\perp}^{\mathsf T}
        +\sum_{i\in I} v_i c(s_i)H_{i,\perp}H_{i,\perp}^{\mathsf T}.
$$
记 $L=E\operatorname{Var}(A-B\mid u)$，$D=E(M_{YY}-M_{ZZ})^2$。由 (2)、(3)、(5) 和条件独立性，
$$
 \begin{aligned}
  \operatorname{Var}(A-B)&=L+D,\qquad
  E\operatorname{Var}(A+B\mid u)\le L,\\
  L&\ge4 E\sum_{i\in I}v_i^2 c(s_i),\qquad
                      4\operatorname{Var}F\le(2/N)L .
 \end{aligned}                                                       \tag{6}
$$
在给定 $x,S$ 后，按共同转动的对角元交换性及其和不变，
$$
 \begin{aligned}
 E\operatorname{Var}(M_{YY}+M_{ZZ}\mid x,S)&=(1-2/m)D,\\
 D&=\frac{4}{(m-1)(m+2)}
       E\left[\operatorname{tr}(M^2)-(\operatorname{tr}M)^2/m\right].
 \end{aligned}
$$
第二式只需对一个均匀单位向量的二次型算方差，再用对角和固定。$M$ 的像在 $r$ 个公共横向向量的张成空间内，故
$(\operatorname{tr}M)^2\le r\operatorname{tr}(M^2)$，允许有号权。于是
$$
       4\operatorname{Var}(\operatorname{tr}M/m)
          \le \frac{r(m-1)(m+2)}{m(m-r)}D .
$$
最后 $\operatorname{Var}(A+B)$ 至多是
$L+(1-2/m)D+4\operatorname{Var}(F+\operatorname{tr}M/m)$。
对最后一项先用标准差的三角不等式，再用二元 Cauchy，得到 (1)。

这里两次使用了维数。$r\le m-1$ 保证 (4) 中体积幂次非负，也保证横向无迹部分能支付横向迹。第二处若只有满秩矩阵，哪怕 $M$ 非负，也可能正比单位阵。
