# 有向双访的时间平均与整层振幅分布

取三维最近邻临界 XY，横截面 $B_r=[-4r,4r]^2\cap\mathbb Z^2$，侧壁自由，时间步为[原格点核](proof.md)的一步。记
$$
 d=d_q=E_q(r)-E_{q-1}(r),\quad
 a_x=\langle\psi_q,z_x\psi_{q-1}\rangle,\quad
 W=\sum_{\partial B_r}a_x,\quad S_q=\sum_{x\in F}a_x^2
$$
其中 $q\ge1$ 为整数，首向量取正 Fourier 系数并归一，$F$ 为任一整边。记 $a_{(j)}$ 为非增重排，$M=(8r+1)^2$。对 $1\le l\le r$，要求 $(l-1)d\le1$。写 $L_j=\log(1+l/\sqrt j)$，则 $1\le j\le M$ 时
$$
 \boxed{\quad j a_{(j)}^2\le C q r^2 W^2 \frac{\sqrt j}{l} L_j .\quad}    \tag{1}
$$
另有
$$
 \boxed{\quad a_{(j)}\le C\frac rl W\sqrt{L_j (L_j+q^2\log(2q))}.\quad}     \tag{2}
$$
特别地，
$$
 \boxed{\begin{aligned}
 S_q&\ge \frac{c\sum_x a_x^2}{q r^3[1+\log(1+rd)]}
             \ge \frac{c}{q r^3[1+\log(1+rd)]},\\
 rd\le A\quad&\Longrightarrow\quad
  \left(\frac1M\sum_x a_x^p\right)^{1/p}
     \le C_A W \big(p+q\sqrt{p\log(2q)}\big)\qquad(1\le p<\infty).
 \end{aligned}}                                                        \tag{3}
$$
常数与 $r,q,p$ 一致。相比[同层的两种访问矩](twokernel.md)，在刚度纪录的近线性荷窗 $rd_q\le A$ 内，(3) 去掉了 $\log(2r)$，而且给出任意阶的空间矩。对同一荷窗由[交换估计 (1)](exchange.md)和[临界一荷下界](scale.md)同时有
$$
 \min\{E_q(r)+E_{q-1}(r)-E_{2q-1}(3r),\
   2E_q(r)-E_{2q}(3r)+\tfrac12\gamma_q(r)\}
 \ge \frac{c_A}{q r^{13/3}\log^{5/4}(2r)} .                             \tag{4}
$$
这里 $\gamma_q=d_{q+1}-d_q$。

## 两个方向的行和

取 $I=\{0,\ldots,l-1\}$、$T'=I\times\partial B_r$。记 $u=(-N,o),v=(N,o)$，写 $P=(q-1)(u-v)$。取无限长自由柱的零荷点积 $G$，带荷读数为
$$
 K(X,Y)=\lim_{N\to\infty}\frac{C(P+X-Y)}{C(P)},\qquad
 A_X=\lim_{N\to\infty}\frac{C(P+X-v)}{\sqrt{C(P)C(P+u-v)}}=e^{td}a_x
 \qquad(X=(t,x)).
$$
$C$ 是归一化电荷积分。每个极限先固定 $r,q,N$ 穷竭自由柱，再送 $N$ 至无穷。末式由左右传播长度 $N+t,N-t$ 取首投影得到。$K$ 是[跨层切换](seam.md)的 $C_{q-1}^\pm$，符号取决于插入次序。若 $\theta(t,x)=(l-1-t,x)$，有
$K(X,Y)=K(\theta Y,\theta X)$，这由实对称传递及平稳性得到。令
$$
 U_X=\sum_{w\in T'}G(X,w),\quad
 V_X^+=\sum_{w\in T'}K(X,w),\quad V_X^-=\sum_{w\in T'}K(w,X).
$$
在 $I\times B_r$ 上 $U_X\ge c l/r$。事实上[临界出盒 (2)](wallsum.md)给出从 $x$ 到整壁沿时间 $0,\ldots,4r$ 的总和至少为常数。同侧镜面比较使每个壁点的点积关于绝对时间差不增，$I$ 在 $t$ 的一侧至少保留含起点在内的 $l/2$ 个时间。

对任何 $T=I\times D$，$D\subset B_r$，有
$$
 \begin{aligned}
 \left(\sum_T A_X U_X\right)^2
   &\le C lW\sum_{X,Y\in T} A_X G(X,Y) V_Y^+,\\
 \left(\sum_T A_X V_X^-\right)^2
   &\le C lW\sum_{X,Y\in T} V_X^- K(X,Y) A_Y,\qquad
 \sum_T V_X^+=\sum_T V_X^- .
 \end{aligned}                                                         \tag{5}
$$
首行是[混合 Gram 式 (5)](wallcharge.md)在 $T,T'$ 上取首投影，$\sum_{T'} A_w\le e l W$。第二行按[两种访问矩 (3)](twokernel.md)从每个 $w\in T'$ 出发走向 $v$，背景为 $P$，用有向双访式再取极限。具体地归一后的一访为 $K(w,X)A_X$，二访上界为 $2K(w,X)K(X,Y)A_Y$ 加上交换 $X,Y$ 的一项。最后的等号由对两个求和集合同时反射得到，并不要求 $V_X^+=V_X^-$。

