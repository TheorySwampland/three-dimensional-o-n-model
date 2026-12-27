# 从同一端窗的一访到普通桥的全部时间矩

**研究推导，待复核。** 用[有序三访](ramsey.md)的有限图、两根等强最强空轴、$f,v,r_a,A_a,B$。把 $r_i v_i=0$ 的计时位置删去，在其余位置置
$$
   \nu_i=v_i r_i^2,\quad
   C_{ij}=\max\left\{\frac{A_i(f,j)}{r_i^2 r_j},
                      \frac{A_j(f,i)}{r_j^2 r_i}\right\},\qquad
   \Lambda=\|\operatorname{diag}(\sqrt\nu)\,C\,
                                 \operatorname{diag}(\sqrt\nu)\|_{\rm op}.
$$
矩阵 $C$ 逐项非负、对称，无须半正定。$B=\sum\nu_i>0$，$\Lambda>0$。定义
$$
        R=2+\frac{B\max_{i,j} C_{ij}}{\Lambda},
         \qquad
        \Psi(R)=\exp\sqrt{(\log R)\log(e+\log R)}.
$$
由单个矩阵元，$R\le 2+B/\min\nu_i$。

## 结论

任意实数 $p\ge1$ 有
$$
    \boxed{\quad
        \int T(v)^p\,d\mu_{ff}
             \le c_p\,\Psi(R)^{c_p} B \Lambda^{p-1}.
           \quad}                                                   \tag{1}
$$
$c_p$ 只读阶数。$p=3$ 可用[三访式 (1)](ramsey.md#结论)，其分档步骤容许只要求路径的相邻两段同档，得到更小的代价。本页的固定高阶选取还要求部分不相邻的标记同档。

## 按先后交替指定荷号

取 $p=2m-1\ge3$。用 $P(i_1,\ldots,i_p)$ 表这些位置按时间先后出现的质量，不含各处计时权。设奇数位置为 $a_1,\ldots,a_m$，偶数位置为 $b_1,\ldots,b_{m-1}$。令 $s>0$，若每个奇偶对都有 $C_{a_i b_j}\le s$，则
$$
          P(i_1,\ldots,i_p)
                \le c_p\,s^{p-1}\prod_{l=1}^p r_{i_l}^2 .           \tag{2}
$$
确实在奇数位置用两枚正荷，偶数位置和两枚原外腿用负荷，令
$$
        u=f+\sum_{j=1}^{m-1}\frac{b_j}{s r_{b_j}} .
$$
右端 $b_j$ 代表点窗。逐枚同号偏导的比较如[三次取样 (3)](ramsey.md#指定接法)，现将偏导排成 $m$ 对，依次去掉此前各对，给
$$
       P(i_1,\ldots,i_p)\prod_{j=1}^{m-1}(s r_{b_j})^{-2}
             \le\left\langle\prod_{i=1}^m z_{a_i}^2\,\bar z_u^{\,2m}\right\rangle
             \le (2m)!\prod_{i=1}^m A_{a_i}(u,u).
$$
只在左端保留一种编号的连线，一次停留上有多少个标记都允许。由[一访矩阵](../../../ising-to-o-n/work/non-gaussianity/traceaxis/active.md#一访的矩阵)，在 $A_a(f,\cdot)$ 的零空间上 $A_a$ 半负，故
$$
       A_a(u,u)\le A_a(f,u)^2/r_a^2
                     \le m^2 r_a^2 .
$$
末步用 $A_a(f,b_j)\le s r_a^2 r_{b_j}$。这就得到 (2)。

## 同档的完全子图

取 $H\ge1$，将 $C_{ij}$ 分为首档 $[0,\Lambda/B]$ 和向上每次扩大 $e^H$ 的档，总共 $k\le 2+H^{-1}\log R$ 档。按时间排序的一组标记，若标号之间所有点对都在同一档，就计其质量，含各处的 $v$ 权。称这种质量之和为 $I$。

* 首档在 (2) 用 $s=\Lambda/B$，全部求和至多 $c_p (\Lambda/B)^{p-1} B^p$。
* 其余档用上端 $s$，因每对均有 $s\le e^H C_{ij}$，在 (2) 把 $s^{p-1}$ 控制为
$$
                       e^{(p-1)H}\prod_{l<p} C_{i_l i_{l+1}} .
$$
每组位置最多落在一档。放开所有档的限制再求和得到
$$
            I\le c_p e^{(p-1)H} B \Lambda^{p-1}.
                                                                    \tag{3}
$$
事实上最后一步用的是 $\sqrt\nu$ 与自身之间夹 $p-1$ 次定义 $\Lambda$ 的算子。

任意 $k$ 色边着色的 $n=(2k+2)^{kp+2}$ 点完全图都有 $p$ 点同色完全子图。每步取出一点，保留其邻点中数量最大的一色，至少有余下点数的 $1/k$。由这个初始数目可取 $kp$ 步，取出点中至少 $p$ 个所选颜色相同。允许抽到同一格点多次，每次都是不同图顶点，边由相应的 $C_{ij}$ 定档。

固定一条桥，独立按归一计时抽 $n$ 次，应用上述选取。每组 $p$ 个编号单独按时间排序，用并集界和 (3) 得
$$
     \int T(v)^p\,d\mu_{ff}
          \le p!\binom np I
          \le c_p\exp\{c_p[H+k\log(2+k)]\} B\Lambda^{p-1}.
$$
取 $H=\max(1,\log\Psi(R))$ 得 (1)。其余 $p$ 用一次矩和更高的奇次矩插值。这里不需对 $p\to\infty$ 的常数作任何一致性假设。
