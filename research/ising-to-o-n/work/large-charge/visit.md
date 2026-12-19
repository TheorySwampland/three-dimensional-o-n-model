# 桥上的有序访问矩与点态衰减

取[自由柱](passage.md)的 $\beta_\chi$、自由侧壁 $B_R=[-4R,4R]^2$、零场。全格自由态点积记为 $G_\infty$。本页首先证明桥上一个**无条件**的有序访问矩估计 (5)。其用途之一是当全格二点有较快衰减时，能隙下界相应增强。下列幂律只作假设，
$$
 G_\infty(x)\le C_\alpha(1+|x|_\infty)^{-2+\alpha},\qquad
        1/2\le\alpha<1.                                                  \tag{1}
$$
对 $1/2<\alpha<1$ 有
$$
 \boxed{\displaystyle E_q(R)\ge c_\alpha |q| R^{-\nu(\alpha)},\qquad
 \nu(\alpha)=\frac{2-\alpha/(6\alpha-2)}{2-\alpha}.}                       \tag{2}
$$
在 $\alpha=1/2$ 有
$$
 \boxed{\displaystyle E_q(R)\ge
          \frac{c|q|}{R(\log(2R))^{4/3}}.}                              \tag{3}
$$
常数允许依赖 (1)，对 $q,R$ 一致。这里没有假定正场状态方程。对 $\alpha$ 接近一的情形，应与[无条件界](scale.md)取优。式 (2) 与 (3) 的荷依赖仍只来自凸性。

## 改换终点的比值

沿用[首达证明](passage.md)中 $m=E_1(R)$，一荷首投影 $a_x>0$，$a_*=\max_x a_x$，$S=\sum a_x^2\ge c$，$B=|B_R|a_*^2\ge S$。在有限自由柱从 $u=(-N,o)$ 出发，以 $v=(N,o)$ 作为终点的开路律归一化。首次抵达零层的步记作 $\tau$，抵达位置为 $i$。记第 $n$ 步在当前位置 $z_n$、尚未取新标记时的削弱参数为 $p^n$，此时已知信息为 $\mathcal F_n$。按[共同前段 (3)](passage.md)，置
$$
 U_w(p,z)=p_w G_p(z,w),\quad L=2e^{-mN}a_o a_*,\qquad
 \ell_n=U_v(p^n,z_n)/L .
$$
固定 $R$，取 $N$ 足够大，再取柱两端足够远。则 $n\le\tau$ 时 $0<\ell_n\le1$ 几乎处处，由[远端因子 (8)](passage.md)及零场单调性。以下只对到达过的步骤计数。

对 $f_y=d(y)^{-1/2}$，$d(y)=1+\operatorname{dist}_\infty(y,\partial B_R)$，取
$U_f=\sum_{y\text{ 在零层}} f_y U_y$。直至 $\tau$，
$$
 U_f(p^n,z_n)/U_v(p^n,z_n)
$$
是非负鞅。事实上 $n<\tau$ 时两个递推都没有局部停止项，向下一步的桥转移概率正是共同跳步权乘后一个 $U_v$ 再除以当前 $U_v$。由首投影，初值乘 $L$ 至多为 $C a_* \sum_y f_y a_y$。非负鞅最大不等式（先停在有界步数再取极限）给出概率至少 $7/8$ 的事件，其上
$$
 U_f(p^n,z_n)\le C\,\ell_n a_*\sum_y f_y a_y\qquad(0\le n\le\tau).       \tag{4}
$$

## 有序时刻的条件矩

记 $X_s=\sum_{|x|_\infty\le s}G_\infty(x)$。对任意半径 $d\ge1$ 的最大模球 $D$，从球内时刻 $n<\tau$ 出发，有
$$
 \boxed{\displaystyle
 \mathbb E\left[
  \sum_{\substack{n<j_1<\cdots<j_p<\tau\\ z_{j_1},\ldots,z_{j_p}\in D}}
      \prod_{l=1}^p\ell_{j_l}\ \middle|\ \mathcal F_n\right]
 \le\frac{(C X_{2d})^p}{\ell_n}\qquad (p\ge1).}                          \tag{5}
$$
球心和半径可以按 $\mathcal F_n$ 选择。

先不加权，计入球内所有未来访问的条件期望至多 $C X_{2d}/\ell_n$。具体地，对位置 $w\in D$，每个这样的前段在 $w$ 的桥后缀为 $U_v(p^j,w)\le C p^j_w L$。这是因为 $w$ 的时间坐标为负，按[访问估计 (4)](passage.md)的证明可先提取 $p^j_w$，再用到远端的无限柱上界。恰在 $w$ 停止的局部权至少为 $c p^j_w$。改换终点，所有前段乘此局部权的和至多为 $U_w(p^n,z_n)$，再除以原条件归一化 $L\ell_n$，对 $w$ 求和即得。这里从当前参数 $p^n$ 继续，不能重置已削弱的边。这样 $p=1$ 成立。对更高阶，给定第一次选中时刻 $j_1$ 的信息，余下有序和的界含 $1/\ell_{j_1}$，恰好由本次权重抵消。再用不加权的期望界即得 (5)。

