# 额外振幅读数的互信息和近处报告

**研究推导，待复核。** 对[正交镜像近项](multiple.md)，另给一条用单份原图上条件互信息的估计。优势是只需原图的普通矩。额外读数可含真振幅，或先读的独立噪声振幅报告。没有把任一整面上的全部**自旋**当成振幅读数。

## 设定和结论

设 $q=(q_j)$ 是有限组有界实信号，额外隐藏一串实变量 $H=(H_1,\ldots,H_m)$，要求 $(q,H)$ 的联合律有 FKG 格条件。允许将部分 $q_j$ 本身列作 $H_i$。典型例子为三维最近邻球面铁磁模型，$N=3,4$ 取[偶周期磁化率端点](../../continuity/endpoint.md)的全格极限态，$q_j$ 为[两块振幅](../cascade/switch.md)中第一块的中心化平方长度。可取任意有限组振幅及另外带独立高斯噪声的振幅读数作 $H$，后者的信号系数固定且非负。因为条件高斯密度是各位置和各自读数间的对数超模因子。先在有限图上使用格条件，边缘化及全格极限均保留格条件，也可对所用实坐标以有序小区间离散后取极限。

在一个时间段 $[u,v]$ 内用新噪声逐位置报告
$$
           dY_s=\sqrt{\lambda_s}\,X_s\,ds+dB_s,\qquad X_s=q_{j(s)} .
$$
位置和有界非负速率只用报告历史作可预测选择，未给出 $H$。以 $\mathcal Y_s$ 记这份历史，允许含此前的同类报告。在给定一条实际报告路径后，似然为逐点正权的积，故后验仍有格条件。也可只在给定一份初始资料后假设这一格条件。

以下用真实联合律 $\mathbb P$ 和期望 $\mathbb E$，设
$$
 \begin{aligned}
     Q_s(U)&=\mathbb E
       \left|\mathbb E[U\mid H,\mathcal Y_s]-\mathbb E[U\mid\mathcal Y_s]\right|^2,\\
     \Delta&=I(H;\mathcal Y_v\mid\mathcal Y_u).
 \end{aligned}
$$
则
$$
      2\Delta=\int_u^v \mathbb E\!\left[
       \lambda_s\left|\mathbb E[X_s\mid H,\mathcal Y_s]
                        -\mathbb E[X_s\mid\mathcal Y_s]\right|^2\right]ds.
                                                                    \tag{1}
$$
对 $U=b_0+\sum_j w_j q_j$，$w_j\ge0$，任取 $0<\delta<1/2$，有有限的 $p=p(\delta)$ 使
$$
   \boxed{\qquad
      \sqrt{Q_v(U)}\le\sqrt{Q_u(U)}
               +C_\delta\|U\|_{p,\mathbb P}\Delta^{1/2-\delta}.
              \qquad}                                               \tag{2}
$$
常数与隐藏读数个数、报告位置数、总时间和振幅的逐点上界无关。取 $U$ 的任意常数平移也可以。$U$ 的高阶矩在真实联合律中只读先验。取固定逐点精度时，$\Delta$ 是普通互信息增量。

为证 (1)，给定 $H$ 和没有给定 $H$ 时，报告的条件漂移分别是 $X_s$ 的相应预测乘 $\sqrt{\lambda_s}$。对这两种似然的比取对数，按给定 $H$ 的真报告律求期望，布朗积分均值为零，剩余漂移为这两个预测漂移之差平方的一半。信号、速率和时段有界，因而可按通常的高斯似然公式计算。

## 两种揭示次序下的极大值

用 $\mathcal H_i=\sigma(H_1,\ldots,H_i)$，并令
$$
         E_{i,s}=\mathbb E[\,\cdot\mid\mathcal H_i,\mathcal Y_s],
        \qquad
         D^*=\sup_{0\le i\le m,\ u\le s\le v}E_{i,s}D .
$$
$\mathcal H_0$ 为平凡域。对 $0\le D\le1$ 和 $r>1$ 有
$$
                  \mathbb E (D^*)^r
                    \le C_r(\mathbb E D^r+\Delta).                \tag{3}
