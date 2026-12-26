# 正滞后小圆盘的一枚公平硬币决定整面分隔

**研究推导，待复核。** 取三维最近邻自由 XY 在 $\beta_\chi$ 的伸缩协变极限，二点纯幂无接触，$1<q=2\Delta<2$。沿用[一对圆盘的反射空间](disk.md)。任取正滞后 $a$ 和该层内半径任意小的开圆盘 $D$。存在支在 $D$ 内一紧片的连续有界概率窗 $p$，均值 $1/2$，使
$$
 \boxed{\quad
    E[p\,\theta p]-\|E[p\mid\mathcal T_0]\|_2^2=0
        \quad\Longleftrightarrow\quad
           \mathcal F_+\perp\!\!\!\perp\mathcal F_-\mid\mathcal T_0 .
        \quad}                                                    \tag{1}
$$
这里 $\mathcal T_0$ 是时间零整面真磁迹，$\theta$ 为时间反射。左右两枚硬币各自只读一张小圆盘，也可各自只读该圆盘的一份固定精度白噪声报告。报告噪声取相互独立。左边恒非负，仍须证明其为零。本页同时去掉[相切硬币](bit.md)对近零时刻的要求和[圆盘判据](disk.md)对配对核的要求。

## 切向旋转与逐频取样