设 $D_r(i)$ 为以未来首达点 $i$ 为心的半径 $r$ 球，$V_r=\sum_{n<\tau,\ z_n\in D_r(i)}\ell_n$。有
$$
 \mathbb E V_r\le C X_{4r}
        \big[1+\log_+(S r/X_{4r})\big] \qquad(r\ge1).                     \tag{6}
$$
此式对任何预先给定的有限个 $r$ 同时成立，选取 $N$ 和有限柱大小可依赖这些半径。证明如下。称 $n<\tau$ 且距零层至多 $r$ 的时刻为候选。按[长柱投影 (4)–(5)](passage.md)，候选总数期望至多 $C S r$。令 $r$ 为整数即可。若 $D_r(i)$ 曾被访问，则从其中第一次访问起，所有计入的点都在该候选位置 $z_n$ 的 $2r$ 球内。于是对 $t>0$，
$$
 e^{t V_r}-1
 \le\sum_{n\ {\rm 候选}}(e^{t\ell_n}-1)
          \prod_{\substack{n<j<\tau\\ |z_j-z_n|_\infty\le2r}} e^{t\ell_j}.
$$
这里用的是把 $D_r(i)$ 内诸因子乘积减一按**首个被选因子**展开，每个较早时刻的候选条件均可由当时信息判定。取 $t=c/X_{4r}$。由 $e^{t\ell}-1\le2t\ell$，把后续乘积展开后用 (5) 的几何级数求和，单个候选的右侧条件期望至多 $C t$。因此 $\mathbb E e^{t V_r}\le 1+C t S r$，用 Jensen 即得 (6)。这一做法无需将随机首达点作为事先的条件，也无需按 $\ell$ 分层再作并界。

## 求和与能量

在 (1) 下有 $X_{4r}\le C_\alpha r^{1+\alpha}$。因 $x[1+\log_+(a/x)]$ 随 $x$ 不减，(6) 对每个二进半径 $r$ 给出
$$
 \mathbb E V_r\le C_\alpha r^{1+\alpha}
             [1+\log_+(S/r^\alpha)] .
$$
取二进数 $b\asymp \max(1,S^{1/\alpha})$。先求半径至 $b$ 的二进壳，得到
$$
 \mathbb E\sum_{n<\tau,\ |z_n-i|_\infty\le b}
             \ell_n G_\infty(z_n-i)
 \le C_\alpha\sum_{r\le b,\ r\ {\rm 二进}}
         r^{2\alpha-1}[1+\log_+(S/r^\alpha)] .
$$
当 $\alpha>1/2$ 时右端至多 $C_\alpha S^{2-1/\alpha}$，端点 $\alpha=1/2$ 时至多 $C\log^2(2+S)$。其余部分在长柱极限的期望上极限至多
$$
 C_\alpha S\sum_{k\ge1}\max(b,k)^{-2+\alpha}
 \le C_\alpha S b^{-1+\alpha}.
$$
这里丢掉 $\ell_n$，只计距零层 $k$ 的访问，按[可和支配 (5)](passage.md)即可，因 $\alpha<1$。所有上极限都先穷竭柱长，再在固定 $R$ 时送 $N$ 到无穷。

取同时满足 (4) 和上述总和的常数倍上界的记录，其存在性由 Markov 不等式保证。用[单点删减 (3)](deletion.md)沿此记录求和。因零层在 $\tau$ 之前未动，首达点的原始加权读数由[侧壁距离权](profile.md)至少为 $c$。于是
$$
 c\le C a_*\Big(\sum_y f_y a_y\Big)
          \Big(1+\sum_{n<\tau}\ell_n G_\infty(z_n-i)\Big).
$$
注意 $\sum_y f_y\le C R^{3/2}$。代入 $S\le B$ 得
$$
 \sqrt R\le
 \begin{cases}
 C_\alpha B^{3-1/\alpha},&\alpha>1/2,\\
 C B\log^2(2+B),&\alpha=1/2.
 \end{cases}
$$
最后用同点首投影 $B\le C_\alpha R^2 m^{2-\alpha}$（在时间 $\lfloor1/m\rfloor$ 使用 (1)，$m>1$ 时直接成立），及 $B\le(8R+1)^2$、整数荷凸性，即得 (2) 和 (3)。临界性用于[自由盒下界](slide.md)，并未从临界性推断 (1)。