$$
上确界可用有理时刻和端点，逐 $i$ 取鞅的右连续版本。对一般 $D$ 先换成 $E_{m,v}D$ 即归为 $(H,\mathcal Y_v)$ 的函数。

证明时引入参考律 $\mathbb P_0$，它保留 $\mathcal Y_u$ 的边缘，给定这份初始历史后让 $H$ 和后续报告按各自边缘独立。设 $L=d\mathbb P/d\mathbb P_0$，则
$$
    \mathbb E_0 (L\log L-L+1)=\Delta,\quad
    E_{i,s}D=\frac{E^0_{i,s}(DL)}{E^0_{i,s}L}.
$$
这里 $E^0$ 用该参考律。对非负 $f$ 令 $\mathcal M f=\sup_{i,s} E^0_{i,s} f$。给定 $\mathcal Y_u$ 后两方向的条件期望交换，故 $\mathcal M$ 至多为两个一参数鞅极大算子的复合。于是有 $L^r$ 强界，且
$$
     \mathbb P_0(\mathcal M f>a)
           \le C \mathbb E_0\left[\frac f a
                         \left(1+\log_+\frac f a\right)\right] .
$$
后一式可先对外层极大算子去掉不超过 $a/2$ 的部分，再用一阶弱界。内层极大值超过 $t$ 的概率至多 $2\mathbb E_0[f\mathbf1_{f>t/2}]/t$，从 $a/2$ 积分即得。

在 $\inf_{i,s} E^0_{i,s} L<1/2$ 上，$\mathcal M(1-L)_+>1/2$，故此事件参考概率至多 $C\Delta$，由强二阶界及 $(1-L)_+^2\lesssim L\log L-L+1$ 即知。在其余部分
$$
        D^*\le 4\mathcal M D+2\mathcal M(L\mathbf1_{L>2}).
$$
第二项超过 $0<a\le1$ 的参考概率至多 $C\Delta(1+\log(1/a))/a$。任一事件的真实概率至多为两倍参考概率加 $C\Delta$，因为 $\mathbb E_0 L\mathbf1_{L>2}\le C\Delta$。对第一项用强 $r$ 阶界并注意
$\mathbb E_0 D^r\le2\mathbb E D^r+\mathbb P_0(L<1/2)\le2\mathbb E D^r+C\Delta$。由于 $D^*\le1$，积分上述尾界即得 (3)。将 (3) 再用于 $D^*$，同样有
$$
                \mathbb E ((D^*)^*)^r
                     \le C_r(\mathbb E D^r+\Delta).               \tag{4}
$$
这些估计没有假设真实联合律下的两种揭示互相交换。

## 隐藏序列上的协方差增量

固定 $s$，省略该下标，记
$$
       x_i=E_i X_s,\quad a_i=E_i A,\quad
       c_i(A)=E_i(A X_s)-a_i x_i,\qquad
       \partial f_i=f_i-f_{i-1}.
$$
$A$ 为任一先验信号函数，可以复值，协方差按双线性计算。以下用 $\int\!\mathbb E$ 简记
$\int_u^v\mathbb E[\lambda_s\,\cdot]\,ds$。固定 $s$ 的揭示中，$\lambda_s$ 是初始可测的。
由边缘及给定 $H$ 两个报告创新公式，对每个有界 $A$ 有
$$
 \begin{aligned}
    Q_v(A)-Q_u(A)
      &=\int\!\mathbb E\,[|c_m(A)|^2-|c_0(A)|^2],\\
    \left\|\int_u^v \lambda_s |c_m(A)|^2 ds\right\|_r
      &\le C_r\|A\|_{2r}^2,\qquad r\ge1,\\
    \int\!\mathbb E\sum_i|\partial x_i|^2&=2\Delta .
 \end{aligned}                                                     \tag{5}
$$
第一式用 $Q_s(A)=\mathbb E(|E_{m,s}A|^2-|E_{0,s}A|^2)$。第二式是对 $E_{m,s}A$ 这个报告鞅用 Burkholder–Davis–Gundy 和 Doob，其扩散系数为 $\sqrt{\lambda_s}\,c_m(A)$。第三式是 (1) 和固定 $s$ 的正交分解。