在反射空间 $\mathcal H$ 记平移为 $U(x)=e^{ix\cdot P}$，$x\in\mathbb R^2$。记圆盘中心的垂直轴周围旋转为 $R_\alpha$，伸缩中心取此轴与时间零面的交点，伸缩比 $e^t$，酉算子为 $S_t$。令 $L$ 为在三种群下不变的闭子空间。令 $v_n\in\mathcal H$ 为旋转权 $m_n\in\mathbb Z$ 的向量，即 $R_\alpha v_n=e^{im_n\alpha}v_n$。取 $T>0$ 及[紧支采样](carrier.md#正交采样)中的 $T^{-1}\rho=h$，故 $h$ 实非负，支在 $(-T,T)$，
$$
       \widehat h(k\delta)=\mathbf1_{k=0}\quad(k\in\mathbb Z),
             \qquad\delta=2\pi/T .
$$
假设
$$
   v=\sum_{n\ne0} b_n\int h(u)e^{-in\delta u}U(ue_1)v_n\,du\in L,
      \qquad b_n\ne0,\qquad \sum |b_n|\|v_n\|<\infty .
$$
则
$$
             \mathbf1_{|P|\ge |n|\delta}v_n\in L\quad(n\ne0).       \tag{2}
$$

事实上，对任意实 $\alpha$，有
$$
 R_\alpha v=\sum_{n\ne0}b_n e^{im_n\alpha}
               \widehat h(n\delta-P\cdot R_\alpha e_1)\,v_n\in L .
$$
右边允许用动量的有界 Borel 函数 $\alpha(P)$ 取代常数 $\alpha$。对于有限值函数，先按各值的谱投影取相应向量再求和，因 $L$ 在所有平移下不变，结果仍在 $L$。一般情形用逐点简单逼近，右端各乘子模至多一，故可用谱定理强收敛再求和。固定 $n_0$，在 $|p|\ge |n_0|\delta$ 上选角使 $p\cdot R_{\alpha(p)}e_1=n_0\delta$。投影到这部分后只剩 $n_0$ 项，乘回相位即得 (2)。这里用到了平面至少有两个切向维数。

## 从高频尾恢复一个向量

若 $w$ 的伸缩轨道 $S_t w$ 在 $t=0$ 实解析，则轨道在包含整条实轴的固定条带上有界全纯。只须用实轴上酉平移复制原点小盘，再在交叠处用唯一性。假设真空在 $L$ 内，并取 $n\to\infty$ 的某个子列满足
$$
       \operatorname{dist}(\mathbf1_{|P|\ge n\delta}w,L)
                                        \le C\exp(-e^n).           \tag{3}
$$
则 $w\in L$。写 $J$ 为 $L^\perp$ 的正交投影。对固定 $\eta>0$ 考虑
$$
             f(t)=\mathbf1_{|P|\ge\eta}J S_t w .
$$
因 $S_t U(x)S_{-t}=U(e^t x)$，在 $t\ge t_n=\log(n\delta/\eta)$ 时均有 $\|f(t)\|\le C\exp(-e^n)$。取条带中半径固定的小圆盘，用 $[t_n,t_n+c]$ 的实段小量及全纯上界先得较小盘上 $C'\exp(-c'e^n)$。这一步对任意单位泛函作标量配对，在含实段的盘中沿实段挖缝用两常数定理，固定内盘上缝的调和测度有正下界。沿实轴退回原点，每次移半个小盘半径，利用三圆定理只将小量的指数乘一个固定正数。共 $O(1+\log n)$ 次，故
$\|f(0)\|\le C''\exp(-c'' n^{-C''}e^n)$。令 $n\to\infty$，再令 $\eta\downarrow0$ 即得结论。切向零动量只有真空，见[切向平移聚簇](bit.md#用切向频率取出每一份读数)。

## 概率窗的构造

在 $D$ 内取同心小盘 $D'$，取 $T$ 使小盘向任意切向平移至多 $T$ 仍严格在 $D$ 内。列出 $D'$ 上的可数个实磁词
$$
          W_j=\prod_{i=1}^{k_j}\Phi(f_{ji}),\qquad k_j\ge1,
$$
其中每个词内的光滑平面测试支撑两两正距，取足够稠密的测试。按[分离点词到整层](disk.md#从一个圆盘到整层)，这些词和常数在 $D'$ 的真二阶空间张成稠密子空间。各 $[W_j]$ 的伸缩轨道实解析。确实对互离槽的点构形，[反射向量](../separated/plane.md#连续预测与反射向量)在各位置联合实解析。伸缩时直接移动所有点，另乘 $e^{tk_j\Delta}$，在原支撑的紧积集上一致留有复盘，积分即得。旋转权投影
$$
           A_m W=(2\pi)^{-1}\int_0^{2\pi}e^{-im\alpha}R_\alpha W\,d\alpha
$$
与伸缩交换，故 $[A_m W_j]$ 仍有同一性质。

对 $n\ge1$ 安排 $(j,m)=(j(n),m(n))$ 使每一对出现无穷多次。置 $\epsilon_n=\exp(-e^n)$，取
$$
     V_n=A_m\prod_i\frac{\sin(\epsilon_n\Phi(f_{ji}))}{\epsilon_n},
          \qquad V_{-n}=\overline{V_n}.
$$
这是旋转权 $m$ 的有界读数，且由高阶矩有限及 Taylor 余项，
$$
               \|V_n-A_m W_j\|_2\le C_j\epsilon_n^2 .               \tag{4}
$$
取 $b_{-n}=b_n>0$ 使 $\sum_{n\ne0} b_n\|V_n\|_\infty\le1$。定义
$$
        p=\tfrac12+\tfrac14\sum_{n\ne0} b_n
                     \int h(u)e^{-in\delta u}\tau_{ue_1}V_n\,du .
                                                                    \tag{5}
$$
共轭成对，$1/4\le p\le3/4$。因 $\widehat h(n\delta)=0$，每项均值为零，且级数一致收敛。

取 $L$ 为时间零真磁迹在 $\mathcal H$ 中的闭像。由[反射等距](disk.md#反射空间中的一个方向)，(1) 左侧即 $[p]$ 到 $L$ 的距离平方。若其为零，取 $v_n=[V_n]$，由 (2)、(4) 得每个 $w=[A_m W_j]$ 满足 (3)。故 $[A_m W_j]\in L$。对 $m$ 求 Fourier 和得 $[W_j]\in L$，于是 $D'$ 内的全部二阶读数都有反射向量属于 $L$。[一次滞后](disk.md#一次滞后足够)给 $L=\mathcal H$ 和 (1)。反向直接来自条件独立。若将 $D'$ 换作正侧小开球，(5) 减常数后的单个向量在切向平移、旋转和伸缩下的闭线性包就是整个真空正交补，由[小开球的反射稠密性](../coboundary/graph.md#反射正空间中的局域性)及同一证明即可。

## 固定精度报告

若用 $Y=\sqrt t\,\Phi+W$，$t>0$，只须将正弦乘积写成相位之和，再把每个 $e^{i\Phi(f)}$ 换为
$$
           \exp\!\left(\frac{\|f\|_{L^2}^2}{2t}
                                  +iY(f)/\sqrt t\right).
$$
给定真场的均值恰为原相位。预先将 $b_n$ 取得足够小，使两套级数都满足同一上界。则带噪硬币在给定真场后的成功率为 (5)，故 (1) 两项不变。实际上可对每个 $V_n$ 同时付 $\exp(n\sum_i\|f_{ji}\|_{L^2}^2)$ 及正弦分母的代价，这样固定同一组非零 $b_n$ 后，每个 $t>0$ 只须将偏离 $1/2$ 的部分再乘一个依赖 $t$ 的正常数。
