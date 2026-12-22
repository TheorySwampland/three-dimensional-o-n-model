# 多个点窗的累积量方程

**研究推导，待复核。** 要把[两次消项](twice.md)继续到任意固定次数，先将点窗做 Appell 多项式。这使每个点窗的微分都直接降一阶。含一份光滑磁测试时，在任何阶微分一份点窗所得的测试均值都是零。这一性质将在[混合累积量](connected.md)中使用。本页同时估计不含光滑磁测试的项。

## 尺度与位置

取[原临界态](radial.md)、[平滑磁窗与测试](window.md)。只考虑
$$
 N^{1/2}\le R\le N^\alpha,\qquad 1/2<\alpha<3/4,\qquad
 A=R\log(2N),\qquad q=A^{-1/3},\quad d=A^{-1/2}=q^{3/2}.
$$
可固定 $\kappa>0$ 充分小，使
$$
           \epsilon=N^{-1/2}\le \lambda q^2,\qquad
      \rho=N^{-3/4}\log(2N)\le\lambda q^3,\qquad
               \lambda=A^{-\kappa},\qquad q^{1/2}\le\lambda .
$$
许可窗为 $\sigma(u)\le1,\ \|u\|_1\le\sqrt A$ 的有限实窗。沿用[位置界](profile.md)的 $\lesssim_*,[s]$、$M_l$、$\mathcal D_H$ 及 $D_l$。特别 $[s]$ 的上界允许固定次对数。$[s]_I$ 只用已固定的窗表 $I$，对下一枚点窗同时成立。下文一切阶数上限都是与 $N$ 无关的有限数，允许常数及对数次数依赖该上限。位置上界与一份一致上界相加时，可以按这两个上界将被估函数逐点拆开，各自估计。

要补充一个单行积分界。$0\le s<2$ 时，
$$
             M_l\big([s]\, |g(\cdot,v)|\big)
                              \lesssim_* l^{-s-1/2},\qquad l\le 2A . \tag{1}
$$
确实 $g(i,j)\lesssim(1+|i-j|)^{-1}$。对盒外二倍距离以远的 $j$，用 $|v|$ 在半径 $r$ 的盒内质量至多 $C\sqrt r$，分壳即可。近处 $j$ 的总质量至多 $C\sqrt l$。对每个这样的 $j$，将 $[s]\,(i)/(1+|i-j|)$ 在原盒内求和，按以 $j$ 为心的壳求和至多 $O_*(l^{2-s})$。两界相乘并除以 $l^3$ 即得 (1)。于是该源只加热行指标至时间 $H^2$ 的费用为 $O_*(H^{(3/2-s)_+})$，差分的费用为 $O_*(H^{(1/2-s)_+})$。热核尾部用同样大小的盒覆盖。

## 带标号的测试

每枚点窗 $t=(x,u)$ 指 $D_t=D(x,u)$，量值相同也分别编号。给每枚窗一份形式变量 $\xi_t$，置
$$
  P(\xi)=\frac{\exp(\sum_t \xi_t D_t)}
                   {\mathbb E\exp(\sum_t\xi_t D_t)},\qquad
  T(\xi)=P(\xi)\big(F-\mathbb E[P(\xi)F]\big).
$$
以 $P_I,T_I$ 表在零点对 $I$ 中每一变量各求一次偏导。只在有限表上取多项式系数。于是
$$
     P_\varnothing=1,\qquad T_\varnothing=F^\circ,\qquad
        \mathbb E P_I=\mathbf1_{I=\varnothing},\qquad
        \mathbb E T_I=0.
$$
球面链式法则中，取某一随机读数 $D_t$ 的偏导时，把所有预先算好的期望视为常数。对 $t\in I$，
$$
     \partial_{D_t}P_I=P_{I-t},\qquad
     \partial_{D_t}T_I=T_{I-t}.
$$
只微分磁读数时 $\partial_a T_I=P_I\,\partial_a F$。定义行矩阵及能量读数
$$
 \begin{array}{ll}
    W_I(i,v)=\mathbb E D(i,v)P_I,& Y_I(i)=\mathbb E Z_i P_I,\\
    V_I(i,v)=\mathbb E D(i,v)T_I,& \Theta_I(i)=\mathbb E Z_i T_I .
 \end{array}