## 某个振幅区间的计数

设 $D_0=\{x:b\le a_x<2b\}$，$n=|D_0|>0$，记 $L=\log(1+l/\sqrt n)$。临界红外上界给出
$$
 H_G=\sup_X\sum_{Y\in I\times D_0}G(X,Y)\le C n L .                     \tag{6}
$$
固定时间差 $h$，空间和至多 $C\min(\sqrt n,n/(1+|h|))$，按距 $X$ 最近的时间开始求和即得。

有 $D\subset D_0$、$|D|\ge n/2$ 使
$$
 H_K=\sup_{X\in I\times D}\sum_{Y\in I\times D} K(X,Y)
       \le C q l\sqrt n.                                               \tag{7}
$$
为保留 $T$ 的时间反射，删点以整条时间列为单位。对每个 $|h|\le l-1$，两层在 $D_0$ 的双和为
$\langle A^\pm\psi_{q-1},(K_r/\lambda_{q-1})^{|h|}A^\pm\psi_{q-1}\rangle$，
其中 $A^+=\sum_{D_0}z_x$，$A^-=\overline{A^+}$。中间算子限制于相应荷，其范数至多 $e^{|h|d}\le e$，用到整数凸性，$q=1$ 时两个方向都衰减。由[任意荷局域矩 (2)](moment.md)及真空同层行和，两个向量的范数平方至多 $C q n^{3/2}$。对全部 $|h|\le l-1$ 相加得到 $C q l n^{3/2}$。去掉 $D_0$ 中到这些整层的行和超过均值两倍的点，剩下的每列在任意时刻均满足 (7)。

另一个独立上界对所有列有效，
$$
 H_K\le C n (L+q^2\log(2q)).                                           \tag{8}
$$
当 $l\ge2$ 时，由[跨层切换 (4)](seam.md)逐荷相减可得
$$
 K(X,Y)\le G(X,Y)+ e\sum_{i=1}^{q-1}a_i(x)a_i(y).
$$
[整带局部估计 (5)](band.md)给 $a_i(x)^2\le C E_i\log(2i)\le C i d \log(2i)$。对 $Y$ 求和，用 $ld\le2$ 即得。$l=1$ 时 $K(X,Y)\le1$ 直接够用。

令 $V=\sum_T V_X^-=\sum_T V_X^+>0$。将 (6)–(8) 用于 (5)，得
$$
 (b l^2 n/r)^2\le C lW b H_G V,\qquad
 b^2 V^2\le C lW b H_K V .
$$
消去 $V$ 得 $b^2\le C r^2 W^2 H_G H_K/(l n)^2$。分别代入 (7)、(8)，即得 (1)、(2) 的区间版，其中 $j$ 换成 $n$，$a_{(j)}$ 换成 $b$。

为传到上尾，取 $b=a_{(j)}$，对区间 $[2^k b,2^{k+1} b)$，$k\ge0$，至少一个区间含 $n\ge 2^{-k-2}j$ 个点，否则总数小于 $j$。因此
$\log(1+l/\sqrt n)\le 2^{1+k/2}L_j$，并且
$n^{-1/2}\le 2^{1+k/2}j^{-1/2}$。两种区间版的右侧在解出振幅平方后至多放大 $2^{2+k}$ 倍，左侧放大 $4^k$ 倍，故 (1)、(2) 成立。

## 求和

将 (1) 除以 $j$ 后求和。$j\le l^2$ 时按 $2^{-k-1}l^2<j\le2^{-k}l^2$ 分组，除去公共因子 $C q r^2 W^2$ 各组至多 $C(1+k)2^{-k/2}$。$j>l^2$ 时只需对 $1/j$ 求和。取 $l=\min(r,1+\lfloor 1/d\rfloor)$，则 $r/l\le 1+rd$。由对称性 $S_q\ge W^2/[16(8r+1)]$，由[相邻荷差线 (1)](../lee/line.md)有 $\sum a_x^2\ge1$，得到 (3) 首行。

$rd\le A$ 时 $l\ge r/(1+A)$。均匀取 $1\le j\le M$，有 $\Pr(L_j>s)\le C e^{-2s}$，故 $L_j$ 的 $p$ 阶范数至多 $Cp$，$\sqrt{L_j}$ 的至多 $C\sqrt p$。代入 (2) 得 (3) 次行。(4) 则由 $S_q\sqrt{E_1(r)/r}/\log(2r)$ 的下界直接得到。

临界性用于整壁出盒和真空红外上界。这里用 $rd_q\le A$ 获得强矩的结论可以沿假设刚度无界所产生的整段荷窗应用，尚未排除这样的荷窗。
