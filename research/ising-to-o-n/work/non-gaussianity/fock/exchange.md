# 边缘每次多出一份独立乘积时的正性

**研究推导，待复核。** 以下是一个交换性引理。应用于[首达后另开的普通桥](drift.md)时，所观察的桥用裸测度，多出来的独立乘积来自保留活动端续走权的测度。这里只要求有限正测度，不要求它们给出同一无限列的边缘。

## 一份二次型

设 $Q$ 是某一可测空间上的概率，$M,c\ge0$。每个 $n\ge0$ 给一份 $n$ 个坐标上的置换对称有限正测度 $\Lambda_n$，满足
$$
       \Lambda_0=M,\qquad
            \Lambda_{n+1}|_{1,\ldots,n}=\Lambda_n+cQ^{\otimes n}.
                                                                    \tag{1}
$$
用 $Q,\Lambda_1$ 都有任意有限阶绝对矩的实函数，写 $h=H-QH$。对中心化函数定义
$$
        b_j(h_1,\ldots,h_j)
                =\int\prod_{i=1}^j h_i(x_i)\,d\Lambda_j .
$$
每个 $j\ge1$ 的积分在任意更长表上有相同值。记 $b_j(h)$ 为全部位置取同一 $h$。则
$$
 \boxed{\quad b_2(h)\ge0,\qquad
         b_2(h)=0\ \Longrightarrow\
         b_j(h,h_2,\ldots,h_j)=0
                   \quad(j\ge2).\quad}                              \tag{2}
$$
对满足 $b_2(h)=0$ 的 $H\ge0$ 有
$$
       \boxed{\quad
          \Lambda_1 H\ge M QH,\qquad
            c=0\ \Longrightarrow\ \Lambda_1H=M QH .
           \quad}                                                   \tag{3}
$$
$QH=0$ 时第一项按正性。仅以经验均值的方差作下界一般只能得到 $b_2(h)\ge-cQ(h^2)$，故 (2) 另需一个步骤。

## 只看一个有界函数

先设 $|h|\le1$。对 $n$ 个坐标记 $A_n=n^{-1}\sum_i h(x_i)$。由 (1)，
$$
 \begin{aligned}
       \Lambda_n A_n^2 &\longrightarrow b_2(h)+c Q(h^2),\\
       \Lambda_n A_n^p &\longrightarrow b_p(h) \qquad (p\ge3).
 \end{aligned}                                                       \tag{4}
$$
展开时指标全异给所写的 $b_p$。只有 $l<p$ 个不同指标的项，组合因子 $O_p(n^{l-p})$，边缘为 $\Lambda_l+(n-l)c Q^{\otimes l}$。乘积测度中只要某指标出现一次即为零，全部重复则 $l\le p/2$，只有 $p=2$ 时留下所写项。此证也适用于任意有限阶矩的函数，允许各槽用不同中心化函数。

沿子列将 $A_n^2d\Lambda_n$ 按 $A_n$ 推到 $[-1,1]$，取弱极限 $\eta$。记 $\eta_*$ 为去掉零点的部分，$\beta=\eta\{0\}-cQ(h^2)$，则
$$
         b_2(h)=\beta+\|\eta_*\|,\qquad
             b_j(h)=\int x^{j-2}d\eta_*(x) \quad(j\ge3).            \tag{5}
$$
下面证 $0\le\beta\le 2c$。

给定 $n$ 个坐标后，独立抽取值为 $\pm1$ 的变量 $\xi_i$，均值各为 $h(x_i)$。用 $\Lambda_n/n$ 及这份抽样核计算 $n^{-1/2}\sum_i\xi_i$ 的 Fourier 变换。令 $u=\cos(t/\sqrt n),\,v=\mathrm i\sin(t/\sqrt n)$。由 (1)、(5)，该变换为
$$
   (M/n+c)u^n + b_1(h) u^{n-1}v
    +\frac{\binom n2}n\,\beta u^{n-2}v^2
    +\int\frac{(u+vx)^n-u^n-nu^{n-1}vx}{nx^2}\,d\eta_*(x).
$$
因为 $|u+vx|\le1$，被积函数按二阶 Taylor 余项至多 $t^2/2$，又在每个 $x\ne0$ 趋于零。极限遂为
$$
                       (c-\beta t^2/2)\,e^{-t^2/2}.
$$
它对应的测度相对标准正态有密度 $c+\beta(s^2-1)/2$。该密度必须非负，例如将上式与光滑紧支非负函数的 Fourier 反变换配对，使用 $\sup_n(M/n+c)<\infty$ 即得。因此 $0\le\beta\le 2c$。结合 (5) 得 $b_2(h)\ge0$ 和 $0\le b_4(h)\le b_2(h)$。

## 无界函数和混合项

对任一中心化 $h$，先截在 $[-L,L]$，减去截后 $Q$ 均值得到 $h_L$。由 (1) 的单坐标边缘和 Hölder，固定 $j$ 的 $b_j(h_L)-b_j(h)$ 在 $L\to\infty$ 时快于任意预定的负幂趋零。故 $b_2$ 仍半正定。如果 $b_2(h)=0$，则
$$
                  0\le b_4(h_L)\le 4L^2 b_2(h_L)\to0 .
$$
由此 $b_4(h)=0$，再由 (4) 得 $\Lambda_n A_n(h)^4\to0$，其中 $A_n(h)$ 表该函数的经验均值。$j=2$ 的混合项按二次型 Cauchy 为零。若 $j\ge3$，用 (4) 的混合式，
$$
 b_j(h,h_2,\ldots,h_j)
       =\lim_n\Lambda_n\left[A_n(h)A_n(h_2)\cdots A_n(h_j)\right]=0 .
$$
确实前两项的乘积在 $\Lambda_n$ 的二阶范数趋零，其余乘积的二阶范数有界，都用偶次矩即可。这证明 (2)。

若 $QH>0$，以 $H=QH+h$ 对所有坐标作乘积，则 (2) 给出
$$
       0\le \Lambda_n\prod_{i=1}^n\frac{H(x_i)}{QH}
                   =M+n\left(c+\frac{b_1(h)}{QH}\right).
$$
令 $n\to\infty$ 即得 (3) 的不等式。若 $c=0$，(4) 给 $\Lambda_n A_n^2\to0$，总质量固定，故 $b_1(h)=0$，无需 $QH>0$。

最后，若 (1) 对一份附加筛选及其补集分别成立，两个 $c$ 可以不同，则只要总表的 $b_2(h)=0$，每个筛选的 $b_2(h)$ 都为零。后文用这一点保留先前整条桥的任意微观记录。
