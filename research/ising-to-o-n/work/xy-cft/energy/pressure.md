# 固定原格带上的双侧能量动量界

**格点推导，待复核。** 三维最近邻零场真自由 XY 在 $\beta_\chi$。取[嵌套的不同方向](nested.md)的物理能量 $\mathsf H=RH$、两轴动量 $\mathsf P=RP_{\rm lat}$、$P_M=\mathbf1_{\mathsf H\le M}$ 及带权压强 $p=\mathcal P_R$。本页不要求 $p$ 有界。与[分离尺度上的平移](lattice.md)相比，在一个固定原格低能带上直接给出真实格点算子，保留可变的能量代价。

## 格点结论

取有界开坐标矩形 $U\Subset W$，固定
$$
                    s,t>0,\quad s^2+t^2<1,\qquad\gamma>1 .
$$
有两组有界自伴算子
$$
          A=(E,Q_1,Q_2),\qquad B=(F,J_1,J_2)
$$
分别支在 $W$ 和 $U^c$，以及常数 $\lambda,\zeta>0$，使
$$
 \boxed{\begin{gathered}
       \|(A+B-(\mathsf H,\mathsf P))P_{\lambda R}\|
                                      \le C e^{-c R^\zeta},\\
       \|A\|+\|B\|\le C R,\qquad
       \|A(\mathsf H+p)^{-1}\|+\|B(\mathsf H+p)^{-1}\|\le C .
 \end{gathered}}                                                     \tag{1}
$$
各式按分量读取。记
$$
          \mathcal C_s(A)=
            \begin{pmatrix}E & s(Q_1+iQ_2)\\
                            s(Q_1-iQ_2)&E\end{pmatrix},
               \qquad d_M=(1+\log(1+M/p))^\gamma .
$$

则对任意 $0\le M\le\lambda R$，
$$
      \boxed{\quad
           P_M\mathcal C_s(A)P_M,\ P_M\mathcal C_t(B)P_M
                       \ \ge -C(p+d_M)P_M .
                    \quad}                                         \tag{2}
$$
在整个格点空间上还可要求
$$
                  \mathcal C_s(A),\ \mathcal C_t(B)
                                  \ \ge -C(p+d_R)I .                \tag{3}
