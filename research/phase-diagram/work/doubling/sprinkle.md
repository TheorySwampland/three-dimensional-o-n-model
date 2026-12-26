# 增大冻结符号耦合后比较两个小纵场

研究推导，待复核。三维最近邻单位球面，固定 $N\ge2$ 与有序点 $\beta$。在边长为二次幂 $L$ 的周期立方体上加齐次场 $hT$，写 $\mu_h$ 为**在 $\beta$ 抽取**的自旋律。取 $Y\perp T$，置 $a_i=|Y_i|$。任取周期图的子图 $G$，可以有孤点。在 $G$ 上重新抽取边强 $\gamma a_i a_j$ 的自由 FK 图，簇权二。对任一逐边不减的 $[0,1]$ 值测试，$P_\gamma(a)$ 表示给定 $a$ 时该测试的 FK 期望。允许随 $L$ 改变子图、测试和一切点标号。$\gamma$ 在给定的正紧区间内变化。

## 结论

固定 $0<\epsilon<1/2$。存在 $\delta_0,c>0$，对每个固定的 $0<\delta<\delta_0$，取
$$
     I_L=[L^{-2},L^{-2+\delta}],\qquad
      L^{-1/2+\epsilon}\le u\le1 .
$$
若 $\gamma,\gamma+u$ 在所取区间内，对任意 $h,h'\in I_L$ 及任意固定 $D>0$，
$$
 \boxed{\qquad
      \mu_h P_\gamma
         \le (1+C_D L^{-c})\,\mu_{h'}P_{\gamma+u}
                                       + C_D L^{-D}.
       \qquad}                                                        \tag{1}
$$
常数可依赖 $N,\beta$、参数区间、$\epsilon,\delta,D$。两个方向上的场变化均可使用。这里改变的是纵场，两边真实逆温度相等。

## 对任意递增边测试的单点比较

固定 $a$，各边强暂记为 $J_e$，开边权为 $w_e=e^{2J_e}-1$，边测试为 $B$。写 $\phi$ 为 FK 律，$P=\phi B$。在正边强处
$$
       \partial_{J_e}P=\frac{2(1+w_e)}{w_e}
                                      \operatorname{Cov}_\phi(B,\omega_e).
$$
此导数非负。若增大另一条边 $f$ 的权，新律是旧律和旧律给定 $\omega_f=1$ 的混合，旧律系数至少为 $e^{-2\Delta J_f}$，这是配分之比的倒数。两律内的协方差非负，且两个均值都在条件化后增大，因此新导数至少是旧导数的 $e^{-2\Delta J_f}$ 倍。若增大 $e$ 本身，写 $r$ 为开闭两份部分配分在去掉 $w_e$ 后的比，$0<r\le1$。导数等于
$$
       \frac{2(1+w_e)r}{(1+w_e r)^2}
                 [\phi(B\mid\omega_e=1)-\phi(B\mid\omega_e=0)] .
$$
中括号与 $r$ 都不依赖 $J_e$，同一比较成立。零边强由连续性得到。因而当只增加一个 $a_i$ 时，
$$
               0\le\partial_i P_\gamma(a)\le C\partial_i P_\gamma(a'),
                                                                    \tag{2}
$$
只用了至多六条边及 $\partial_i J_{ij}=\gamma a_j$。这不要求一个双副本的正系数公式。

令 $0<v\le1$，区间 $[\gamma,\gamma+v]$ 仍在所取紧集内。记
$$
          F=\frac1v\int_\gamma^{\gamma+v}P_\alpha\,d\alpha,
                          \qquad P=P_{\gamma+v}.
$$
则 $P_\gamma\le F\le P$，(2) 传给 $F$，并且逐构形有
$$
          \sum_i a_i\partial_i F
                =\frac2v\int_\gamma^{\gamma+v}
                             \alpha\,\partial_\alpha P_\alpha\,d\alpha
                \le C v^{-1}P.                                      \tag{3}
$$
所以可以使用[平面条件化后的横向配对 (4)](cone.md#单轴递增测试的二阶配对)。

## 纵场导数

置 $t=hL^2$、$M=\mu_h T_i$、$V=L^3$。对二次幂 $1\le n\le L$，按[不变块 (2)](../thermal/shell.md#不变块)的平移平均定义
$$
    \mathcal A_n=\tfrac12\operatorname{Av}\sum_B |B||\bar s_B|^2,\qquad
    \mathcal H_n=\tfrac12\operatorname{Av}\sum_B |B||\bar s_B-MT|^2.
$$
其中 $B$ 是边长 $n$ 的铺砌块，$T$ 在向量式中指单位轴。有
$$
  \mathcal A_n-\mathcal H_n=M\sum_i T_i-VM^2/2,\qquad
     M L^2\,\partial_t\mu_h F=
                      \operatorname{Cov}_{\mu_h}(F,\mathcal A_n-\mathcal H_n).
                                                                    \tag{4}
$$
$M$ 在所取场上一致离零，见[小场选向 (4)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/torus.md#一零频的选择)。对任意固定 $q>1$，
$$
 \begin{aligned}
  \|\mathcal A_n-\mu_h\mathcal A_n\|_q
           &\le C_q\sqrt{V n}\log(2L),\\
   \Big\|\sum_i f_i(T_i-M)\Big\|_{2q}&\le C_q L^2
                             \qquad (|f_i|\le1).
 \end{aligned}                                                       \tag{5}
$$
第一式将[有限图高矩 (2)](../thermal/finite.md#实倾斜下的矩)在零倾斜下对 $\mathcal A_j-\mathcal A_{2j}$ 从 $j=1$ 加到 $n/2$，$\mathcal A_1=V/2$。第二式直接用[局部读数的二阶尺度 (1)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/rotation.md#两阶共同旋转导数和局部涨落的大小)第二行，纵向分量的一阶共同旋转导数均值为零。两式都允许 $h\ge L^{-2}$ 及本页的上端。实、虚部可分开。

令 $S_b(k)=\sum_i e^{\mathrm i k\cdot i}(s_i-\mu_h s_i)_b$，取以 $T,Y$ 为前两轴的正交基。则
$$
  \mathcal H_n=\frac1{2V}\sum_{k,b} W_n(k)|S_b(k)|^2,\qquad
  W_n(k)=\left|n^{-3}\sum_{i\in[0,n)^3}e^{\mathrm i k\cdot i}\right|^2,
  \qquad V^{-1}\sum_k W_n(k)=n^{-3}.
$$
横轴用[(4)](cone.md#单轴递增测试的二阶配对)，有 $V/(h\sqrt{hV})\le L^{9/2}$。纵轴用 (5) 及 Hölder。结合第一份不变块界，(4) 给出
$$
 \boxed{\quad
   |\partial_t\mu_h F|
      \le C_q\left[
           \sqrt{n/L}\log(2L)+(L/n)^3
                 \left(\frac1{\sqrt L\,v}+\frac1L\right)\right]
                                 (\mu_h P)^{1-1/q}.
       \quad}                                                         \tag{6}
$$
此式对测试只用了 (2)–(3)。在右侧保留 $\mu_h P$ 的幂次使很稀少的事件也能比较。

## 在耦合区间内迭代

令 $S(a)=\sup_{h\in I_L}\mu_h P_a$，固定目标场 $h'$。将 $u$ 均分成固定的 $K$ 份，每份 $v=u/K$。取 $n\asymp L^{1-2\epsilon/7}$，令 $\delta_0<\epsilon/28$ 且满足 (5)。将 (6) 在长度至多 $L^\delta$ 的 $t$ 区间积分，利用两端的夹逼得
$$
       S(a)\le \mu_{h'}P_{a+v}
                 +C_{K,q} L^{-\epsilon/14} S(a+v)^{1-1/q}
$$
于 $a=\gamma,\ldots,\gamma+(K-1)v$，步长 $v$。取 $c=\epsilon/28$。对给定 $D$，选 $q$ 充分大，使 $0\le x\le1$ 时
$L^{-2c} x^{1-1/q}\le L^{-c}x+L^{-D}$，可在 $x=L^{-cq}$ 处分开。再取固定 $K>D/c$，每步把首项放大至 $\mu_{h'}P_{\gamma+u}$，迭代至最后用 $S\le1$ 即得 (1)。
