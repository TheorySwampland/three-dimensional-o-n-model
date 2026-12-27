# 有正有负的二秩单列测试有严格余量，支集代价为多项式

**研究推导，待复核。** 直接依赖[单平面插值和矩界](shadow.md)及[外积恒等式](../centerlift/compound.md#两个轴上的外积)。有限零场铁磁单位球面图，取 $d\ge3$，支集大小 $m\ge1$。允许全图和全部耦合任意。写 $X,Y$ 为自旋矩阵 $U$ 的两根正交列，$K=E XX^{\mathsf T}$。

## 任意实阵的下界

给支在这 $m$ 个位置构成的方块中的任意实阵 $A$，不要求对称。置 $\delta_{ij}^2=E|s_i-s_j|^2$，$\mathcal F$ 为全部 $|f_i|\le1,\ |f_i-f_j|\le\delta_{ij}$ 的实表。则
$$
  \boxed{\quad
      d^2\|K^{1/2} A K^{1/2}\|_{\rm op}^2
       \ \le\ \sup_{f,g\in\mathcal F}|f^{\mathsf T}Ag|^2
       \ \le\ C_d m^{a_d} E(X^{\mathsf T} A Y)^2,\qquad
         a_d=\begin{cases}36,&d=3,\\12,&d\ge4.\end{cases}
       \quad}                                                       \tag{1}
$$
首式只因 $\sqrt d\,K^{1/2}$ 的每一行模为一，两行差的模是 $\delta_{ij}$，故它把欧氏单位球映入 $\mathcal F$。三维只比较最左和最右时，指数可取 $30$。

反向也有
$$
     E(X^{\mathsf T} A X)^2+ E(X^{\mathsf T} A Y)^2
             \le C_d m^{14}\|K^{1/2} A K^{1/2}\|_{\rm op}^2 .         \tag{2}
$$
确实可将 $K$ 限于指定支集的主子阵，不改上述范数，由极分解即可。有限强度时该阵严格正定。将 $K^{1/2} A K^{1/2}$ 作奇异值分解，得到 $A$ 是至多 $m$ 个外积的和，每个因子在 $K$ 范数下归一，前面的系数至多为所列算子范数。按[单平面四阶界](shadow.md#矩界)及 Cauchy 每一项的二阶范数至多再乘 $C_d m^6$。取和即得。

## 插值时的线性部分也留在同一平面

在[圆上插值](shadow.md#圆上的有号插值)的记号中，随机平面为 $P$，用 $z_i=r_i e^{\mathrm i\theta_i}$ 记投影。给任一 $f\in\mathcal F$，仍可写成
$$
          f_i=c\cdot s_i+\sum_o\beta_o |s_i\cdot\xi_o|,\qquad
             c\in P,\quad |c|^2+\sum_o\beta_o^2
                  \le C\left(\frac1{\max_i r_i^2}+
                                  \sum_{i<j} R_{ij}^2\right).        \tag{3}
$$
这里 $\xi_o$ 在 $P$ 中垂直于 $z_o$，$R_{ij}=(\delta_{ij}+|s_i-s_j|)/(r_i r_j|\sin(\theta_i-\theta_j)|)$。取 $a$ 使 $r_a$ 最大，$c=f_a z_a/r_a^2$ 用平面实向量解释。令 $\phi_i=(f_i-c\cdot s_i)/r_i$。$\phi_a=0$，并且
$$
      |\phi_i-\phi_j|\le C R_{ij}|\sin(\theta_i-\theta_j)| .
$$
事实上 $|f_i/r_i-f_j/r_j|$ 如原证明，另有
$$
   |c|\,|z_i/r_i-z_j/r_j|
      \le \frac{|z_i-z_j|}{r_a\sqrt{r_i r_j}}
      \le \frac{|s_i-s_j|}{r_i r_j}.
$$
长于 $\pi/2$ 的间隙若存在，设长度为 $l$。其两端到 $a$ 的模 $\pi$ 角距离均至多 $\pi-l$，故两个端点值的绝对值分别至多 $C R_{ia}\sin l$，$i=a$ 时取零。这样同样支付该段的两端导数，其余间隙与原证明相同。$m=1$ 时只取线性项。

## 四维起同时取两张平面

独立于自旋抽 Haar 正交四标架，前两根张成 $P$，后两根张成 $Q$。对两张平面都要求 (3) 右端至多 $C_d m^4$，以充分大的常数，事件 $E_*$ 的概率至少一半。确实[截断式 (3)](shadow.md#同一张平面图上的各根垂线)中将截断点常数放大，再在截断后用 Markov 不等式即可，另要求每张平面的第一点投影有固定正下界。两个平面之间不要求独立。

写 $L_o(i)=|s_i\cdot\xi_o|$，$M_j(i)=|s_i\cdot\eta_j|$ 分别是两平面的垂线读数，列表各再添两根本平面基向量的有号读数。则每一对均有
$$
                  E |L_o^{\mathsf T} A M_j|^2
                               \le C_d m^2 E(X^{\mathsf T} A Y)^2.   \tag{4}
$$
先只换 $P$ 的绝对值。给定两张平面及 $s_o$，再给定其余点在 $\xi_o^\perp$ 的投影。第二表所有系数已固定，因为 $Q\perp P$。沿 $\xi_o$ 的符号是零场铁磁 Ising，故和[单平面式 (4)](shadow.md#同一张平面图上的各根垂线)完全一样，绝对值读数可以换成带号的 $s_i\cdot\xi_o$，损失至多 $m$。取回期望后在另一平面同样处理。已换好的第一表这时也只读正交补。对原来就是有号读数的一边无需这一步。余下两张表用两根相互正交的单位轴读数，轴可以依赖自旋。将其双线性式平方上界为
$$
            \|U^{\mathsf T} A U-I\,\operatorname{tr}
                                   (U^{\mathsf T} A U)/d\|_{\rm HS}^2 .
$$
该项期望至多是 $C_d E(X^{\mathsf T}A Y)^2$。确实每个非对角元由对称性有相同二阶矩，而两对角之差是转角 $\pi/4$ 后两个非对角元的和或其反号。故 (4) 成立。以上换号之前没有限制 $E_*$。

在 $E_*$ 上分别对 $f,g$ 用 (3)，则
$$
                |f^{\mathsf T} A g|^2
                 \le C_d m^8\sum_{o,j}|L_o^{\mathsf T} A M_j|^2 .
$$
取回平均，由 (4) 得 (1) 在 $d\ge4$ 的指数。

## 三维只取一张平面

取正交标架前两根张成 $P$，最后一根为 $\eta$。记 $M(i)=\eta\cdot s_i$。给定确定 $f\in\mathcal F$，置 $Z=f^{\mathsf T} A M$。按[四阶界](shadow.md#矩界)，
$$
                  \|Z\|_4\le C m^3\|Z\|_2,\qquad
                  \|Z\|_2^2=f^{\mathsf T} A K A^{\mathsf T} f .
$$
本步只限制 $\max r_i\ge c m^{-6}$ 以及所有 $R_{ij}\le C m^{14}$，记此事件为 $E_0$。其余事件概率由投影平方长度的 Beta 律及 $R_{ij}$ 的一次尾界至多为任意预定小常数乘 $m^{-12}$，故 $\|\mathbf1_{E_0} Z\|_2^2\ge\|Z\|_2^2/2$。为了不多损失一次支集计数，还要在 $E_0$ 上限制
$$
               1/\max r_i^2+\sum_{i<j}R_{ij}^2\le C' m^{28}.
$$
截断后后项的均值至多 $C m^{16}$，故可用 Markov 同时取得上面的概率界和二阶下界。现在按 (3) 只对第一表换号，(4) 的费用改为 $C m$。因此 $\|Z\|_2^2\le C m^{30} E(X^{\mathsf T} A Y)^2$。对确定 $f=\sqrt d K^{1/2}h$ 和任意单位 $h$，这已给出 (1) 最左至最右的比较。

三维时为得到 (1) 中间至最右的版本，再在第二表上用[原来的 (5)](shadow.md#圆上的有号插值)多损失 $m^6$。因此 (1) 中间至最右的指数是 $36$。

## 二秩中的符号

令 $A$ 为实对称矩阵，至多各有一个严格正、严格负的特征值，即可写成
$A=(p q^{\mathsf T}+q p^{\mathsf T})/2$，$p,q$ 都在该支集上。按[两轴外积公式](../centerlift/compound.md#两个轴上的外积)，
$$
 \begin{aligned}
        3W-V
      &=(p^{\mathsf T}K q)^2
                 +\tfrac14 E(X_pY_q-X_qY_p)^2,\\
     W&=E(X^{\mathsf T} A Y)^2,\qquad
               V=\operatorname{Var}(X^{\mathsf T} A X).
 \end{aligned}
$$
将 (1) 左右两端用于反对称阵 $p q^{\mathsf T}-q p^{\mathsf T}$。左端的算子范数平方恰是 $K(p,p)K(q,q)-K(p,q)^2$ 乘 $d^2$。另一方面有号窗的四阶界给 $W\le C_d m^{12}K(p,p)K(q,q)$。于是
$$
        \boxed{\qquad
             V\le(3-c_d m^{-12-a_d})W .
                \qquad}                                            \tag{5}
$$
特别在 $d\ge4$ 时损失是 $m^{24}$，若 $m=n^{o(1)}$，余量的倒数也是 $n^{o(1)}$。两列 $p,q$ 不要求任何符号。这个结论可以在真实单列图上逐张用于满足秩与支集条件的自选 Hessian。秩不限制时 (1)、(2) 只给两种范数在多项式损失内可比，没有给出 $3W-V$ 的正号。