令
$$
     J_i(A)=E_{i-1}[\partial a_i\,\partial x_i].
$$
塔式法则给 $E_{i-1}c_i(A)=c_{i-1}(A)-J_i(A)$。特别 $A$ 是逐坐标递增实函数时，$c_i(A)\ge0$，且 $J_i(A)\ge0$。前者来自固定前 $i$ 个隐藏值后的格条件，后者因为 $E_i A,E_i X_s$ 都随 $H_i$ 递增。于是
$$
          Q_v(A)-Q_u(A)
            \le\int\!\mathbb E\sum_i
                    E_{i-1}|c_i(A)-E_{i-1} c_i(A)|^2 .          \tag{6}
$$
这是将 (5) 第一式沿隐藏序列展开，每步条件均值的平方不增。

下面的能量界不要求 $A$ 单调。写 $M_i(A)=E_i c_m(A)$，$R_i(A)=c_i(A)-M_i(A)$。则
$$
  \int\!\mathbb E
     \left[\max_i|R_i(A)|^2+\sum_i |\partial R_i(A)|^2\right]
                      \le C\|A\|_\infty^2\Delta .                 \tag{7}
$$
为证这一点，在每个固定 $s$，对 $\mathcal H_i\vee\mathcal Y_s$ 适应的非负 $b_i$ 有
$$
          \mathbb E\sum_i b_{i-1}^2 |\partial a_i|^2
               \le \|A\|_\infty^2\mathbb E\max_i b_i^2 .
$$
确实在 $b_i^2$ 首次越过某门槛处停下，此后 $a$ 的条件增量平方和至多 $\|A\|_\infty^2$，再积分门槛即可。对任意非负 $D$ 用 $b_i=E_iD$，由 Cauchy 和 Doob，
$$
   \mathbb E D\sum_i |J_i(A)|
        \le 2\|A\|_\infty\|D\|_2
                          \left(\mathbb E\sum_i |\partial x_i|^2\right)^{1/2}.
$$
而 $R_i(A)=E_i\sum_j J_j(A)-\sum_{j\le i} J_j(A)$。前项是鞅，后项全变差至多 $\sum_j |J_j(A)|$。用二阶对偶、鞅正交性及极大不等式，再用 (5) 第三式即给 (7)。

结合 (5) 第二式和 $M$ 在隐藏序列上的鞅正交性，还有
$$
       \int\!\mathbb E\sum_i |\partial c_i(A)|^2
                    \le C(\|A\|_2^2+\|A\|_\infty^2\Delta).        \tag{8}
$$

## 有界乘积中的一个小因子

给定 $\mathcal H_{i-1},\mathcal Y_s$，条件独立抽两次 $H_i$。以 $+$ 和 $-$ 标出两份在 $i$ 时刻计算的量，$\mathbb E_\pm$ 为这两次抽取的条件期望。这里暂不排序。对 $|A|,|B|\le1$，写 $b_i=E_i B$。若 $r,r'>1$ 共轭，则
$$
 \begin{aligned}
 &\int\!\mathbb E\sum_i\mathbb E_\pm
                   |c_i(A)^+ b_i^- -c_i(A)^- b_i^+|^2\\
 &\hspace{10mm}\le C_r\big[\Delta+
           \|A\|_{2r}^2(\|B\|_{2r'}^2+\Delta^{1/r'})\big].
 \end{aligned}                                                     \tag{9}
$$
尤其只有一个因子在普通高矩下小也可用。

先把 $c_{i-1}(A)$ 从 $c_i(A)^\pm$ 中减去并补回。由两次抽取条件独立，固定 $s$ 时左侧的和在期望下至多为常数乘
$$
    \mathbb E\sum_i
       \left(d_{i-1}|\partial c_i(A)|^2
                  + |c_{i-1}(A)|^2|\partial b_i|^2\right),\qquad
        d_i=E_i|B|^2.
$$
以 $R(A)$ 代 $c(A)$ 的部分，由 (7) 和证明 (7) 的停时界，
$\int\!\mathbb E$ 合计至多 $C\Delta$。