$$
$Z_i=b\sum_{j\sim i}D_{ij}$。$W_\varnothing=Y_\varnothing=0$。$W,V$ 的单行及 $Y,\Theta$ 都一致有界，$W,V$ 在两份 $\sigma$ 上有 $O_*(1)$ 的双线性界。由[单行任意阶矩及双行二次矩](radial.md#单行的任意固定次矩)，按[原来的截断](ladder.md#通用行方程)即得。乘积中至多出现一份线性 $F$，其绝对值在现尺度至多 $C N^2$。

对新标号 $r=(i,v)$，在 $\xi_r$ 上求导得
$\partial_{\xi_r}P=P(D_r-\mathbb E P D_r)$ 以及
$\partial_{\xi_r}T=T(D_r-\mathbb E P D_r)-P\,\mathbb E T D_r$，此处期望取紧随其后的整个乘积。因此
$$
 \begin{aligned}
    \mathbb E Z_i D_r P_I
       &=Y_{I+r}(i)+
           \sum_{\varnothing\ne J\subsetneq I}Y_J(i) W_{I-J}(i,v),\\
    \mathbb E Z_i D_r T_I
       &=\Theta_{I+r}(i)+
        \sum_{\varnothing\ne J\subseteq I}
         \{Y_J(i) V_{I-J}(i,v)+\Theta_{I-J}(i) W_J(i,v)\}.
 \end{aligned}                                                       \tag{2}
$$
这两式也可把 $Z_i$ 换成任意固定的中心化行读数，左边和右边相应各换一次。

## 不带磁测试的方程

下文取 $I\ne\varnothing$。在[行方程 (2)](ladder.md#通用行方程)中用 $P_I$。令 $z_I$ 等于单枚时的 $z^{xu}$，其余为零。行误差为
$$
 \begin{aligned}
   E_I(i,v)&=(1-\delta)\epsilon^2 W_I(i,v)
       -\epsilon Y_{I+r}(i)
       -\epsilon \sum_{\varnothing\ne J\subsetneq I}
                                  Y_J(i) W_{I-J}(i,v)+B_I(i,v).
 \end{aligned}                                                       \tag{3}
$$
这里 $B_I$ 为微分误差。由[点窗表 (4)](ladder.md#通用行方程)可取
$$
       |B_I(i,v)|\le e_i+h_i\|v\|_1,\qquad
       e\lesssim_* \epsilon[5/2]_I,\qquad
       h\lesssim_* \mathbf1_{|I|=1}d[5/2]_I.                         \tag{4}
$$
$h$ 用 $\rho\sqrt A\le d$。用 $L=b_0\mathcal L$ 时，原行及对角式分别是
$$
 \begin{aligned}
       (b/b_0)L_i W_I(i,v)&=-Y_I(i)g(i,v)+E_I(i,v)+\mathcal G_I(i,v),\\
       Y_I&=z_I+\mathcal D_H(E_I)+O_*(H^{-2})
                              -\mathcal D_H\big(Y_I(g-K)\big).
 \end{aligned}                                                       \tag{5}
$$
$\mathcal G_I$ 为确定微分主项，只在单枚时存在，至多 $C[5/2]_I$。第二行已减去投影解，见[位置界 (3)](profile.md#原二点的误差)。末项可用该文的正卷积吸收法，保留每个位置幂次。

要证的纯点窗估计为
$$
 \boxed{\begin{aligned}
   |Y_I-z_I|&\lesssim_* q^4+
       \begin{cases}d [3/2]_I,&|I|=1,\\ q^2[1]_I,&|I|\ge2,\end{cases}\\
   |W_I(i,v)|&\lesssim_* q+\mathbf1_{|I|=1}[1/2]_I(i).
 \end{aligned}}                                                      \tag{6}
$$
下文统一取 $H=q^{-2}$。

### 先估能量

令 $c_1=d$，$c_j=q^2$ 于 $j\ge2$。先有
$$
               |Y_I-z_I|\lesssim_* q^3+c_{|I|}[3/2]_I.              \tag{7}
$$
若右侧 $q^3$ 暂换为 $a\in[q^3,1]$，代回 (3) 后一致源至多 $O_*(\epsilon(a+q^2))$。这里 $I+r$ 有至少两枚，直接丢去其定位。其余 $e$ 项为
$\epsilon[5/2]_I+\epsilon d[3/2]_I$，$h$ 同 (4)。按[位置卷积 (1)–(2)](profile.md#在另一个中心读出)，在 (5) 第二行的费用，除了一致项
$$
                   O_*(q^4+\epsilon(a+q^2)/q),
$$
至多还有 $O_*(c_{|I|})[3/2]_I+O_*(\epsilon d)[1]_I$，后一项一致为 $O_*(q^3)$。单枚的 $z_I$ 因 $g-K$ 另付 $O_*(\rho)$。从 $a=1$ 出发，每轮可将一致项换为 $q^3+q a$，仅减少一阶可用次数。先多留三阶即得 (7)。

### 把新点窗取在输出位置

假设在用到的阶数上有
$$
       |W_I(i,v)|\lesssim_* t+\mathbf1_{|I|=1}[1/2]_I(i),
                           \qquad q\le t\le1 .                      \tag{8}
$$
以下最重要的是对下一枚 $r=(x,u)$ 的**同时**估计
$$
                |Y_{I+r}(x)|\lesssim_* q^3+\epsilon t+
                                            \epsilon[1/2]_I(x).     \tag{9}
$$
用 (5) 第二行于 $I+r$。再添一枚的能量项，用 (7) 付 $O_*(\epsilon q^2/q)$，线性项付 $O_*(\epsilon^2/q)$。在子集和中，大小至少二的 $J$ 及单枚的 $Y_J-z_J$ 同样只付 $O_*(q^3)$，后者的 $d[3/2]$ 项用局部卷积付 $O_*(\epsilon d)$。微分 $I$ 的窗及 $I$ 中单枚的 $z_J$ 付 $O_*(\epsilon)[3/2]_I$，可直接用 (4) 的 $e$，此时 $h=0$。由 (7) 和[位置界 (4)](profile.md#原二点的误差)，$g-K$ 的费用至多 $O_*(\rho H q^3+\rho q^2)$。

剩下的是微分 $r$ 的一次项与 $-\epsilon z^{xu}_i W_I(i,j)$。微分二次项只付 $O_*(\epsilon^2)$。两项合并即
$\epsilon E^{x,u}(W_I)$，其中
$$
  E^{x,u}_{ij}(W)=\mathbf1_{i=x}
      \{W(j,u)-g_{ij}W(i,u)-g(i,u)W(i,j)\}
   + u_i\{W(j,x)-g_{ij}W(i,x)-g_{ix}W(i,j)\}
                                 -z_i^{xu} W(i,j) .                  \tag{10}
$$
须证明 $\mathcal D_H$ 作用后在 $x$ 至多为 $O_*(t+[1/2]_I(x))$。把 (8) 中的局部项记为 $b(i)$，即一份与 $x,u$ 无关的 $[1/2]_I$，必要时为零。

* 含 $\mathbf1_{i=x}$ 的后两项用 $t+b(x)$ 和[位置卷积 (1)](profile.md#在另一个中心读出)。对第一项，直接用 $|W(j,u)|\lesssim_* t+b(j)$。在 $l\le\sqrt{1+s}<2l$ 上，时间长至多 $4l^2$，将 $p_s^y(x)$ 换成 $C l^{-3}$，对 $|P_H(x-y)|$ 及 $p_s^y(j)$ 求和。所得作用于 $t+b$ 的正卷积核一次范数至多 $C/l$，求和仍保留同一 $[1/2]$ 条件。
* $u_i$ 括号的前两项，用对称性 $|W(j,x)|+|W(i,x)|\lesssim_*t+b(x)$，直接按 $h$ 表和 $|u|\lesssim_*[5/2]$ 估。
* 余下的 $W(i,j)$ 系数算作 $e$ 表。乘 $t$ 的部分直接用 $[5/2]$。乘 $b(i)$ 的部分用
  $|u_i|g_{ix}+|z_i^{xu}|\lesssim(1+|i-x|)^{-1}$，见[单枚的位置界 (2)](contraction.md#读数及主项)。故在 $x$ 处由位置卷积给出
  $$
     \sum_{l\le 2H,\ l\ {\rm 二进}}\sqrt l
           \sum_i D_l(x-i)(1+|x-i|)^{-1}b(i).
  $$
  这也是作用于 $b$ 的正卷积，核的一次范数至多 $C\sum_l l^{-1/2}$，求和有界。

这些正卷积都与新点窗无关，故得到 (9)。

### 恢复单行

用 (9) 于 (3)，并用 (8) 估线性项、(7) 估子集和。可取
$$
 \begin{aligned}
   e&\lesssim_* \lambda q^4 t+q^4[1/2]_I
                          +\epsilon[5/2]_I+\epsilon d[3/2]_I,\\
   h&\lesssim_* \mathbf1_{|I|=1}d[5/2]_I .
 \end{aligned}                                                       \tag{11}
$$
其中最后一个 $e$ 项在单枚时没有。再由 (5) 第二行，
$$
       |Y_I-z_I|\lesssim_* q^4+\lambda q^3 t+
       \begin{cases}d [3/2]_I,& |I|=1,\\
                     q^2[1]_I,& |I|\ge2 .
       \end{cases}                                                   \tag{12}
$$
这里 $[1/2]$ 在 $e$ 表只付对数。对单枚，$z_I$ 乘 $g-K$ 的卷积按[位置界 (4)](profile.md#原二点的误差)为 $O_*(\rho)[3/2]_I$，须保留位置。

现在只加热 (5) 第一行的行指标。终值至多 $O_*(H^{-1/2})=O_*(q)$，一致源付
$$
       O_*\big(H^{3/2}(q^4+\lambda q^3 t)+H^2\lambda q^4 t\big)
                                         \lesssim_* q+\lambda t .
$$
(12) 的两种位置项乘 $g$ 后，由 (1) 至多付 $O_*(d+q^2\sqrt H)$。(11) 中 $e$ 的位置项至多付
$O_*(q^4 H^{3/2}+\epsilon+\epsilon d\sqrt H)$。只有单枚的 $z_I,\mathcal G_I$ 及 $h\sqrt A$ 还须处理，均为 $O_*([5/2]_I)$ 的源，加热积分给 $O_*([1/2]_I)$，见[位置卷积 (2)](profile.md#在另一个中心读出)的同一证明，取幂次二。

故 (8) 中可把 $t$ 换成 $q+\lambda t$，每轮至多减少两阶。从 $t=1$ 起做固定足够多轮，使 $\lambda^k\le q$，再用一次 (12)，即得任意预定有限阶的 (6)。整个论证只用固定阶矩，不要求累积量级数有一致收敛半径。
