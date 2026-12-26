# 一处实场上的无迹协方差决定全部协方差

**研究推导，待复核。** 对给定点的实场作至多三次普通微分，[无迹对称投影](killing.md)就能控制整个协方差。这里使用信号模长恒定，任意其它点的外场均允许张满全部实轴。给出一条只在单个位置使用高斯平滑的后验推论。

## 标量部分的精确公式

任意有界联合实向量 $(U,X)$，都取 $N$ 个分量，$N\ge3$，且 $|X|^2=2$。以 $\mathbb E_h$ 表按 $e^{h\cdot X}$ 倾斜归一。对向量函数 $v$ 取 $Dv=(\partial_b v_a)_{ab}$，对矩阵取逐行散度 $\operatorname{div}C=(\sum_b\partial_b C_{ab})_a$。置
$$
 \begin{gathered}
     u=\mathbb E_h U,\qquad m=\mathbb E_h X,\qquad
     A=Dm=\operatorname{Cov}_h(X,X),\qquad C=Du=\operatorname{Cov}_h(U,X),\\
     a=\operatorname{tr}(C)/N,\qquad
     F=P C=\tfrac12(C+C^\top)-a I .
 \end{gathered}
$$
各式的 $D,\Delta$ 均对这一份 $h$。则
$$
 \boxed{\quad
    \left(2+\frac{N+2}{N-2}|m|^2\right)a
      =-\frac{N}{2(N-1)}\operatorname{div}\operatorname{div} F
          -\frac{2N}{N-2}m\cdot\operatorname{div}F
                         -\left\langle F,A+\frac{2N}{N-2}m m^\top\right\rangle .
       \quad}                                                       \tag{1}
$$

事实上 $u$ 的分子和分母均满足 $\Delta g=2g$，故
$$
  \Delta u=-2 C m,\qquad
  \operatorname{div}F=-C m+\tfrac{N-2}{2}\nabla a,\qquad
  \operatorname{div}\operatorname{div}F=(N-1)\Delta a .
                                                                    \tag{2}
$$
对首式取散度有 $N\Delta a=-2N m\cdot\nabla a-2\langle C,A\rangle$。用 $A$ 对称、$\operatorname{tr} A=2-|m|^2$ 及 $m^\top C m=a|m|^2+m^\top Fm$，代入即得 (1)。

## 恢复其余分量

若 $A\succeq\eta I$，$\eta>0$，则
$$
          \boxed{\quad
             |C|\le c_{N,\eta}\sum_{j=0}^3 |D^j F|.
                 \quad}                                            \tag{3}
$$
当 $|m|$ 充分小时，上限可取 $2$，充分小的门槛只依赖 $N,\eta$。各向量和张量取欧氏范数。

