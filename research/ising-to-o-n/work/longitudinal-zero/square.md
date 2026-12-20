# 四点双角的矩与二乘二积和式

取[四点图](four.md)的记号，$x=X_{12},y=X_{34}$，$X_{ij}=(1+s_i\cdot s_j)/2$，交叉幂依次为 $a=m_{13},b=m_{14},c=m_{23},d=m_{24}$，$p=a+c,\ q=b+d,\ n=p+q$。原维数记为 $N$，本页的积和式参数为 $\alpha=(N-1)/2$。设
$$
 B(t)=\begin{pmatrix}1&\sqrt t\\ \sqrt t&1\end{pmatrix},
 \qquad M=2\alpha+n,\qquad
 w_m=\frac{(2\alpha+p)_m(2\alpha+q)_m}{m!(\alpha)_m}.
$$
$\nu$ 为 $\mathrm{Beta}(\alpha,\alpha)$ 概率。定义
$$
                  K_m(x)=\int y^m F(x,y)\,d\nu(y).
$$
这里 $F$ 是纯幂交叉边在给定 $x,y$ 后的角平均。$K_m$ 等于给 $34$ 添权 $y^m$ 后，保留 $12$ 的两端角核。

**公式。** 令 $I=(a,c,b,d)$，矩阵 $A[I]$ 表示第 $i$ 行及相应列各重复 $I_i$ 次。则
$$
 \boxed{\quad
 \sum_{m\ge0} w_m K_m(x)t^m
    =\frac{(1-t)^{-M}}{(2\alpha)_p(2\alpha)_q}
         \operatorname{per}_\alpha\big((B(t)\otimes B(x))[I]\big).
 \quad}                                                              \tag{1}
$$
这里 $\operatorname{per}_\alpha A=\sum_{\pi}\alpha^{\#\mathrm{cyc}(\pi)}
\prod_i A_{i,\pi(i)}$。按正整数维球面证明后，两侧固定幂系数均为维数的有理函数，故恒等式也给出[实维四点图](real.md)所需的公式。右边的 $\alpha$ 与实维四点图中由高斯平方半径得到的参数相差 $1/2$。

将交叉幂看作四批标签的数量，每个标签同时有行号 $1,2$ 和列号 $3,4$。对每个置换，跨行箭头数和跨列箭头数各自为偶数，设它们的一半分别为 $l,k$。则 (1) 的积和式中该置换的贡献为 $\alpha^{\#\mathrm{cyc}(\pi)}x^l t^k$。因此 $K_m(x)$ 的普通幂系数均非负。也可写成
$$
  K_m(x)=
   \frac{(M)_m}{m! w_m(2\alpha)_p(2\alpha)_q}
       \sum_{\pi:\ k\le m}
         \alpha^{\#\mathrm{cyc}(\pi)}
         x^l\frac{m^{\underline k}}{(M+m-1)^{\underline k}},
$$
横线表示下降阶乘。

## 两个独立径向量

先取整数 $N\ge3$，固定 $s_1=e,s_2=f$。给 $s_3,s_4$ 配独立的 $\mathrm{Gamma}(2\alpha,1)$ 径向量 $R,S$。取四个小形参 $u,v,h,k_0$，令
$$
 \begin{aligned}
 A&=1-(u+v)/2,& B_0&=(u e+v f)/2,\\
 C&=1-(h+k_0)/2,& D&=(h e+k_0 f)/2,\\
 L&=A^2-|B_0|^2,& L'&=C^2-|D|^2.
 \end{aligned}
$$
用 $B_\alpha(z)=\sum_m z^m/[m!(\alpha)_m]$，考虑
$$
 G=\mathbb E \exp\{R(1-A+B_0\cdot s_3)+S(1-C+D\cdot s_4)\}
                           B_\alpha(t R S X_{34}) .
$$
由径向矩，
$$
 [u^a v^c h^b k_0^d]G
     =\frac{(2\alpha)_p(2\alpha)_q}{a!b!c!d!}
        \sum_{m\ge0}w_m t^m K_m(x).                                  \tag{2}
$$
可先将所有形参取为足够小的非负实数，逐项积分。以下显式式子也给出原点附近的收敛性。

给定 $s_4$，在第一份指数中再加 $\lambda R X_{34}$，按[径向矩母函数](opposite.md#一个两端条件均值)积分，结果为
$$
 [(A-\lambda/2)^2-|B_0+\lambda s_4/2|^2]^{-\alpha}
       =[L-\lambda(A+B_0\cdot s_4)]^{-\alpha}.
$$
取 $\lambda=0$ 处的 $m$ 次导数，即多乘 $(R X_{34})^m$ 后的积分。故 $B_\alpha$ 的分母中 $(\alpha)_m$ 被消去，求和给出
$$
     G=L^{-\alpha}
         \mathbb E\exp\{S(1-C+D\cdot s_4)+tS(A+B_0\cdot s_4)/L\}
       =[L L'-2t(AC+B_0\cdot D)+t^2]^{-\alpha}.                       \tag{3}
$$

## 行列式

令 $U=\operatorname{diag}(u,v),\ V=\operatorname{diag}(h,k_0)$。则
$$
 \begin{aligned}
 L L'-2t(AC+B_0\cdot D)+t^2
 &=\det\begin{pmatrix}
          I-B(x)U &-\sqrt t\, I\\
          -\sqrt t\,I & I-B(x)V
        \end{pmatrix}\\
 &=(1-t)^2\det\left(I-\frac{B(t)\otimes B(x)}{1-t}
                            \operatorname{diag}(u,v,h,k_0)\right).
 \end{aligned}
$$
第一式可把块行列式化为 $\det((I-B(x)U)(I-B(x)V)-t I)$。两个因子的行列式分别为 $L,L'$，乘积的迹为 $2-u-v-h-k_0+uh+vk_0+x(uk_0+vh)$。第二式提出四形参为零时的矩阵即得。

将第二式代入 (3)，用[圈展开](../continuity/permanent.md#从键到半径再到矩)提取四个形参的指定次数，得到
$$
 [u^a v^c h^b k_0^d]G
    =\frac{(1-t)^{-M}}{a!b!c!d!}
                       \operatorname{per}_\alpha((B(t)\otimes B(x))[I]).
$$
与 (2) 比较证明 (1)。

尽管每个置换都给正权，跨行次数与跨列次数构成的系数表未必二阶全正。例如 $\alpha=1$ 且四个重数全为一时，积和式为
$$
      (1+x)^2(1+t)^2+8xt .
$$
取 $t$ 的零次、一次和 $x$ 的一次、二次，子式为 $2\cdot2-1\cdot12=-8$。双角核的二阶全正性在[同阶分解](four.md)中使用的是另一组多项式基。