$$
所以把每侧能量加同一 $C(p+d_R)$ 后，两侧都可用[正的方向测度](lattice.md#正的方向测度)读取。固定倍数 $p$ 的带上，(2) 的代价只有 $O(p)$。在 $s=t$ 时，两轴动量的共同系数 $1/s$ 可任意接近 $\sqrt2$。不要求不同分量在固定物理能量下交换。

## 有限方向的仿射选择

取小的 $\delta>0$，$s'=(1+\delta)s,\ t'=(1+\delta)t$，仍有 $(s')^2+(t')^2<1$。取有限多个同模长 $\rho<1$ 的速度 $v_i$，方向为整格向量的方向，集合在正方形对称群下不变。令组数为 $n$。可令凸包含有半径 $a>\sqrt{(s')^2+(t')^2}$ 的闭圆盘。对 $x\in\mathbb R^n$ 写
$$
 \begin{aligned}
   Lx&=\bigg(\frac1n\sum_i x_i,\,
                       \frac2{n\rho^2}\sum_i v_i x_i\bigg),\\
   z_i(x)&=x_i-(1,v_i)\cdot Lx .
 \end{aligned}
$$
三元组与仿射函数以 $(1,v)$ 的点积对应。若 $x_i=(1,v_i)\cdot u$，由对称性 $Lx=u,\ z(x)=0$。

存在三元组值正齐次一次函数 $f$，在零点外光滑，使对 $x_i\ge0$ 同时有
$$
 \begin{aligned}
   \mathcal C_{s'}(Lx+f(z(x)))&\ge -\tfrac{\delta}{4n}\sum_i x_i\,I,\\
   \mathcal C_{t'}(Lx-f(-z(x)))&\ge -\tfrac{\delta}{4n}\sum_i x_i\,I.
 \end{aligned}                                                      \tag{4}
$$
事实上，对 $y\in\mathbb R^n$，在 $|v|\le a$ 上置
$$
          l_y(v)=\min\left\{\sum_i q_i y_i:
                  q_i\ge0,\ \sum_i q_i=1,\ \sum_i q_i v_i=v\right\},
                \qquad h_y(v)=-l_{-y}(v).
$$
二者分别凸和凹，$l_y\le h_y$，对 $y$ 的最大范数均为 Lipschitz 常数一。按[共同重心的两组凸组合](balance.md#共用重心的两组凸组合)，以 $a$ 为单位半径，可取仿射函数 $\lambda_y$，在 $|v|\le s'$ 上不小于 $l_y$，在 $|w|\le t'$ 上不超过 $h_y$。先只在 $y$ 的单位球面上取有限细网，对相应仿射系数用光滑单位分解，再正齐次延拓，定义 $f$。两个不等式仅需容许任意小常数乘 $|y|$ 的误差。对 $x\ge0$ 有
$$
           l_{z(x)}(v)\ge -(1,v)\cdot Lx,\qquad
           h_{-z(x)}(w)\le (1,w)\cdot Lx .
$$
因为 $|z(x)|\le C_n\sum_i x_i$，这就给出 (4)。

## 分别在两侧作同一修正

在 $U,W$ 之间选 $n$ 份[嵌套矩形](nested.md#结论)，各用一个方向，保留两端的严格余量。令 $T,S,\widetilde T,\widetilde S$ 分别表示该文的四组算子。对三元组置 $J(u_0,u')=(u_0/(1+\delta),u')$。对任何一列 $D=(D_1,\ldots,D_n)$ 定义
$$
             A_*(D)=LD+J\mathcal Q_f(z(D)),\qquad
             B_*(D)=LD-J\mathcal Q_f(-z(D)).
$$
$\mathcal Q$ 逐坐标使用[齐次函数演算 (4)](quantize.md#同一份函数演算)，这里只取 $2^j\le R^3,\ |u|\le 2^j$ 的截断。取
$$
           A^\circ=A_*(\widetilde T),\qquad
           B^\circ=B_*(\widetilde S).
$$
两者真支撑分别在 $W$ 和 $U^c$，仍有严格余量。全空间范数为 $O(R)$。

先对[本侧交换子 (2)](nested.md#结论)中的 $T^N,S^N$ 作同样构造。取 $p\le N\le\lambda_0 R$，$\lambda_0>0$ 充分小，由[正齐次估计 (3)](quantize.md#结论)和 (4)，有
$$
 \begin{aligned}
       \mathcal C_s(A_*(T^N))&\ge -C(p+d_N)I,\\
       \mathcal C_t(B_*(S^N))&\ge -C(p+d_N)I.
 \end{aligned}                                                       \tag{5}
$$

确实，$(1+\delta)\mathcal C_s(A_*(T^N))$ 等于用 $s'$ 读 $LT^N+\mathcal Q_f(z(T^N))$ 的块算子再加 $\delta\sum_i T_i^N/n$ 倍对角。对 (4) 先移项使符号非负，再用齐次估计，$\kappa$ 取 $p+d_N$，任意小损失项可由该对角余量吸收。截断的 $O(1)$ 代价亦可吸收。第二式同理。这里两次量子化的标量符号分别为 $\mathcal C_{s'}(f(y))$ 和 $-\mathcal C_{t'}(f(y))$，均只依赖本次的 $y$。

## 比较全谱与频带

取任一有界实系数的线性组合 $D$，用 $T_i$ 或 $S_i$ 构成。由[真实代表与分块尾 (1)](nested.md#结论)，$D$ 的能量块界为
$$
                C(p+\max(k,l))e^{-c|k-l|^\nu}.
$$
对任意充分小固定 $a_0>0$，在 $C_0p\le N\le\lambda_0 R$ 时有
$$
     \sup_{|u|\le1}
     \|(\mathsf H+p)(1-P_{N/2})e^{iuD}P_{a_0 N}\|
                                  \le C e^{-c'N^\nu}.                \tag{6}
$$
可先取 $a_0$ 足够小，再取 $C_0$ 足够大。此处是[伸缩指数能量尾](../modular/flow.md#能量的伸缩指数尾)的同一估计，把其权换成 $e^{s(p+k)^\nu}$，起止能带换为 $a_0 N,N/2$。

具体地，对 $e^{iuD}\psi$ 各带的平方范数乘 $e^{2s(u)(p+k)^\nu}$ 求和。交换子部分因 $D$ 自伴，分块系数只多出
$$
       C s(u)|(p+k)^\nu-(p+l)^\nu|
                               e^{s(u)|k-l|^\nu}.
$$
故导数上界为 $2s'+Cs$ 乘原加权和再多计 $(p+k)^\nu$。以足够小 $s(0)$ 起取 $s'=-Cs$，反向时间换 $D$ 的符号。比较两端指数即得 (6)，其中一部分指数吸收一次能量权。

置 $D^N=\chi_N D\chi_N$。由 (6) 和块尾，
$$
              \|(e^{iuD}-e^{iuD^N})P_{a_0N}\|
                               \le C |u| e^{-c'N^\nu},\quad |u|\le1 .
$$
确实用 Duhamel 公式，差 $D-D^N$ 在 $P_{N/2}$ 输入时只读一个大空隙，余处用 $\|(D-D^N)(\mathsf H+p)^{-1}\|\le C$。取 $N=\lambda_0 R$，同样有
$$
             \|(e^{iu\widetilde D}-e^{iuD})P_{a_0N}\|
                               \le C |u| e^{-c'R^\zeta},             \tag{7}
$$
其中 $\widetilde D$ 是对应的真实线性组合，使用 (1) 的真实代表及其全空间 $O(R)$ 界，允许缩小 $\zeta$。后一式也可将 $\widetilde D$ 改为任一 $O(R)$ 范数且在此固定原始带上同样逼近 $D$ 的自伴算子。

在 $\mathcal Q_f$ 的每一项中取 $D$ 为所用坐标沿 $u/|u|$ 的线性组合，时间参数取 $|u|2^{-j}$。因此 (7) 的代价求和只多付 $O(1+\log R)$，仍为伸缩指数小。特别，由
$$
               z(T)+z(S)=O(e^{-cR^\zeta})
                          \quad\text{在固定原格小带输入上}
$$
及 $z$ 消去全部仿射表，得
$$
        \|(A^\circ+B^\circ-(\mathsf H+b p,\mathsf P))
                              P_{a_0\lambda_0 R}\|\le C e^{-cR^\zeta}.
                                                                        \tag{8}
$$
两份非线性修正使用相同的截断，所以相消时不产生常数量级的尾。

比较 $D$ 与 $D^N$ 时，$2^j\le N^3$ 的部分总代价至多 $C(1+\log N)e^{-cN^\nu}$。较高部分先撤去 $|u|\le2^j$ 的截断，代价 $O(1)$，再用
$$
        \|D^2 P_{a_0N}\|+\|(D^N)^2P_{a_0N}\|\le C N^2
$$
和指数的二阶余项，求和代价 $O(1)$。上式由分块界逐次作用即可。因此 (5) 对 $A^\circ,B^\circ$ 在 $P_{a_0N}$ 的两端压缩上也成立。对任一 $0\le M\le a_0\lambda_0 R$，用 $N=\max(C_0p,M/a_0)$，常数放大后正给 (2) 的右端。

## 再作一次正平滑

先从 $E^\circ,F^\circ$ 各减去 $b p/2$，使 (8) 中只余总能量动量。经过这一扣减，(2) 的下界改动常数仍成立。能量的上界用对侧下界及总和；动量两符号均由本侧的块下界及能量上界控制。故在每个 $P_M$ 两端，三分量的压缩范数均为 $O(M+p)$，用了 $d_M\le C_\gamma(1+M/p)$。

现在对各分量共同用短物理时间 Gevrey 概率窗作平滑，压缩于一个稍小的固定原格带 $Q$。记两组平滑后的比较算子为 $A',B'$，在 $1-Q$ 取零。总和及逐带下界按原值保留，因平滑所用总能量与所有带及总动量对易。由[正带平滑](../modular/clip.md#正带中的平滑)的频率分部积分，$A',B'$ 各分量 $D'$ 有
$$
           \|E_k D' E_l\|\le C(p+\max(k,l))e^{-c|k-l|^\nu} .         \tag{9}
$$
确实平滑前在这两带之间已有上述 $O(p+\max(k,l))$ 界，时间相位提出格心差后，余下各次时间导数只付固定指数阶的费用。可取 $\nu>1/2$ 充分接近一。

将 $\mathcal C_s(A')$ 加 $C_1(p+d_R)$ 倍恒等，$C_1$ 足够大，得介于 $I$ 与 $C_2 R I$ 的正算子；另一侧同作。分别按[真实生成元](../modular/flow.md#把生成元本身放进矩形)及[正谱截取](../modular/clip.md#chebyshev-递推只在低能侧进行)在 $W$ 和 $U^c$ 内实现这两个正块，保留正性、$O(R)$ 全空间范数及固定原格小带上的伸缩指数输入精度。说明适用性。

* 平滑前各真算子支撑有严格余量，范数 $O(R)$。故时间窗支撑取足够小，平滑后去掉固定原格低转移窗所增的误差由 Gevrey 尾控制，与对侧的交换用带任意参考的矩形估计。二阶矩阵指标只作固定放大。酉扩张给本侧局部自伴代表，在固定原始小带与比较算子强相差至多 $C e^{-c R^\sigma}$，$\sigma<\nu$。
* Chebyshev 递推只需比较正块下界为一、上界为 $C_2 R$ 及按 $e^{c|k-l|^\nu}$ 加权的分块行列和为 $O(R)$。这由 (9) 及所加的常数给出。取次数 $c_3 R^\nu$，$c_3$ 足够小，故低、高两端同时截取后，仍有 $C e^{-cR^\zeta}$ 的输入误差，可缩小 $\lambda,\zeta$。此步不需要先前 (8) 中误差的指数幂大于 $1/2$。

真实正块的两份对角元 $D_1,D_2$ 可能不等。将它们同时换成
$$
                     (D_1+D_2+|D_1-D_2|)/2
$$
保持正性，且不破坏输入精度，因为 $\||D_1-D_2|P_{\lambda R}\|=\|(D_1-D_2)P_{\lambda R}\|$ 已为伸缩指数小。由非对角元取实部、虚部恢复两轴动量，分别除以 $s$ 或 $t$，两对角再减去所加的 $C_1(p+d_R)$。由此得真正支撑的 $A,B$，满足 (3)，并在 $P_{\lambda R}$ 输入上强逼近 $A',B'$ 至伸缩指数精度。故 (1) 第一行与 (2) 仍成立。第二行在固定带输入上用 (9) 除以 $p+l$ 后作分块行列求和；更高输入只须用 $O(R)$ 的全空间界。

## 按向量的能量分布计价

还有不取锐带顶端代价的版本
$$
       P_{\lambda R}\mathcal C_s(A)P_{\lambda R}
         \ge -C P_{\lambda R}
                \big[p+(1+\log(1+\mathsf H/p))^\gamma\big],
                                                                        \tag{10}
$$
外侧亦然。只须对 $A'$ 验证。以 $\Pi_j$ 表 $p+\mathsf H$ 的二进光滑分割，$\sum_j\Pi_j^2=1$，每一窗在 $2^j p$ 的固定倍率区间上，最低窗包括端点。对 $\Pi_j\mathcal C_s(A')\Pi_j$ 逐份用 (2) 求和，得到右端。最高一窗若超过可用带顶，只对 $P_{\lambda R}$ 内的向量使用该界。

余项为 $\tfrac12\sum_j[\Pi_j,[\Pi_j,\mathcal C_s(A')]]$。在 $E_k,E_l$ 之间仅有固定多个窗参与，分别减去一个标量后，两端窗的范数均至多
$$
            C \min\!\left(1,\frac{1+|k-l|}{p+\max(k,l)}\right).
$$
当两带相距大于 $p+\max(k,l)$ 的固定小比例时直接用常数，余下在两带的凸包上用一阶导数。与 (9) 相乘后，行列和一致有界，得 (10)。

这给出每个固定物理带上至多压强量级的负部。在实际全空间同时取得正性时，此处仍需保留 (3) 中的额外对数价格，且尚未达到 $s=t=1$。
