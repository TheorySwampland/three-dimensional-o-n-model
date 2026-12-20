# 单环增广矩阵的零方向与二阶差商

本页接续[单环矩阵分解](cycle-matrix.md)。仍取 $N\ge3$、有限正强度单环。目标是检验该文的二次型 $\mathcal Q$ 是否半正定。下面给出一个只用两条弧的标量函数及一阶导数的充分条件。其余项有精确的零方向。条件尚未在全部参数上证明。

## 记号

固定次数 $m\ge0$ 时暂略该下标，右上标 $+$ 在本页表示把次数增一。置
$$
 \begin{gathered}
  h=N-1+2m,\quad H=h+2,\quad
   a=u_m(A),\quad b=u_m(B),\quad t=a^+,\quad u=b^+,\\
  \alpha=\gamma_{m+1},\qquad\beta=\mu_{m+1},
         \qquad \Delta=\beta-\mu_m .
 \end{gathered}
$$
$p=p_m,\ \pi=\pi_m,\ g=g_{pq}$ 以及 $s=\pm1$ 如前。$A$ 弧的两端响应与其系数为
$$
 \begin{gathered}
  Q^A(h)=\frac h2\frac{1-s a}{1+s a},\qquad
       d_A=Q^A(H)-Q^A(h),\qquad
       D=1+Q^A(h)+Q^B(h),\qquad D^+=D+d_A+d_B,\\
  c^A=\pi[g-b_m(B)],\qquad
  S_m^A=\sum_{j=0}^m h_j
             (\gamma_j c_j^A-\mu_{j+1}c_{j+1}^A).
 \end{gathered}                                                       \tag{1}
$$
$B$ 弧的记号交换两侧定义。$Q^A(h)$ 对连续的 $h>0$ 也有定义，只需将 $a$ 换成相应 Bessel 比的乘积，
$$
      a(h)=\prod_{J\in A}\frac{I_{(h+1)/2}(J)}{I_{(h-1)/2}(J)} .
