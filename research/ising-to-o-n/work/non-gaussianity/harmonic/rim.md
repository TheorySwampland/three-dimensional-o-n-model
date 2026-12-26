# 三分量只剩一轴的角度边界

**研究推导，待复核。** 取[分组计数](blockcount.md)的三维最近邻零场球面、偶周期磁化率端点的周期热力学极限、W、可积二荷纪录及共同子列。以下先给三、四分量的系数上界，再把三分量的一根未读轴纳入无截断的分组整数极限。

## 双层重叠的高阶系数

在两层独立原图上，$N=3,4$，把轴拆成 $A,B$，分别是一个平面和它的正交补。写 $H_A,H_B$ 为相应重叠，$W=H_A+H_B$。对所有整数 $l,j\ge0$，有
$$
 \begin{aligned}
   \mathbb E\frac{H_A^{2l}}{(2l)!}\frac{H_B^{2j}}{(2j)!}
     &\le\left(\mathbb E\frac{H_A^{2l}}{(2l)!}\right)
                     \left(\mathbb E\frac{H_B^{2j}}{(2j)!}\right)
       \lesssim(1+j)^{(N-2)/2-1},\\
   \mathbb E\frac{W^{2l}}{(2l)!}
     &\lesssim (1+l)^{N/2-1}.
 \end{aligned}                                                      \tag{1}
$$
第一行展开实际端点，平面用两种荷，单轴用实标号。每项是两块原图矩的平方乘正系数。按[两块反序和逐位置界](independent.md#三四分量的平方密度)，联合矩至多分块矩的乘积，分块矩又各受同色高斯 Wick 矩控制。高斯上界每个平面由[对称张量幂 (2)](independent.md#打乱一份独立平面表)一致有界。单轴还须乘 $\binom{2j}j4^{-j}$，由该文 (3) 至多为 $C(1+j)^{-1/2}$。第二行把第一行中两个下标和固定为 $l$ 再合计，奇次因反号不变性为零。

因此对每个 $a>0$，若 $l$ 满足 $2\tau l$ 落在正紧区间，写 $d\mathbb Q_N=Z_N^{-1}e^W\,d\mathbb P^{\otimes2}$，则
$$
      \mathbb Q_N\{|\tau W-2\tau l|\le a\sqrt\tau\}
                                                    \lesssim_a\sqrt\tau .
                                                                    \tag{2}
$$
在该区间 $e^{-W}W^{2l}/(2l)!\gtrsim_a\sqrt\tau$，而 $Z_N\asymp\tau^{-N/2}$，代 (1) 即得。这一步只给出区间质量上界。

## 剩余实轴

现在 $N=3$，取 $2\tau m\to s>0$。定义有限正测度
$$
     d\mathcal R_m=
          \frac{H_A^{2m} e^{H_B}}{2\tau Z_3(2m)!}
                         d\mathbb P^{\otimes 2}.
$$
有
$$
 \begin{aligned}
    \mathcal R_m\{\tau H_B\le\delta\}
                               &\lesssim \sqrt\delta ,\\
    \mathcal R_m\{\tau H_B\ge L\}
                               &\lesssim e^{-c L},\\
    \int e^{a|\Delta^B|^2}\,d\mathcal R_m
                               &\lesssim_a 1\qquad(0<a<1/2).
 \end{aligned}                                                      \tag{3}
$$
其中 $\tau\le\delta\le1,\ L\ge1$。确实对 $0\le q\le1+c\tau$，(1) 第一行的分块乘积界给
$$
       \int e^{(q-1)H_B}\,d\mathcal R_m
           \lesssim\sqrt\tau\,\mathbb E e^{q H_B}
           \lesssim \frac{\sqrt\tau}{\sqrt{\tau+(1-q)_+}} .
$$
最后用[逐色宽度 (1)](seam.md#全部奇异值)，$c>0$ 取充分小。取 $q=1-\tau/\delta$ 和 $q=1+c\tau$ 即得前两行。在 $A$ 的端点展开后，$B$ 的每一项来自[同表条件律](erase.md#允许平面标签的条件报告) $\nu_I$ 的两个独立副本再乘 $e^{H_B}$。故[差模式界 (8)](../duplicate/approach.md#同一场的竖边展开)在每项上成立，叠加即得末行。

由[压缩迹 (2)–(3)](integer.md#二次型的一根大特征值)，对仅依赖 $B$ 的事件，$\mathcal R_m$ 可用 $\mathbb Q_3$ 乘 $\rho_R(\tau H_A)$，后者密度的上确界 $O(\tau^{-1/2})$。故
$$
       \tau H_B-\big|\eta\overline M^B\big|^2
                                      \longrightarrow0
                                    \quad\text{依 }\mathcal R_m\text{ 测度}.
$$
原误差有任意固定阶的同幂速率，足付密度费用。添上[分组计数](blockcount.md#结论)中独立高斯 $\eta Z$ 亦然。由 (3) 及 Hölder，在乘 $e^{(1-\beta)|\Delta^B|^2/4}$ 后，$|\eta(\overline M^B+Z)|$ 靠近零或趋于无穷的贡献都能一致去掉。于是该文 (1) 在 $k=2$ 一整组且 $n=1$ 时允许 $\chi=1$，任意固定 $\beta\ge0$。

## 分成两个实轴

还可将 $A$ 分成两组各一根实轴，$2\tau m_i\to s_i>0$。在
$\mathbb Q_3$ 的正号表示中，先在 $A$ 中作共同均匀旋转。令 $t=\tau H_A,\ t_i=\tau H_i$。仅在 $t_i$ 处于 $s_i$ 的充分小邻域及 $T$ 接近秩一的好集处理，补集用[同一幂误差](blockcount.md#先固定整个子空间)，$T$ 的好集可取不依赖 $A$ 内标架。给定 $t$ 及压缩矩阵，在 $t_i$ 所用区间，$t_1$ 的条件密度由[二次换元 (2)](blockcount.md#在已读子空间再旋转)一致有界。因此两份 Gamma 密度经这一步后至多为
$$
      C(\rho_{1,R}*\rho_{2,R})(t)
          = C\frac{t}{\tau(2m_1+2m_2+1)}\,\rho_R(t)
          \lesssim\rho_R(t)
$$
在 $t$ 的所用区间上，右边取 $m=m_1+m_2$。差模式和报告均只涉及 $B$，故上一节所去的两个边界仍可去掉。

综上，[分组整数局部极限 (1)](blockcount.md#结论)与[报告的平方逼近 (3)](multi.md#带一个环形测试的平方逼近)在 $N=3,k=2$ 时均允许 $\chi=1$。后者只须用此页求平方范数，其余内积证明不变。结合[独立普通桥 (5)](independent.md#三四分量的平方密度)，还可把平方逼近中的截断经验函数直接换成实际独立桥的乱序密度。