余下用 $M_i=M_i(A)$。令 $D=|B|^2$，$D^*,(D^*)^*$ 如 (3)–(4)。在 $d_i$ 首次越过门槛处停止，余下的 $M$ 增量条件平方和至多为 $|c_m(A)|^2$ 的条件均值，故
$$
       \mathbb E\sum_i d_{i-1}|\partial M_i|^2
                          \le\mathbb E D^* |c_m(A)|^2.
$$
改在 $|M_i|^2$ 首次越过门槛处停止，余下的 $b$ 增量条件平方和至多为当时的 $d_i$，因此
$$
   \mathbb E\sum_i |M_{i-1}|^2|\partial b_i|^2
         \le \mathbb E D^*\max_i |M_i|^2
         \le 8\mathbb E (D^*)^* |c_m(A)|^2.
$$
后一不等式也由首次越过得到。若 $|M_i|>a$，则
$E_i[|c_m(A)|\mathbf1_{|c_m(A)|>a/2}]>a/2$。用该条件均值控制越界处的 $E_i D^*$ 加权概率，再对 $2a\,da$ 积分即可。由于 $D^*,(D^*)^*$ 已对时间取上确界，先将 $|c_m(A)|^2$ 沿报告时段积分，再用 Hölder、(4) 和 (5) 第二式，给出 (9)。

## 无序对中的有界 Fourier 测试

以下令 $0<t\le1$，$k\ge2$ 为固定整数。归一 $\|U\|_p=1$，$p$ 在最后取充分大。记
$$
   V_a=(e^{\mathrm i tU}-1)^a,\quad
   P_k(z)=\sum_{a=1}^k\frac{(-1)^{a-1}}a(z-1)^a,\quad
   T_t(u)=t^{-1}\operatorname{Im} P_k(e^{\mathrm i t u}).
$$
对 $1\le a\le k$，$\|V_a\|_\infty\le 2^a$，且
$\|V_a\|_r\le t^a\|U\|_{ar}^a$。由对数在一附近的 Taylor 展开和 $\log(zw)=\log z+\log w$，有精确多项式等式
$$
  P_k(zw)-P_k(z)-P_k(w)=
          \sum_{\substack{1\le a,b\le k\\a+b>k}}
                 \alpha_{ab}(z-1)^a(w-1)^b,\qquad
                       \alpha_{ab}=\alpha_{ba}.                  \tag{10}
$$
确实展开在 $(1,1)$ 的总阶至多 $k$ 部分全消掉，而任一变量取一时恒为零。另有
$$
    |T_t(u)|\le C_k/t,\qquad
    |T_t(u)-u|\le C_k t^k |u|^{k+1}.                              \tag{11}
$$
第二式在 $|tu|$ 小时用 Taylor，其余由第一式。

在 (9) 的两次抽取给定后，按各自的条件律再独立抽取完整信号，标作 $q^+,q^-$，条件期望记 $\langle\cdot\rangle_\pm$。对任一实 $\tau$ 有
$$
  \left|\left\langle
      (X_s^+-X_s^-)\, e^{\mathrm i\tau(U^++U^-)}
          \right\rangle_\pm\right|\le |x_i^+-x_i^-|.              \tag{12}