$$
这里以及以下涉及两端读数时，$Q,D,d_A,d_B$ 均依赖 $s$。其余用[原来的 $X_m,Y_m,w_m,r_m^A,r_m^B$](cycle-matrix.md#余下的端点矩阵)，特别要保留 $Y_m$ 定义中的负号。

## 系数的正号

有 $S_m^A>0$。事实上令 $\Omega_m=\sum_{j\le m}c_j^A$，由[球谐单调性](cycle.md#单调性)，$c_j^A$ 从正变负且总和零，所以 $\Omega_m>0$。用
$h\gamma_m-(h-2)\mu_m=N-1$ 得
$$
        S_m^A=(N-1)\Omega_m-h\mu_{m+1}c_{m+1}^A .                      \tag{2}
$$
若 $c_{m+1}^A\le0$ 已证。若 $c_{m+1}^A>0$，由 $c_j^A/\pi_j$ 与 $\pi_j/d_j$ 随 $j$ 不增，此处 $d_j$ 表示球谐维数，
$$
        \Omega_m\ge\frac{c_{m+1}^A}{d_{m+1}}\sum_{j\le m}d_j .
$$
又 $(N-1)\sum_{j\le m}d_j=h\mu_{m+1}d_{m+1}$，由相邻两项维数关系望远镜求和得到。这里连通性保证前一不等式严格。总和 $\lim_m S_m^A=0$ 由 (2) 及球谐系数的快速衰减得到。

$d_A>0$ 来自正能量的严格增加。具体取[半轴表示](cycle-matrix.md#共用的预解式)，删去两端额外的两条半轴，只保留每条实际边的能量。固定两端的和差归一方向 $e_s$。消去所有内部变量后，能量为
$$
  e_s^\mathsf T\left[h(E^\mathsf T K_m^A E)^{-1}
                       -\tfrac h2 I\right]e_s=Q^A(h).
$$
对连续 $h$ 同样成立。增大 $h$ 时，在新最小函数上比较两次能量，由其平方积分严格正而得结论。


## 二阶差商

记 $z_0=h^2,z_1=(h+2)^2,z_2=(h+4)^2$，置
$$
  q(z)=Q^A(\sqrt z),\qquad
  \chi_m^A=\frac{z_2-z_1}{z_1-z_0}\frac{d_A}{d_A^+}
     \left[1-(z_2-z_0)
          \left(\frac1{z_2-z_1}-\frac{q'(z_2)}{d_A^+}\right)\right]-1 .
                                                                         \tag{3}
$$
令
$$
      x_m=\frac{X_{m+1}-X_m}{d_A},\qquad
      y_m=-\frac{Y_{m+1}-Y_m}{d_B}.
$$
则 $\chi_m^A\ge0$，且
$$
 \boxed{\quad
  \mathcal E_A\ \ge\ \sum_{s,m} S_m^A d_A
       \left[x_m^2+\frac{(x_{m+1}-x_m)^2}{\chi_m^A}\right].
 \quad}                                                               \tag{4}
$$
$\chi=0$ 时对应的分子必为零，该分式按零处理。$B$ 弧交换 $x,y$ 同理。

**证明。** 两端规定任意值，仍删去端点额外半轴，使用半轴的分段线性近似。把两端以外的变量称为内部变量。矩阵为 $B+zM$，$B\succeq0,M\succ0$。先通过内部变量加上两端值的线性函数消去 $M$ 的内外混合块，再只对内部变量合同变换，把内部块化成对角元为 $\lambda_\nu+z$ 的对角矩阵，$\lambda_\nu\ge0$。若以 $c_\nu$ 为该变量同两端的耦合列，以 $f_\nu$ 为测试列 $V_A$ 在该变量上的系数，则

* 两端的等效精度为
  $P(z)=B_0+zM_0-\sum c_\nu c_\nu^\mathsf T/(\lambda_\nu+z)$，$M_0\succ0$。
* 测试列在固定两端时的条件方差为
  $R(z)=\sum f_\nu^2/(\lambda_\nu+z)$。
* 测试列作用于内部最小能量解，所得关于两端的线性函数，其系数列为
  $F(z)=F_0-\sum f_\nu c_\nu/(\lambda_\nu+z)$。

在近似极限中 $P(z)$ 在 $e_s$ 基下为对角矩阵，对角元为 $q(z)$。$R(h^2)$ 趋于 $V_A^\mathsf T K_m^{A,\circ} V_A/h$，而 $e_s^\mathsf T F(h^2)$ 趋于 $X_m$。这些由消去边的辅助变量后回到路径高斯模型得到，删去端点额外半轴不改变固定两端时的均值与方差。极限还保留 $P'(z_2)$，因为对每个向量 $v$，$v^\mathsf T P(z)v$ 为凹函数，逐点收敛到可微函数，用两侧割线夹住导数即可。

设 $\delta_m(\lambda)=1/(\lambda+z_0)-1/(\lambda+z_1)$。另将 $M_0$ 按列平方分解，给这些列加上 $\lambda=\infty$ 的标签，置对应的 $f_\nu=0$，规定 $\delta_m(\infty)=z_1-z_0$。有限近似下有
$$
 \begin{aligned}
    R(z_0)-R(z_1)&=\sum_\nu f_\nu^2\delta_m(\lambda_\nu),\\
    F(z_1)-F(z_0)&=\sum_\nu c_\nu f_\nu\delta_m(\lambda_\nu),\\
    P(z_1)-P(z_0)&=\sum_\nu c_\nu c_\nu^\mathsf T\delta_m(\lambda_\nu).
 \end{aligned}
$$
按内积权 $\delta_m$ 考虑标号 $\nu$ 上的函数。在这个空间中取四个函数
$$
   c_{\nu,s}=e_s^\mathsf T c_\nu,\qquad
     c_{\nu,s}\left(\frac{\delta_{m+1}}{\delta_m}
                                     -\frac{d_A^+}{d_A}\right),
                              \qquad s=\pm1 .
$$
其 Gram 矩阵在极限中为对角阵，前一类模方为 $d_A$，后一类模方为 $(d_A^+)^2\chi_m^A/d_A$。第一类之间以及与第二类的内积直接由 $P$ 的两个相邻增量得到。第二类间用恒等式
$$
 \begin{aligned}
  \sum_\nu c_\nu c_\nu^\mathsf T\frac{\delta_{m+1}^2}{\delta_m}
   =\frac{z_2-z_1}{z_1-z_0}
    \left[P(z_2)-P(z_1)-
      (z_2-z_0)\left(\frac{P(z_2)-P(z_1)}{z_2-z_1}-P'(z_2)\right)\right].
 \end{aligned}
$$
它是把 $\delta_{m+1}/\delta_m$ 写成
$\frac{z_2-z_1}{z_1-z_0}(1-\frac{z_2-z_0}{\lambda+z_2})$ 的结果，包括无穷远处的项。

$f_\nu$ 与这两类向量的内积在极限中为 $d_A x_m$ 与 $d_A^+(x_{m+1}-x_m)$。把 $f$ 也加入 Gram 矩阵后取极限，半正定性给出对 $R(z_0)-R(z_1)$ 的下界，即 (4) 对应的单次项除以 $S_m^A$。最后由[路径内部项 (6)](cycle-matrix.md#两个半正定项)和 (1) 分部求和，
$$
                   \mathcal E_A=\sum_m S_m^A[R(z_0)-R(z_1)]
$$
此处 $R$ 已取极限。结合 $S_m^A>0$ 即得 (4)。


## 零方向

对各个 $s$ 单独写
$$
 \begin{gathered}
   C_m=S_m^A-r_m^A(D+d_A)=S_m^B-r_m^B(D+d_B),\\
   \sigma_m=(X_m-Y_m)/D,\qquad
      U_m=d_A(x_m-\sigma_m),\qquad V_m=d_B(y_m-\sigma_m),\\
  W_m=w_m D,\qquad \eta=\frac{s-g}{N+sg}.
 \end{gathered}                                                        \tag{5}
$$
$V_m$ 在此是标量，区别于路径内部的测试列。则有精确恒等式
$$
 \begin{aligned}
 \mathcal R_s+\sum_m (S_m^A d_A x_m^2+S_m^B d_B y_m^2)
   ={}&\sum_m\left[\left(\frac{S_m^A}{d_A}-r_m^A\right)U_m^2+
                   \left(\frac{S_m^B}{d_B}-r_m^B\right)V_m^2-
                      \frac{C_m}{D^+}(U_m+V_m)^2\right]\\
      &-\eta\sum_{i<j}W_i W_j(\sigma_i-\sigma_j)^2 .
 \end{aligned}                                                        \tag{6}
$$
这里 $\mathcal R_s$ 由[两端矩阵 (9)](cycle-matrix.md#余下的端点矩阵)给出。(6) 和 (4) 中额外的二阶差商在
$$
         X_m=Q^A(h)+1/2,\qquad Y_m=-Q^B(h)-1/2                        \tag{7}
$$
都取零，且其极化与任意其它输入也为零。也可把所有 $X,Y$ 同加一个常数。此处 (7) 是标量判据的零方向，不断言其一定能由原来的有限点测试列产生。

**系数核对。** 置
$$
    L_m=\sum_{j\le m}[g\pi_j-p_j(a_j+b_j)] .
$$
$\Omega_m=L_m+p_m a_m$，由 $\pi_{m+1}\beta=p_m a_m b_m$ 即得。于是
$$
 \begin{aligned}
   S_m^A&=(N-1)L_m+p a[N-1+h\beta+h\alpha b u-hg b],\\
    r_m^A(D+d_A)&=p\alpha a[H+2s b-h t b].
 \end{aligned}
$$
两式相减，得
$$
          C_m=(N-1)L_m+p ab[\alpha h(t+u)-h g-2s\alpha] .
$$
此式在两弧互换下对称，证明 (5) 中的两种写法相等。另有
$$
 \begin{aligned}
   W_m &= w_m+h p(1-ab), & \sum_m W_m &= N+sg,\\
  C_m-C_{m-1}
     &=w_m[(g-s\Delta)D+(s-g)]-r_m^A(D+d_A)-r_m^B(D+d_B).
 \end{aligned}                                                        \tag{8}
$$
第一行用 $\sum p(1+ab)=1$ 和
$\sum h p(1-ab)=(N-1)\sum\pi$。第二行取 $C_{-1}=0$，在 $C_{m-1}$ 的第二项用
$p_{m-1}a_{m-1}b_{m-1}=\pi_m\mu_m,\ \alpha_{m-1}=\gamma_m$，再代入 $L_m-L_{m-1}$。整理时可用
$N-1+h\beta=H\alpha$ 和 $(h-1)\Delta=1-2\beta$。

**配方。** 以 $\sigma=\sigma_m$ 为当前斜率，$X_{m+1}-Y_m=D\sigma+d_A x_m$。将相应负平方改写为
$$
 -r_m^A(D\sigma+d_A x_m)^2
    =r_m^A D d_A(x_m-\sigma)^2-
       r_m^A(D+d_A)(D\sigma^2+d_A x_m^2).
$$
对 $B$ 同理。保留两个正平方，合并 $S_m^A,S_m^B$ 项后剩余
$C_m(d_A x_m^2+d_B y_m^2)$。$\sigma_m^2$ 的系数用 (8) 第二行得到
$D(C_m-C_{m-1})-(s-g)W_m$。将后项与 $\eta(\sum W_m\sigma_m)^2$ 合并，就得到 (6) 的末行。前项分部求和后，用
$$
 \begin{aligned}
  D^+\sigma_{m+1}&=D\sigma_m+d_A x_m+d_B y_m,\\
  d_A x_m^2+d_B y_m^2+D\sigma_m^2-D^+\sigma_{m+1}^2
         &=U_m^2/d_A+V_m^2/d_B-(U_m+V_m)^2/D^+
 \end{aligned}
$$
用到 $U_m+V_m=D^+(\sigma_{m+1}-\sigma_m)$。于是 (6) 中 $(U_m+V_m)^2$ 的系数为 $-C_m/D^+$。其余两项分别由
$r_m^A D+C_m=S_m^A-r_m^A d_A$ 和 $B$ 弧的对应式给出。


## 反对称通道的正性

**定理。** 对任意 $N\ge3$ 和任意非均匀正强度有限单环，$s=-1$ 时 (6) 非负。即[单环增广矩阵](cycle-matrix.md#端点修正)中，端点反对称通道的余项 $\mathcal R_-$ 由 (4) 两条弧上相应的一阶差商完全控制，无需二阶差商。

### 局部行列式

在 (6) 的求和中视 $U_m,V_m$ 为任意两个实数，其二阶系数矩阵为
$$
 M_m=
   \begin{pmatrix}S_m^A/d_A-r_m^A&0\\0&S_m^B/d_B-r_m^B\end{pmatrix}
       -\frac{C_m}{D^+}\begin{pmatrix}1&1\\1&1\end{pmatrix}.
$$
由 (5) 直接展开得
$$
           d_A d_B D^+\det M_m
                = D(S_m^A S_m^B-r_m^A r_m^B d_A d_B).                 \tag{9}
$$
若右端严格正，矩阵必正定。确实 $C_m\ge0$ 时任一对角元都严格正，例如第一个等于
$r_m^A D/d_A+C_m(1/d_A-1/D^+)$。$C_m<0$ 时 (9) 的右端为正保证至少一边的 $S_m^A/d_A>r_m^A$ 或 $S_m^B/d_B>r_m^B$，相应对角元严格正。

引入
$$
                 f_s(b,u)=1-bu+s(h+1)(b-u).
$$
由 $d_B=f_s(b,u)/[(1+s b)(1+s u)]$，
$$
            r_m^A r_m^B d_A d_B=(p\alpha)^2 a b f_s(a,t) f_s(b,u).
                                                                         \tag{10}
$$
下面对 $s=-1$ 证明
$$
                       S_m^A>p\alpha a f_-(b,u) .                    \tag{11}
$$
交换两弧即得另一半，而 (6) 末行的系数 $-\eta>0$。这将证明定理。


### 前缀和的局部下界

简写 $B_j=b_j(B)$，即 $B_m=\gamma_m b+\mu_m/b_{m-1}$，其中 $b_{m-1}=u_{m-1}(B)$。以 $P_j=\sum_{i\le j}\pi_i$ 为累积分布，令 $\tau=N-1$。由
$\pi_i/d_i$ 不增及前面的维数求和，
$$
                   \tau P_m\ge h\mu_{m+1}\pi_{m+1}=h p ab .
$$
由 $g=\sum\pi_i B_i$ 与 (2) 分部求和，记 $T=\tau P_m-hpab$，得
$$
 S_m^A=
     \sum_{j\le m} (B_{j+1}-B_j)(\tau-T)P_j+
     \sum_{j>m} (B_{j+1}-B_j)T(1-P_j).
$$
例如 $S_m^A$ 是 $B_i$ 与 $-\tau\mathbf 1_{i\le m}+h\mu_{m+1}\mathbf 1_{i=m+1}$ 在律 $\pi$ 下的协方差，对 $B_i$ 写阶跃分解即得。两和各项都非负，且
$(\tau-T)P_m=hpab+T(1-P_m)\ge hpab$。只保留 $j=m$ 给出
$$
                          S_m^A\ge h p ab(B_{m+1}-B_m).                \tag{12}
$$

### 一条弧上的三次比较

为完成 (11)，直接整理相邻三次球谐商，得
$$
 \begin{aligned}
  h b(B_{m+1}-B_m)-\alpha f_-(b,u)
      &=(\tau+m)(1-b)(b-u)\\
      &\quad+\frac{m}{h-1}
                    \left[h-1+b^2-\frac{h b}{b_{m-1}}\right] .        \tag{13}
 \end{aligned}
$$
$m=0$ 时略去末项。第一项由球谐商严格递减而严格正。

第二项的括号也非负。先看一条强度 $J>0$ 的边，记 $v$ 为其第 $m$ 个比，$v_-$ 为前一个。Bessel 递推给 $1/v_-=v+(h-1)/J$。又 $v$ 是 $N+2m$ 维球面单自旋在外场 $J$ 下的均值，故
$$
              1-v^2-hv/J=\partial_J v>0 .
$$
这来自球面分部积分和纵向方差，亦见[球面单点函数](parallel.md#球面单点函数)。于是
$$
                  v/v_-\le (h-1+v^2)/h .
$$
将各边相乘，用
$$
    (1-\theta+\theta x)(1-\theta+\theta y)
       \le 1-\theta+\theta xy \qquad(0\le x,y,\theta\le1)
$$
逐边合并，取 $\theta=1/h$ 即得所求。由 (12)、(13) 证得 (11)，完成反对称通道的证明。

**特别情形。** 若给定 $V$ 的测试使 $s=+1$ 时所有次数的 $X_m=Y_m=0$，则 $\mathcal Q(V)\ge0$。例如两条弧各自的边序列都关于中点对称，测试关于同时反转两条弧的反射是奇的，此时将两端的系数都放在同一条弧上即满足该条件。一般测试还需处理对称通道。
