# 锥场下二点的两份实平方

**研究推导，待复核。** 沿[交错大圆](interlace.md#分母的相邻导数)的一元限制，在分母的倒根处保留每一枚单腿的留数。两点的控制不必使用两个自配。这对于二点的逐行平方和可能很大时尤其有用。

## 一张有限表

$X,Z_i$ 都是实闭锥方向的读数，允许重复标号。假设它们的指数配分有实稳定多项式逼近，$\pi 1=1$，$\pi$ 可以有号。先对一个逼近多项式计算，沿 $sX$ 的额外导数用矩记号书写。令
$$
 m_i(s)=\pi_s Z_i,\quad
 B_{ij}(s)=-\operatorname{Cov}_{\pi_s}(Z_i,Z_j),\quad
           \pi_s J=\frac{\pi[J e^{sX}]}{\pi e^{sX}} .
$$
写 $z=-1/s$。有实数 $\lambda$ 的有限表、非负数 $r_i(\lambda)$ 和依赖于标号对的二维实向量 $w,a_\lambda$，使
$$
 \boxed{\begin{aligned}
   m_i(-1/z)&=m_i(0)+\sum_\lambda\frac{r_i(\lambda)}{z-\lambda},\\
   B_{ij}(-1/z)&=\left(w+\sum_\lambda\frac{a_\lambda}{z-\lambda}\right)^2,
   & |a_\lambda|^2&\le r_i(\lambda)r_j(\lambda).
 \end{aligned}}                                                      \tag{1}
$$
向量平方为双线性内积，故二式都作有理函数恒等式使用。$\lambda$ 可取零及分母实根的负倒数。这里的向量不需在不同标号对之间共用。

第一式由一次对数导数在上半平面虚部非正及无穷远极限立即得到。取两枚独立标签 $i,j$，将生成式各自的一次以上项截去仍实稳定，可用[一次微分截取](../blocktilt/boost.md#实锥)。故为实参数时 $B_{ij}\ge0$，由二变量的 Rayleigh 不等式。若第一次导数不恒零，则
$$
     \pi_s(Z_i Z_j)=m_i(s)\,
                 \frac{\pi[Z_i Z_j e^{sX}]}{\pi[Z_i e^{sX}]}
$$
的第二个因子在 $z$ 上半平面也有非正虚部，因为先取一枚导数再取下一枚对数导数。故乘积只有至多二级的实极点，每处二级系数都非负。若在一枚实特化处第一导数恒零，可以先对两个标签作一般小实平移，或者保留相应的源在一般小实值，最后过极限。

因此 $B_{ij}=m_i m_j-\pi_s(Z_iZ_j)$ 的二级系数至多 $r_i r_j$，且所有极点都在分母指定的表中。乘以各不同候选极点的一次因子乘积的平方，余下为非负实多项式。实根次数必偶，每对共轭复根一边取一根，故可写成两个实多项式的平方和。除回一次因子的乘积，各份在无穷远有界，部分分式展开即为 (1)。比较二级系数即得留数界。退化情形在固定次数先作上述一般实特化。若一枚标签完全不出现则结论直接成立。否则特化后分母次数有界，倒根有界，留数之和由第一式在无穷远的一次系数一致控制。逐项取子列极限，合并重合的倒根，留数界由 Cauchy 保留。

## 高阶变分

现在允许过实稳定逼近极限。定义非负数
$$
    l_i=-\kappa(Z_i,X),\qquad q_i=-\kappa(Z_i,X,X,X)/6,
       \qquad D_{ij}=\sqrt{B_{ij}(0)},\qquad
       P_{ij}=\min(\sqrt{l_iq_j},\sqrt{l_j q_i}).
$$
设 $-\kappa_4(X)\le L\eta^4$。在 $|s|\le c/\eta$ 的复盘中，$c>0$ 只依赖 $L$，有
$$
 \boxed{\begin{aligned}
 |m_i(s)-m_i(0)+l_i s|
    &\lesssim |s|^2 \sqrt{l_iq_i},\\
 |B_{ij}(s)-B_{ij}(0)-s B'_{ij}(0)|
    &\lesssim |s|^2
           \big(|B''_{ij}(0)|+D_{ij}P_{ij}\big)
                          +|s|^4 P_{ij}^2 .
 \end{aligned}}                                                      \tag{2}
$$
特别地 $B''_{ij}(0)=-\kappa(Z_i,Z_j,X,X)$。$l_i,q_i$ 分别是 (1) 中 $r_i$ 的总质量和二阶矩。全部倒根绝对值至多 $C\eta$，由四阶导数读出。因此第一行由 Cauchy 及等比级数给出。第二行将平方中的向量写成 $w+s b+s^2 h(s)$。由留数的逐点界及 Cauchy，
$$
     |w|=D_{ij},\qquad
     |h(s)|\le 2\sum_\lambda |\lambda|\sqrt{r_i(\lambda)r_j(\lambda)}
                         \le 2P_{ij},\qquad
     |b|^2\le |B''_{ij}(0)|/2+4D_{ij}P_{ij}.
$$
最后一式是比较平方的二次项。再用 $2|s|^3|b|\,|h|\le |s|^2 |b|^2+|s|^4 |h|^2$。过逼近极限只用原点的有限阶导数收敛，根盘可预留一倍余量。

## 求平方和

在全体闭锥基坐标上求和，取 $B=B(0)$，$a_i=\sqrt{l_i q_i}$，$J=\|a\|_2^2$。由 $P_{ij}^2\le a_i a_j$ 有
$$
        \sum_{ij} D_{ij}^2 P_{ij}^2\le \|B\|_{\rm op}J,\qquad
        \sum_{ij} P_{ij}^4\le J^2 .
$$
若 $\|B\|_{\rm op}\lesssim1$，$J\lesssim\eta^4$，$\|B'(0)\|_{\rm HS}\lesssim\eta$，$\|B''(0)\|_{\rm HS}\lesssim\eta^2$，则
$$
 \boxed{\quad
     \sup_{|s|\le c/\eta}
       \big(\|m(s)-m(0)+s l\|_2+
                      \|B(s)-B(0)\|_{\rm HS}\big)\lesssim1.
      \quad}                                                        \tag{3}
$$
将每个标量条目先取圆盘上的上确界再取所列范数也成立。没有支付 $B$ 自身的平方和。

下列两种情况可直接估计 $J$。在每处选有限个张成全色的固定闭锥方向，记 $v_i$ 为该处主窗权，同一位置不同标签重复相同 $v_i$。若 $X$ 与所有标号按 $v_i$ 加权的和之差在未来锥内（允许先给此和乘固定小正数），则
$$
                  \sum_i v_i q_i\lesssim -\kappa_4(X).
$$
这是第一式对被减方向也有非负三次亏损。在零场有 $l_i\lesssim v_i$ 时即得所需界。对于[有号转移](return.md#恢复与步数无关的半径)中的一般场，若 $l=l^0+e$，$|l_i^0|\lesssim v_i$，$\|e\|_2\lesssim\eta$，$\|q\|_2\lesssim\eta^3$，仍由 Cauchy 得到。对 $X$ 的上述限制可以在实锥内部的小盒上保证，固定阶系数再作极化。
