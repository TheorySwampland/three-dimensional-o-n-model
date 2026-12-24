# 由实场桥的亲和度控制四荷接触

**研究推导，待复核。** 取三维最近邻零场单位球面，固定有限 $N\ge3$，用[偶周期磁化率端点](../../continuity/endpoint.md#定理) $\beta_*$ 的平移不变态。先送偶周期热力学极限，再看 $R\to\infty$。以下都不假设 W，也不需要二荷纪录。

取 $X=\sqrt2\,s^1$，$z=s^1+\mathrm i s^2$，非负窗 $f$ 支在 $[-C R,C R]^3$ 且 $f_i\le C R^{-5/2}$。取格点子集 $B\subset\{i:f_i\ge c R^{-5/2}\}$，$c>0$。固定 $c,C$，定义
$$
 \begin{aligned}
     V&=\langle X_f^2\rangle,\qquad
     D=V^2-\langle X_f^4\rangle/3,\\
     A&=\frac1{4!}\sum_{i\in B}\langle z_i^4\bar z_f^4\rangle
       =\int\sum_{i\in B}T_i^0T_i^1\,d\Pi_2 .
 \end{aligned}
$$
$\Pi_2$ 是只除一次真空配分的两条指定普通桥，均用 $X$ 单位，端点均取 $f$。$T_i^a$ 为单条桥的实际时间，最后一步见[两处同点切口](../plateau/score.md#用于四个同点切口)。$V$ 允许趋零，$D$ 是**未重定方差**的亏损。

## 结论

对 $R\ge2$ 有
$$
    \boxed{\qquad
          (A/R)^2\lesssim D\sqrt{\log(2R)} .
         \qquad}                                                     \tag{1}
$$
特别令 $R=2^j$，由[磁四阶累积量的平方可和 (2)](four.md#结论)，
$$
     \boxed{\qquad
           \sum_{j\ge1}\frac1j\,\sup_{f,B}(A/R)^4<\infty .
           \qquad}                                                   \tag{2}
$$
因此正接触在红外单位下不能在任何 $\sum 1/j=\infty$ 的尺度集上有一致正下界。证明中的场强约为 $(\log R)^{1/4}$，只比较同一条桥的两份分布。单用零场中心读数的方差和余图磁矩误差只能给 (1) 右边的对数一次幂，不能用于 (2)。

## 读数的均值

以下都在足够大的偶周期图上使用。令 $w_i=\langle z_i\bar z_f\rangle$，写
$$
 \begin{aligned}
   P(t)&=\langle e^{tX_f}\rangle,\qquad s=t^2/2,\quad t>0,\\
   E_i&=V w_i-\tfrac12\langle z_i z_f\bar z_f^2\rangle,
               \qquad L=\sum_{i\in B} w_i^3 E_i .
 \end{aligned}
$$
有 $E_i\ge0$，$\sum_i f_i E_i=D$。因 $w_i\lesssim R^{-1/2}$，$i\in B$ 时 $w_i^3\lesssim R f_i$，故 $L\lesssim R D$。[同号导数比较](../plateau/row.md#有限图)还给 $0\le A\le\sum_{i\in B}w_i^4\lesssim R$。

用[多桥中心标记](../plateau/score.md)的
$$
    S=\sum_{i\in B}
      \left(T_i^0-\tfrac{N/2+2}{2}(T_i^0)^2\right),
       \qquad R_t=\langle e^{t X_f}\rangle_{q_0}/P(t),
$$
其中 $q_0$ 为扣完第一条桥后剩余的平方半径。$\Pi_1$ 的总质量是 $V$，$\int S\,d\Pi_1=0$。有
$$
            \int S R_t\,d\Pi_1\ \ge\ s(A-4sL).                     \tag{3}
$$
确实，令 $m_k=\|\Pi_k\|=\langle X_f^{2k}\rangle/(2k-1)!!$，$m_0=1$，$C_B=\sum_{i\in B}T_i^0T_i^1$。按该文 (1)，
$$
 \int S\,d\Pi_{k+1}=k\int C_B\,d\Pi_{k+1}
       \ge k(m_{k-1}A-4(k-1)m_{k-2}L)\qquad(k\ge1),
$$
$k=1$ 时略去末项。原式按 $f/\sqrt V$ 使用再乘回各自次数，零窗显然。乘 $s^k/k!$ 求和并除以 $P(t)=\sum m_k s^k/k!$ 即得 (3)，因[等式 (3)](../plateau/tilted.md#先抽外场给出的其余桥)对读数的正负部均成立。

## 读数的二阶矩

令 $K_{ij}(t)$ 为带场的横向实色二点。由[纵场两点估计 (1)](../plateau/row.md#有限图)，对 $x,y\in B$，
$$
        K_{xf}(t)\le w_x\lesssim R^{-1/2},\qquad
        \frac{2}{t^2}\langle z_xz_y\rangle_t\le w_xw_y\lesssim R^{-1}.
$$
把这两项用于[三种配对质量 (2)、(5)](../plateau/tilted.md#头两阶)，每对 $i,j$ 在复检验中取 $a^2=R K_{ij}(t)$，零值时取极限。该文 (1) 以及[逐行求和 (2)](../plateau/row.md#在三维盒内求和)给出
$$
 \begin{aligned}
     \int S^2 R_t\,d\Pi_1
       &\lesssim\sum_{i,j\in B}\left(
             \frac{K_{ij}(t)^3}R+
             \frac{t^2 K_{ij}(t)^2}{R^2}+
             \frac{t^4 K_{ij}(t)}{R^3}\right)\\
       &\lesssim R^2\big(\log(2R)+s^2\big).
 \end{aligned}                                                       \tag{4}
$$
此式也用于 $t=0$。逐行界节省了一次 $t^2$。若直接对逐项上界取三次方，最后一项会增长为 $s^3$。

## 合并

[两个实场的亲和度 (2)](../plateau/affinity.md#两个实场)给
$$
                    \int(\sqrt{R_t}-1)^2 d\Pi_1\le sD.
$$
确实对 $V>0$，按 $f/\sqrt V$ 及 $t\sqrt V$ 引用，亏损为 $D/V^2$，再乘回单桥总质量 $V$。以 $(R_t-1)=(\sqrt{R_t}-1)(\sqrt{R_t}+1)$ 用 Cauchy，结合 (3)、(4) 得
$$
           A/R \lesssim s D+
                 \sqrt{D\big(\log(2R)/s+s\big)} .
$$
取 $s=\sqrt{\log(2R)}$。若 $sD\le1$，平方即可，反之用 $A/R\lesssim1$。所得不等式只含零场有限支撑的物理矩，可直接送热力学极限。这就证明 (1)。
