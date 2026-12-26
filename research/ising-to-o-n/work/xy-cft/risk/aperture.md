# 匹配记录的实场不能在高总强度下共居半球

**格点推导，待复核。** 任意有限最大度图上的 $O(N)$ 单位球面自旋，$N\ge2$，每点条件实场的模至多 $B$，相互作用是最近邻点积。亦可在无限图任一 Gibbs 态上只问有限个位置。以下给出[共同半圆](half.md)在选取真实观测时的一项限制。它不同于比较一批**预先固定的外角**。

## 结论

记真实先验为 $\mu$，使用任意随机报告 $Y$。在一份固定有限点集 $D$ 内，要求给定 $Y=y$ 后仍是原相互作用，只是加入了单点实场 $h_i=h_i(y)\in\mathbb R^N$。确切地说，给出 $D$ 外的真自旋后，内部后验对原条件律的密度正比于
$$
                      \exp\sum_{i\in D} h_i\cdot s_i .
$$
允许 $h_i$ 还依赖 $D$ 外的真自旋。无需 $Y$ 的各分量独立或报告预先按点分配。置
$$
        w_i=1\wedge |h_i|,\qquad n_i=h_i/|h_i|,\qquad
        S_D=\sum_{i\in D}w_i^2,\qquad
        B_D^-=\inf_{|e|=1}\sum_{i\in D}w_i(-e\cdot n_i)_+ ,
$$
零场处的 $n_i$ 任取。存在 $c,C>0$ 只依赖 $B,N$ 与图的最大度，使
$$
         \boxed{\qquad
           E\exp(c S_D-C B_D^-)\le C .
               \qquad}                                             \tag{1}
$$
如果每一份记录都可选一个共同的闭半球容纳这些场向，则 $B_D^-=0$，$S_D$ 有一致的正阶指数矩。甚至当 $S_D\ge L$ 时，$B_D^-$ 小于 $cS_D/(2C)$ 的联合概率至多为 $C e^{-cL/2}$。这里半球的选取可以用到全部实际报告，亦可依赖被给出的外部。

### 独立点集的两阶读数

将 $D$ 适当着色，使每色内部无边，颜色数 $K$ 有统一上界。先取一色 $A$ 并给出 $A$ 以外的真自旋。先验下 $A$ 内独立，单点密度正比于 $\exp(b_i\cdot s_i)$，$|b_i|\le B$。给出报告后依然独立，场变为 $b_i+h_i$。为准确去掉原场，取有限维实向量
$$
          T_i(s)=e^{-b_i\cdot s}
                   \left(s,\, ss^\top-\frac1N I\right).
$$
矩阵槽用 Hilbert–Schmidt 内积。此向量的模一致有界，先验下均值为零。后验均值记 $(M_i,Q_i)$。若 $H(r)$ 为均匀球面概率的单点配分，$r_i=|h_i|$，则
$$
 \begin{aligned}
  M_i&=a_i\,A_1(r_i)n_i,\qquad
  Q_i=a_i\,A_2(r_i)(n_i n_i^\top-I/N),\\
  a_i&=H(r_i)/H(|b_i+h_i|)\in[e^{-B},e^B] .
 \end{aligned}
$$
有 $A_1(r)\asymp1\wedge r$，$A_2(r)\asymp1\wedge r^2$。事实上 $A_1$ 是第一坐标 $X$ 在 $e^{rX}$ 下的均值，$A_2$ 是同一倾斜下 $(NX^2-1)/(N-1)$ 的均值。后者在正数处严格正，因为把 $X$ 改成绝对值后用严格递增的 $\cosh(r|X|)$ 加权。两项在零点由 Taylor 展开得相应阶数和正系数，在正无穷都趋于一，中间由连续性即得。

令 $M=\sum_A M_i,\ Q=\sum_A Q_i$。对任意单位向量 $e$，由 $A_2\le C_N A_1$，
$$
 \frac1N\sum_A a_i A_2(r_i)
       =-e^\top Qe+\sum_A a_i A_2(r_i)(e\cdot n_i)^2
       \le \|Q\|+C_N |M|+C_{N,B}\sum_A w_i(-e\cdot n_i)_+ .
$$
最后一步用 $u^2\le |u|=u+2u_-$ 于 $[-1,1]$。因此
$$
            S_A\le C_0\big(|M|+\|Q\|+ B_A^-\big).
                                                                    \tag{2}
$$
只看第一谐波并不够，因为相反场可以在同一个闭半球中。第二谐波保证这种抵消也要付出代价。

### 正的乘积测试

对固定单位向量 $u$，取充分小的 $\lambda>0$。先验与后验各自的独立性给
$$
  E\!\left[\prod_{i\in A}
      (1+\lambda u\cdot(M_i,Q_i))\,\middle|\,s_{A^c}\right]
    = E\!\left[\prod_{i\in A}
      (1+\lambda u\cdot T_i(s_i))\,\middle|\,s_{A^c}\right]=1 .
                                                                    \tag{3}
$$
第一步是对报告作真实平均。因此对每个 $u$，
$$
     E\!\left[
       e^{\lambda u\cdot(M,Q)-C_1\lambda^2 S_A}
                         \,\middle|\,s_{A^c}\right]\le1
$$
由 $\log(1+x)\ge x-x^2$ 于 $|x|\le1/2$ 及 $|(M_i,Q_i)|\le C w_i$ 得到。在同一有限维单位球面选一张固定有限网，保证最大投影至少为向量模长的一半。对网上所有测试求和，用 (2) 并把 $\lambda$ 取小，得到
$$
                E\!\left[e^{c_2 S_A-C_2 B_A^-}
                                \mid s_{A^c}\right]\le C_2 .
$$
最后 $\sum_A B_A^-\le B_D^-$，按颜色用 $K$ 次 Hölder 即得 (1)。相同论证在先给定任意一批 $D$ 外的真资料后仍给该界。

## 三维磁报告的后果

在三维 $\beta_\chi$ 自由 XY，$B=6\beta_\chi$，可用两色。取任意精度 $\lambda_i\in[0,1]$ 的独立逐点高斯报告
$$
         Y_i=\sqrt{\lambda_i}s_i+Z_i,\qquad
         h_i=\sqrt{\lambda_i}Y_i .
$$
记 $L=\sum_{i\in D}\lambda_i$。有模型常数 $c_3,C_3>0$ 使
$$
                 \Pr\{B_D^-\le c_3 L\}\le C_3 e^{-c_3 L}.           \tag{4}
$$
给定真样本，$|Z_i|\ge2$ 时 $w_i^2\ge\lambda_i$。这些独立事件有共同正概率 $p$，于是
$E e^{-S_D}\le\prod_i(1-p(1-e^{-\lambda_i}))\le e^{-c_4 L}$。和 (1) 合并便得 (4)。特别在边长 $R$ 量级的盒上，取 $\lambda=t/X_R$ 时，只要 $R^3/X_R\to\infty$，每个固定 $t>0$ 都已以高概率离开所有闭半圆。此处 $X_R$ 为通常的磁化率盒和。

因此若要在原图相互作用不变的情况下另选一个总强度增长的实场通道，不能只靠相关抽样或事后选轴把其所有实现放进[闭半圆比较](half.md)。本结论不限制改变普通边的通道、只使用少数强报告的方案，也没有把总强度直接认作与远端的互信息。
