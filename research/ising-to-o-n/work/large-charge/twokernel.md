# 两种背景的访问矩与任意相邻荷侧壁下界

取[任意荷侧边和](wallcharge.md)的临界三维 XY、零场、自由侧壁和一层转移核。对任意 $q\ge1$ 取
$$
 a_x=\langle\psi_q,e^{\mathrm i\omega_x}\psi_{q-1}\rangle,\quad
 P_2=\sum_{x\in B_r}a_x^2,\quad W=\sum_{w\in\partial B_r}a_w,\quad
 S_q=\sum_{w\in F}a_w^2,\quad L=\log(2r),
$$
其中 $F$ 为方截面 $B_r=[-4r,4r]^2$ 的任一整边，$\partial B_r$ 为最外圈。常数独立于 $q,r$。有
$$
 \boxed{\quad
 \sup_{t>0} t^2\#\{x:a_x\ge t\}\le C q r^2 W^2,\qquad
 S_q\ge \frac{c P_2}{r^3\min\{r,q L\}}\ge\frac{c}{r^3\min\{r,q L\}} .
 \quad}                                                               \tag{1}
$$
特别地，取[相邻荷交换](exchange.md)的 $\gamma_q(r)=E_{q+1}(r)+E_{q-1}(r)-2E_q(r)$，则
$$
 \boxed{\quad
 \min\left\{
 E_q(r)+E_{q-1}(r)-E_{2q-1}(3r),\quad
 2E_q(r)-E_{2q}(3r)+\tfrac12\gamma_q(r)
 \right\}
 \ge \frac{c}{r^{13/3}L^{5/4}\min\{r,q L\}} .
 \quad}                                                               \tag{2}
$$
对固定荷，(1)、(2) 比[混合矩单独使用](wallcharge.md)多出 $r/\log(2r)$ 因子。这里无需假设荷增量上界或近线性谱。

## 同时保留两种读数

记同层两点为
$$
 G(x,y)=\langle\psi_0,e^{\mathrm i(\omega_x-\omega_y)}\psi_0\rangle,\qquad
 K(x,y)=\langle\psi_{q-1},e^{\mathrm i(\omega_x-\omega_y)}\psi_{q-1}\rangle.
$$
$K$ 在本页表示带荷背景的同层二点矩阵。两者实对称、逐项正。设
$$
 U_x=\sum_{w\in\partial B_r}G(x,w),\qquad
 V_x=\sum_{w\in\partial B_r}K(x,w).
$$
对任意子集 $D\subset B_r$ 有
$$
 \begin{aligned}
 \left(\sum_{x\in D}a_x U_x\right)^2
 &\le 2W\sum_{x,y\in D} a_x G(x,y) V_y,\\
 \left(\sum_{x\in D}a_x V_x\right)^2
 &\le 4W\sum_{x,y\in D} a_x K(x,y) V_y .
 \end{aligned}                                                         \tag{3}
$$
第一式直接来自[混合二阶矩 (5)](wallcharge.md)，按该文的极限取 $f=\mathbf1_D$。下文只在第一式左侧用真空下界，不逐点以 $a_w/a_y$ 代替右侧的 $K(y,w)$。

为证明第二式，在时间对称的有限自由柱令 $u=(-N,o)$、$v=(N,o)$、$P=(q-1)(u-v)$，$C$ 记归一化荷积分，$K^P_{xy}=C(P+x-y)/C(P)$。由[任意背景开迹 (1)](../switch/background.md)，从每个 $w\in\partial B_r$ 到 $v$ 的带荷开迹有总质量 $K^P_{wv}$，访问 $x$ 的质量为 $K^P_{wx} K^P_{xv}$，同时访问 $x,y$ 的质量至多
$$
 2(K^P_{wx}K^P_{xy}K^P_{yv}+K^P_{wy}K^P_{yx}K^P_{xv}).
$$
在这些有限测度的不交并上，变量 $\sum_{x\in D}\mathbf1_{\{\text{访问 }x\}}$ 的一阶矩平方至多为总质量乘二阶矩。将所有测度同乘
$\sqrt{C(P)/C(P+u-v)}$。先固定 $r,q,N$ 穷竭，再令 $N\to\infty$，有共同倍率后的 $K^P_{xv}$ 趋于 $a_x$，而同层 $K^P_{xy}$ 本身趋于 $K(x,y)$。这给出 (3) 第二式。两个不等式只需数值同时成立，路径律可以不同。

## 一个振幅区间

对任一 $t>0$ 设 $D_0=\{x:t\le a_x<2t\}$，$n=|D_0|\ge1$。由临界红外上界和同层两维格点计数，
$$
 \sup_x\sum_{y\in D_0}G(x,y)\le C\sqrt n .
$$
可先对半径 $\sqrt n$ 内的点用 $C/(1+|x-y|_\infty)$ 求和，余点逐点用 $C/\sqrt n$。在[任意荷局域磁化矩 (2)](moment.md)中取 $f=\mathbf1_{D_0}$，得到
$$
 \sum_{x,y\in D_0} K(x,y)
 \le 4q\sum_{x,y\in D_0}G(x,y)\le C q n^{3/2}.
$$
$q=1$ 时直接用 $K=G$。因此可以取 $D\subset D_0$，$|D|\ge n/2$，使 $D$ 中每点到 $D$ 的 $K$ 行和都不超过 $C q\sqrt n$。只需去掉原行和大于原均值两倍的点。

写 $V_D=\sum_{y\in D}V_y>0$。由[临界出盒与时间压缩 (2)](wallsum.md)有 $U_x\ge c/r$，故 (3) 给
$$
 \frac{t^2 n^2}{r^2}\le C W t\sqrt n V_D,
 \qquad
 t^2 V_D^2\le C W t q\sqrt n V_D .
$$
先用第二式约去一个 $V_D$，再代入第一式，得到
$$
 n t^2\le C q r^2 W^2.                                                  \tag{4}
$$
这里没有对 $V_x$ 再分档。对区间 $[2^jt,2^{j+1}t)$ 求和得 (1) 第一式。以 $a_{(j)}$ 表非增重排，$j a_{(j)}^2\le C q r^2 W^2$，按 $1\le j\le (8r+1)^2$ 求和得 $P_2\le C q r^2 L W^2$。结合[混合矩 (1)](wallcharge.md)的 $P_2\le C r^3 W^2$、$S_q\ge W^2/[16(8r+1)]$ 及[单条差线](../lee/line.md)的 $P_2\ge1$ 即证 (1)。

最后由[一荷下界](scale.md)知 $m_r\ge c r^{-5/3}L^{-1/2}$，故[交换增益 (1)](exchange.md)至少为 $c L^{-1} S_q\sqrt{m_r/r}$，给出 (2)。这些结论在 $\beta_\chi$ 使用了临界出盒及无源红外上界。仍须控制跨截面能量下降与同一截面荷曲率之间的分配。
