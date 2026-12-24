# 中点似然与箭数之差

**研究推导，待复核。** 在[开流的独立抛币](../xy/coin.md)中取指定的中点。这里给出两个上界，分别用单份开流在给定无向重数后的方向均值平方，以及给定半份净次数后总箭数的条件方差。后者是一条差值恒等式。以下暂取普通偶极 $p=x-y$，边强 $J_e$ 有正下界，有限连通铁磁 XY 图。各边强可以不同。

## 位置和记录

写 $f(b)$ 为使用 $J/2$ 的角 Fourier 系数，
$$
   Z_p=\sum_b f(b)f(b-p),\qquad
   G=Z_p/Z_0,\qquad Q_p(b)=f(b)f(b-p)/Z_p .
$$
只用零和整数表。按 $Q_p$ 取 $b$，等于取实际强度 $J$ 的一份双向 Taylor 箭头表，散度给定为 $p$，独立等概率保留每支箭头，记录保留部分的散度。记 $n_e$ 为整份表在底边 $e$ 上的箭头总数，不区分方向。

在只用 $J/2$ 的箭头表上给定散度为 $b$，边上总箭数的均值及协方差记为 $H_e(b),V_{eg}(b)$。置
$$
  L(b)=\log\frac{f(b-p)}{f(b)},\qquad
  S_e(b)=H_e(b-p)-H_e(b).
$$
在 $Q_p$ 下两者均值均为零，由 $b\mapsto p-b$ 即得。对于边 $e$ 的两个有向荷 $\xi=\pm d_e$，
$$
  r_1=\frac{f(b-p-\xi)}{f(b-p)},\qquad
  r_0=\frac{f(b-\xi)}{f(b)},\qquad
  D_e=\frac{J_e}4\sum_{\xi=\pm d_e}
           \mathbb E_{Q_p}(r_1-r_0)\log(r_1/r_0).