确实 $A$ 及其一阶导由有界信号的累积量控制。对 (1) 求一次导数得 $|\nabla a|\le c_N\sum_{j=0}^3|D^j F|$。又由[共同核 (1)–(2)](killing.md#有限维的共同核)，
$$
                        |D^2 C|\le c_N |D^2 F| .
$$
因为 $D^2 C=D^3 u$ 在后三个指标对称，与全反对称部分正交。置 $S=F+aI$，则
$$
        \partial_j\partial_k u_l
                 =\partial_j S_{lk}+\partial_k S_{lj}-\partial_l S_{jk}
$$
直接给 $|D C|\le c_N(|D F|+|\nabla a|)$。对 (2) 中式再求一次导数，把 $C A$ 留在一侧，得到
$$
          \eta |C|\le |C A|
                 \le c_N |D^2 F|+|m|\,|D C|,
$$
从而得到 (3)。若 $|m|$ 小，用 (2) 中式直接给
$|\nabla a|\le c_N(|D F|+|m|\,|C|)$，即可吸收 $c_N|m|^2|C|$。

这里的 $u$ 允许依赖任何给定资料。比如在有界入射边强和的单位球面图中，$X=\sqrt2s_i$，当前点实场 $|h|\le1$，其它场任意。给定所有其它点，$X$ 的条件密度相对先验有统一正下界，故 $A$ 有统一正下界。对其它点也有观测时先给出其记录，只要再报告本点全部实轴的同一精度，本点的二次作用仍为常数。

## 一处高斯平滑

只在这一点作一份全轴报告，充分统计量是 $h=t X+\sqrt t Z$，$Z$ 独立标准高斯，$0<t\le1$。假设前述 $A\succeq\eta I$ 在 $|h|\le1$ 一致成立。存在 $t_0>0$，对任意预定整数 $M$ 有
$$
   \boxed{\quad
        t^3 \mathbb E |C(h)|^2
           \le c_{N,\eta,M}\left[
                \mathbb E |F(h)|^2 +t^M \mathbb E |U|^2\right]
                                     \qquad(0<t\le t_0).
        \quad}                                                     \tag{4}
$$
先固定 $|h|\le1$。有限固定阶下，$|\partial^l F(h)|\le C_{N,l}(\mathbb E|U|^2)^{1/2}$，由累积量公式和有界密度比。取阶数 $n\ge\max(M,3)$，以 $F_n$ 表零点 Taylor 多项式。对 $j=0,\ldots,3$，$|h|\le1$ 时
$$
      |D^j(F-F_n)(h)|
                    \le C_{N,n}|h|^{n+1-j}(\mathbb E|U|^2)^{1/2}.
$$
对 $h/\sqrt t$ 的分布，任意次数至多 $n$ 的多项式的二次范数与单位球内 Lebesgue 二次范数一致等价。确实在单位球内密度有正底，全空间各阶矩有统一界，使用固定维多项式范数等价即可。于是
$$
   t^j\mathbb E |D^j F_n(h)|^2
       \le C_{N,n}\mathbb E\left[\mathbf1_{\{|h|\le\sqrt t\}} |F_n(h)|^2\right]
       \le C'_{N,n}\big(\mathbb E |F(h)|^2+t^{n+1}\mathbb E|U|^2\big).
$$
把 (3) 平方代入，加回余项，再用 $|C(h)|^2\le C_N e^{C_N|h|}\mathbb E|U|^2$ 控制 $|h|>1$ 的高斯小尾，即得 (4)。

在[薄带的全色读数](../onset/noisy.md#平方误差及导数)中，先给出除 $i$ 外的所有报告，应用 (4)，再对其它报告积分，对 $i$ 求和。余项的二阶矩按塔性质正是原磁窗二阶矩。这个比较只付同一点的三个微分阶数，与带上位置总数无关，但还损失 $t^3$。不能由无迹部分趋零直接断言全部协方差趋零。

## 单点精度加倍时没有加性误差

仍只看一枚位置。另假定 $A(0)\succeq\eta I$，以 $\mathbb E_{[t]}$ 表对该点的真实充分统计量 $t X+\sqrt t Z$ 取期望。则对 $0<t\le1$，
$$
         \boxed{\quad t^3\mathbb E_{[t]} |C(h)|^2
                      \le c_{N,\eta}\mathbb E_{[2t]} |F(h)|^2 .\quad}
                                                                    \tag{5}
$$
这里两个函数均仅以实场 $h$ 为变量，因为信号模长恒定。改变这一个位置的精度时，其余位置报告的边缘不动，故也可在其它报告上平均。

先把 (3) 的证明中线性方程保留下来。由有限维共同核和后面三枚指标的对称性，有固定线性算子 $T$ 使 $D^2 C=T D^2 F$。又有
$$
       CA=\tfrac{N-2}{2}D^2 a-D\operatorname{div}F-(D C)m ,
$$
末项按 $C$ 的第二个下标与 $m$ 收缩。在 $D C$ 的式子中用 (1) 计算 $\nabla a$，在 $D^2a$ 中用 $D^2C=T D^2 F$，于是有光滑系数 $B_\alpha(h)$ 使
$$
            C=\sum_{|\alpha|\le3} B_\alpha(h)\partial^\alpha F,
 \qquad \max_{\alpha,\,0\le j\le3}|D^j B_\alpha(h)|
                              \le c_{N,\eta} e^{c_N |h|}.
                                                                    \tag{6}
$$
确实 $A(h)\succeq e^{-2\sqrt2 |h|}A(0)$，因为密度比有此下界，方差是平移平方的下确界。对逆阵求固定次数导数只多出固定个逆阵因子；$m,A$ 各固定阶导数一致有界。这解释了系数的控制。

取 $0<r\le1$，令 $\chi$ 为在 $B_{2r}(z)$ 上等于一、支在 $B_{3r}(z)$ 的光滑截断，$0\le\chi\le1$。按 $D^2 C=T D^2F$，有 $\Delta C=T' D^2 F$，$T'$ 是固定线性算子。置 $V=\Delta^{-1}T'D^2(\chi F)$，使用有界的 Fourier 乘子。因此
$$
       \|V\|_2\le c_N\|F\|_{L^2(B_{3r}(z))},
                    \qquad \Delta(C-V)=0\ \text{于 }B_{2r}(z).
$$
在 $B_r(z)$ 内用半径 $r$ 的光滑径向概率核取平均，调和部分逐点不变。对 $V$ 用 Cauchy，对 $C$ 用 (6) 并把至多三次导数移到核和系数上，得到
$$
       \sup_{B_r(z)}|C-V|
             \le c_{N,\eta} e^{c_N |z|}r^{-3-N/2}
                                         \|F\|_{L^2(B_{3r}(z))}.
$$
故 $C$ 在 $B_r(z)$ 的平方积分至多 $c_{N,\eta}e^{c_N |z|}r^{-6}$ 乘 $F$ 在 $B_{3r}(z)$ 的平方积分。

最后取 $r=\sqrt t$。真实统计量密度为
$$
             p_t(h)=(2\pi t)^{-N/2}e^{-|h|^2/(2t)-t}
                                         \mathbb E e^{h\cdot X}.
$$
在 $|x-z|\le r,\,|y-z|\le3r$ 时，
$e^{c_N|z|}p_t(x)\le C_N p_{2t}(y)$。这是高斯二次幂留下的余量，可吸收 $O_N(1+|x|/\sqrt t)$ 的一次项。用半径 $r$ 的格球覆盖全空间，使三倍放大后重数仍只依赖 $N$，将局部平方积分估计乘密度上界后求和，得 (5)。
