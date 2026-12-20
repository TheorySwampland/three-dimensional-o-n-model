# 多条二边路径的有符号四阶矩阵

**定理。** 设 $N=d+1\ge3$。在有限零场单位球面铁磁图上固定两个不同点 $p,q$。允许任意多条两边路径 $p,i,q$，每个这样的中间点 $i$ 的邻点都在 $\{p,q\}$。允许任意非负直边强度 $J$。若没有其它部分，则对支撑在两个端点和所有中间点上的任意实列 $w$，
$$
       \boxed{\quad
        \operatorname{Cov}\big(C_{pq},|S_w|^2\big)
                       \le\frac2N G_{pw}G_{qw}.
       \quad}                                                        \tag{1}
$$
这里 $C_{ij}=\sigma_i\cdot\sigma_j$，$G_{ij}=\mathbb E C_{ij}$，$S_w=\sum w_i\sigma_i$。还可在各点悬挂只以该点与其余图相交的任意子图，测试包含悬挂图的全部点。只需在悬挂图上先作条件回归，见[单环真键定理](loop-edge.md)。下文给出有额外两端背景时仍可用的一般条件。

(1) 蕴含[两键上下夹逼](../../dimer-hit/direct.md#结论)。若只要求普通两键正关联，[两条二边路径](../../dimer-hit/cubic/parallel.md)的比较可容许更一般的背景权。本页的结论同时约束一个任意大的实对称矩阵，而每个中间点都可以有绕过它的其它路线。

## 条件分布的一个充分条件

给定 $\sigma_p=P,\sigma_q=Q$，写 $x=P\cdot Q$，$a=1+x,\ b=1-x$。设归一化以前的两端角权为 $K(a)$，$H=K'/K$，$x$ 的概率律为 $\mu$，均值为 $g$。假设 $K$ 满足[负号方向](stein-minus.md)的系数条件及[正号方向](stein-plus.md)的 (1) 和单调条件。给定两端的条件律下写
$$
       \mathbb E[S_w\mid P,Q]=A(x)P+B(x)Q,\quad
       V(x)=\operatorname{trVar}(S_w\mid P,Q).
$$
$A,B,V$ 取闭区间上 $C^1$ 的版本。一个足以得到 (1) 的点态条件是
$$
         -V'(x)\ \ge\ \frac d{H(a)}
                      [A'^2+B'^2+2x A'B'] .                         \tag{2}
$$
这个条件对不同内图的并联封闭。事实上并联时 $H,A,B,V$ 都相加，因为给定两端后各图独立，端点测试系数任意拆分即可。在欧氏向量 $A'P+B'Q$ 上用 Cauchy 不等式，分母的 $H$ 也相加。此处只说 (2) 的封闭性，其余核条件可在合并后的图上检验。

为证充分性，设 $Y_\pm=(A\pm B)/\sqrt2$，$e_\pm=(e_p\pm e_q)/\sqrt2$。则
$$
  \mathbb E[|S_w|^2\mid P,Q]=V+aY_+^2+bY_-^2,\quad
  e_+^\mathsf T G w=\mathbb E_\mu a Y_+,\quad
  e_-^\mathsf T G w=\mathbb E_\mu b Y_-.
$$
(2) 方括号是 $a(Y_+')^2+b(Y_-')^2$。于是用 $\mu$ 的 Stein 核 $\tau$ 有
$$
  -\operatorname{Cov}_\mu(x,V)=-\mathbb E_\mu[\tau V']
      \ge \mathbb E_\mu\frac{d\tau}{H}[a(Y_+')^2+b(Y_-')^2].
$$
将右侧分别与两个条件均值平方的协方差合并，使用[正号式 (2)](stein-plus.md)与[负号式 (1)](stein-minus.md)，得到
$$
  -\operatorname{Cov}(C_{pq},|S_w|^2)
       \ge -\frac1N(e_+^\mathsf T G w)^2
                        +\frac1N(e_-^\mathsf T G w)^2 ,
$$
即 (1)。

## 单个中间点

将边强记为 $\alpha,\beta>0$，设
$$
   R=\alpha P+\beta Q,\quad r=|R|,\quad
   r^2=(\alpha-\beta)^2+2\alpha\beta a,\quad
   f_N(r^2)=m(r)/r,
$$
其中 $m(r)$ 为单点在强度 $r$ 下的轴向均值。下标 $N$ 省略时取当前维数。令 $M=m'(r)$。先证明
$$
               d(f-M)^2\le 2r^2 f^2 M .                            \tag{3}
$$
记 $z=r^2$，$D(z)=1/f(z)$，$P_0=D'(z)$。由[球面单点公式](../../dimer-hit/cubic/parallel.md#球面单点函数)，
$$
   2zP_0=z+N D-D^2,\qquad
   2z P_0'=1+(N-2-2D)P_0,\qquad P_0>0 .
$$
又 $M=f-2z f^2 P_0$，所以 (3) 等价于
$$
                       W=D-2zP_0(1+dP_0)\ge0.
$$
在 $z=0$ 处严格正。若有首个正零点，则
$$
 \begin{aligned}
       W'&=-(1+2dP_0)(P_0+2zP_0'),\\
       P_0+2zP_0'&=(1+dP_0)(1-4zP_0^2),\\
       4zP_0^2&=1+\frac{d(d+2)P_0^2}{(1+dP_0)^2}.
 \end{aligned}
$$
后两式将 $D=2zP_0(1+dP_0)$ 代入两个微分式得到。因此 $W'>0$，与首个零点矛盾。故有 (3)。

对于该点的单位系数测试，条件均值为 $f R$，$V=1-m^2$，$H=\alpha\beta f$。于是
$$
     -V'=2\alpha\beta f M,\qquad
     |A'P+B'Q|^2=(\alpha\beta)^2 (f-M)^2/r^2 ,
$$
撇号对 $x$ 而言。故 (2) 正是 (3)。零场强处取光滑极限。乘任意实系数以及另取端点系数都不改变这个结论。直边不增加 (2) 的分子，只使 $H$ 增大。故任意多条这样的路径同时满足 (2)。

## 角核的条件

[球谐端点核](../../longitudinal-zero/terminal.md)已经给出 $K$ 的非负系数及所需的导数对数凹性。还须核对 $H$ 不增、$\sqrt a H$ 不减，以及 $ab H$ 凹。只需对单点的 $H=\alpha\beta f(r^2)$ 逐项证明。第一条由 $P_0>0$。又
$$
   a\,\frac{d}{da}\log H
      =\frac{a\alpha\beta}{r^2}\left(\frac M f-1\right)
                                                     \ge-\frac12,
$$
所以第二条也成立。

最后说明 $f_N(z)$ 是正项 $\mathrm{const}/(z+c)$、$c>0$ 与非负常数之和的局部一致极限。球面单点矩母函数的幂级数直接给出递推
$$
                  f_N(z)=\frac{1}{N+z f_{N+2}(z)} .
$$
例如写 $B_N(r)=\sum_{k\ge0} (r^2/4)^k/[k!(N/2)_k]$，其中 $(N/2)_k$ 是上升阶乘，先用 $B_N'=rB_{N+2}/N$，再用
$B_N=B_{N+2}+z B_{N+4}/[N(N+2)]$ 即得。
在高维尾端以常数 $1/(N+2k)$ 截断该递推。对 $0\le z\le R_0$，每一步从 $n+2$ 到 $n$ 的误差放大率至多 $R_0/n^2$，且 $0<f_n\le1/n$，故收敛。有限次递推保持上述正项形式。若尾端函数为 $h(z)$，则 $n+zh(z)$ 在各个实极点之间递增，在每个极点左侧趋于正无穷，右侧趋于负无穷。所有零点都为负的简单根，由各段单调性、无穷远行为及分子次数可知，故倒数的各极点剩数均正，无穷远处常数项非负。常数输入可直接验证。

因此 $abH$ 是 $a(2-a)$ 和 $a(2-a)/(a+c)$，$c>0$，的非负组合的极限。这些函数在 $[0,2]$ 上都凹，完成证明。最后令边强趋于边界值即可允许零强度。

若另有完全不含测试的两端背景网络，它只在 $H$ 中增加非负项，不影响 (2)。因此只要总的两端核仍满足上述条件，结论保留。这里未证明一般有内部相互作用时的导数比较 (2)。