$$
$D_e\ge0$。由[局部商比较 (1)](../xy/coin.md#结论)，$D_e$ 与[中点的平方梯度](bridge.md#若只读一个中点)按 $J_e/G$ 乘权并把两向相加以后的量在固定倍数内。所有这些二阶矩有限，因 $L$ 对一次加箭的变化有界，且整份箭数有所有矩。

## 只用指定时刻的三个式子

令 $B_{eg}=\mathbb E_{Q_p} S_e S_g$。取整份表，给各条底边上的副本编号，给定无向重数 $n$，在所有散度为 $p$ 的定向上均匀抽样。记每一副本 $a$ 在其底边上相对于任意参考方向的符号均值为 $j_a(n)$，定义
$$
              U_e=\mathbb E_p\sum_{a:\ e(a)=e}j_a(n)^2 .
$$
这里 $\mathbb E_p$ 表示**一份**开流，未加入另一份无源流。有
$$
 \boxed{\begin{aligned}
   D_e &=-2\mathbb E_{Q_p}L S_e,\\
   B &=\operatorname{diag}(J_e\partial_{J_e}\log G)
               -2\big(\mathbb E_{Q_p}V-\mathbb E_{Q_0}V\big)
                    \preceq\operatorname{diag}(U_e),\\
   \mathbb E_{Q_p}L^2+\sum_e D_e
       &\le C\,\mathbf1^{\mathsf T}B\mathbf1
                        \le C\sum_e U_e .
 \end{aligned}}                                                     \tag{1}
$$
还可逐边用
$$
                    \sum_e D_e^2/U_e\le 4\mathbb E_{Q_p} L^2,
                                                                    \tag{2}
$$
$U_e=0$ 时分子也为零，按零计。$C$ 只依赖边强正下界。第一行和第二行对任意中性 $p$ 成立，若 $p$ 由固定数目的偶极组成，第三行的常数也只需再依赖这个数。

首先 $S_e=(J_e/4)\sum_\xi(r_1-r_0)$，由抹去一支箭头的阶乘得到。把 $(b,\xi)$ 换成 $(b-\xi,-\xi)$，则
$$
 Q_p(b-\xi)=Q_p(b) r_1 r_0,\qquad
 L(b-\xi)=L(b)+\log(r_1/r_0),
$$
两个比值都取倒数。在 $\mathbb E L S_e$ 中取换元前后的平均，即得第一行。

以 $T_e$ 记该底边上舍去的箭头数减保留的箭头数。则
$$
      \mathbb E[T\mid b]=S(b),\qquad
      \operatorname{Cov}(T\mid b)=V(b-p)+V(b).
$$
因为两部分给定 $b$ 后独立，第二份的散度为 $p-b$，倒向不改重数。整份表给定后 $T$ 的协方差是 $\operatorname{diag}(n_e)$，均值为零。因此
$$
       B=\operatorname{diag}(\mathbb E_p n_e)-2\mathbb E_{Q_p} V .
$$
减去 $p=0$ 时的零矩阵，逐边对实际强度作对数导数，就得第二行的等式。

对不等式，给定 $n$ 后任一副本的方向符号记为 $\alpha_a$，以保留为正、舍去为负的抛币符号记为 $\tau_a$。则 $\varepsilon_a=\alpha_a\tau_a$ 给出独立公平符号，与全部 $\alpha$ 独立。给定 $n,\varepsilon$ 已知 $2b-p$，因其正是按 $\varepsilon$ 定向的散度。此时
$$
       \mathbb E[T_e\mid n,\varepsilon]
                        =-\sum_{a:\ e(a)=e}\varepsilon_a j_a(n).
$$
右边全向量的协方差是 $\operatorname{diag}(U_e)$。再投影到 $b$ 给出 (1) 的矩阵上界。用第一行及 Cauchy 于 $S$ 的任意实线性组合，得 (2)。

最后，[给定整份表的抛币方差式 (4)](../xy/coin.md#抛币方差和熵)在中点给出
$$
    \mathbb E_{Q_p} L^2
       \le \frac14\sum_e\frac{J_e}2\sum_\xi
               \mathbb E_{Q_p} r_1 \log^2(r_1/r_0)\le C\sum_e D_e .
$$
因为给定整份表，所有抛币取补使 $L$ 变号，且 $r_1/r_0$ 有一致上下界。再在第一行求和，
$$
       \sum_e D_e\le 2
          \sqrt{\mathbb E_{Q_p} L^2\,\mathbf1^{\mathsf T}B\mathbf1} .
$$
合并证明第三行。这个推导在强度固定的单个中点上完成，没有对时刻或温度作平均。

## 两种不同的方向平方

以 $n'$ 表示一个独立无源实际流的无向重数。若改用 $n+n'$，在这张表上重新计算散度 $p$ 的均匀定向均值，则由[双流单位流](../../../ising-to-o-n/work/infrared/sharpness/flow.md)有
$$
       U'_e=\mathbb E_{p,0}\sum_{a:\ e(a)=e}j_a(n+n')^2
                             = J_e\partial_{J_e}\log G .
$$
总有 $U'_e\le U_e$。事实上给 $n+n'$ 的所有箭头统一随机编号，用两份的真实方向作为第一列，只反转第二份的方向作为另一列。给定总表两列独立均匀，各自散度为 $p$。再披露各编号属于哪一份，第一列在第一份上就有均值 $j_a(n)$，在第二份上均值为零。条件期望的平方和只增。

所以直接以 $U'_e$ 取代 (1) 的 $U_e$ 尚无根据。若能控制
$$
 \sum_e U_e\le C\sum_e U'_e
 \quad\text{或}\quad
 \mathbb E_{Q_0}\mathbf1^{\mathsf T}V\mathbf1-
       \mathbb E_{Q_p}\mathbf1^{\mathsf T}V\mathbf1
                 \le C\sum_e U'_e ,
$$
任一项即足够把 (1) 的末行换成升温对数导数。第二条只看总箭数的条件方差，和[净流协方差](transport.md#中点流的协方差恒等式)所需的条件量不同。此处没有证明这些附加比较。