$$
确实先固定两份 $H_i$ 的无序对及两份信号逐点的无序对。$U^++U^-$ 是已知量。后验的[交换符号](../discovery/gap.md#一张非负密度)满足格条件，同时全反号不改分布。若 $H_i$ 两值不同，以 $+$ 那次取到较大值为条件，$X_s^+-X_s^-$ 的条件均值非负。若较小则符号相反，两值相等时均值为零。对已排序的两值去掉无序对条件，取模后即得 (12)。这里有序比较只涉及一个实数，未对两串隐藏值要求逐点可比。

因为 $P_k(e^{\mathrm i t u})$ 是固定多个有界 Fourier 模式之和，(12) 给出
$$
   \left|\left\langle(X_s^+-X_s^-)
                    T_t(U^++U^-)\right\rangle_\pm\right|
                        \le C_k t^{-1}|x_i^+-x_i^-|.
$$
把 $T_t(U^++U^-)$ 换成 $T_t(U^+)+T_t(U^-)$ 时，左式模内变成
$$
   c_i(T_t(U))^+-c_i(T_t(U))^-
      +(x_i^+-x_i^-)
                 [(E_i T_t(U))^++(E_i T_t(U))^-].
$$
后一项亦由 $C_k t^{-1}|x_i^+-x_i^-|$ 控制。

换式误差用 (10) 计算。写 $v_{b,i}=E_i V_b$。由系数对称，误差恰为
$$
   \frac1t\operatorname{Im}\sum_{a,b}\alpha_{ab}
       \left[c_i(V_a)^+ v_{b,i}^-
             -c_i(V_a)^- v_{b,i}^+
             +(x_i^+-x_i^-)v_{a,i}^+v_{b,i}^-\right].
$$
对各项平方，积两次抽取，再按 $\int\!\mathbb E\sum_i$ 积分。含 $x_i^+-x_i^-$ 的项由 (5) 第三式合计至多 $C_k t^{-2}\Delta$。其余用 (9) 于 $2^{-a}V_a,2^{-b}V_b$。若 $p\ge 2k\max(r,r')$ 且 $\Delta\le1$，由 $a+b>k$ 得
$$
  \int\!\mathbb E\sum_i E_{i-1}
       |c_i(T_t(U))-E_{i-1}c_i(T_t(U))|^2
         \le C_{k,r}\left[t^{2k}+t^{-2}\Delta^{1-1/r}\right].       \tag{13}
$$
左侧是一半的独立抽取差平方积分。这里 $T_t$ 无须单调。

## 回到真实正窗

取 $A=\max(-1/t,\min(1/t,U))$。由 (11)，对 $p\ge 2(k+1)$，
$$
     \|U-A\|_2+\|A-T_t(U)\|_2\le C_k t^k,\qquad
     \|A-T_t(U)\|_\infty\le C_k/t.
$$
于是 (8) 控制 $A-T_t(U)$ 的增量，亦控制减去前一层条件均值后的增量。用 (13) 和 (6)，
$$
       Q_v(A)\le Q_u(A)
           + C_{k,r}\left[t^{2k}+t^{-2}\Delta^{1-1/r}\right].
$$

$\sqrt{Q_s}$ 是二阶空间中两个嵌套条件投影之差的范数，故改回 $U$ 后
$$
       \sqrt{Q_v(U)}\le\sqrt{Q_u(U)}+
                      C_{k,r}\left[t^k+t^{-1}\Delta^{(1-1/r)/2}\right].
$$
取 $r\ge 1/\delta$，$k\ge 1/\delta$，$p\ge\max(2k r,2k r',2(k+1))$。$0<\Delta\le1$ 时取 $t=\Delta^{\delta/2}$，即得 (2)。$\Delta=0$ 时直接送 $t\downarrow0$，$\Delta>1$ 时用初等二阶界。最后用齐次性还原单位。

## 适用的隐藏读数

* 允许 $H$ 内有任意有限个与振幅联合满足格条件的有序二值开关，包括[两份方向相反的磁开关](../cascade/switch.md#两个相反方向的开关)。此时在相应的开关先验上使用 (1)–(2)，$U$ 的普通矩也以该先验计算。
* 允许将格点振幅本身或每个振幅各自的单调分档读数列入 $H$。可数多个读数由有限前缀逼近，条件投影在二阶内收敛，互信息在递增的域下收敛，故不改变结论。特别可以取一侧半空间上的全部振幅。没有对振幅任意联合函数都假设与原信号联合满足格条件。
* (2) 只用 $U$ 的普通矩。对 $U$ 固定时，不要求给定 $H$ 或当前报告后的条件矩有一致上界。若先对一个随机起点的每份历史分别使用，右侧的矩要取相应起点下的先验。若将起点历史纳入 $\mathcal Y_u$，则 $\Delta$ 和 $Q$ 都是对这些历史平均的量，$U$ 的矩也按同一方式平均。
