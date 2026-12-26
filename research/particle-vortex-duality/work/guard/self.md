# 未抹宽的平行涡旋线，净流方差的零场线自能

**研究推导，待复核。** 临界三维最近邻自由 XY，假设标准柱曲率一致有界。与[真实整数涡旋](line.md)取相同格面中心 $b_i\in(\mathbb Z+1/2)^2$，但允许固定有界实数 $q_i$，要求 $\sum_i q_i=0$，根数固定。取 $s\ge1$，$0\le h\le C_* H_s$。先送全格再取每层，中心可在每次换 $s$ 后任意变化。用 $\log_+(0)=0$。

## 方差与线自能

在横面正向键取
$$
                  A=\sum_i q_i\,d\arg(y-b_i)
$$
的线积分，时间边取零。$A\in\ell^2$，因为远处中性使其至少按距离负二次幂衰减。将它复制到 $n$ 个相邻横层，其外取零，记为 $A^{[n]}$。置
$$
        \mathscr V_h(A)=\lim_{n\to\infty}\frac{V_h(A^{[n]})}{2n}.
$$
每个 $V$ 均为普通边净流方差，表的无限支撑按二阶截断解释。则
$$
       \boxed{\quad
        \mathscr V_h(A)-\mathscr V_0(A)
                 =-\pi\rho(h)\sum_{i,j}q_i q_j
                         \log_+\frac{|b_i-b_j|}{s}+O(1/s) .
         \quad}                                                      \tag{1}
$$
特别对整数绕数，横截面与时间均送无穷的[真实角代价](dipole.md#热力学极限与弦长)满足
$$
               \mathcal D_h=\mathscr V_h(A)-\mathscr V_0(A)+O(1/s)
                                                                    \tag{2}
$$
一致于全部点位。这里用[每步余项 (2)](line.md#两类测试)再送横截面，中心中性恰消去 $\log L$。真实相位本身没有减去零场项，因为整数梯度在自由图中零场代价恰为零。

存在一个与场强及点位无关的常数 $\tau_0>0$，使
$$
       \mathscr V_0(A)=\tau_0\sum_i q_i^2+
                 O\left(\sum_{i\ne j}\frac{|q_i q_j|}{1+|b_i-b_j|}\right).
                                                                    \tag{3}
$$
故直接保留未抹宽净流方差之半会有不消失的零场线自能。若中心间最小距离除以 $s$ 趋于无穷，可在 (1) 中将 $\mathscr V_0$ 换成 (3) 的首项。

## 格点 Fourier 表

写 $\lambda(k)=4\sum_{j=1}^2\sin^2(k_j/2)$，$d(k)=(2\sin(k_j/2))_{j=1,2}$，$e(k)=Jd(k)/\sqrt{\lambda(k)}$，$J$ 为横面逆时针转动九十度。二维向量增添零时间分量后再与三维矩阵相乘。以 $B$ 表单个中心 $b_0=(1/2,1/2)$ 的单位线积分表，按 $b_0$ 为原点作中点 Fourier 变换。对相位表的无限支撑先按分布理解，离开零频有
$$
                   \widehat B(k)=-\frac{2\pi\mathrm i}{\sqrt{\lambda(k)}}
                                         e(k)+O(1).
                                                                    \tag{4}
$$
具体地，格旋度恰为中心格面上的 $2\pi$，其余格面为零。格散度 $g$ 在远处至多 $C|y-b_0|^{-4}$，因为是局部连续角的中心二阶差分和，连续 Laplace 项为零。散度沿过中心的一根坐标镜线反射变号，故总和为零，绝对一阶矩有限。于是 $\widehat g=O(|k|)$。旋度和散度分别确定垂直分量及有界平行分量，得到 (4)。

记 $q(k)=\sum_i q_i e^{-\mathrm i k\cdot b_i}$，$\widehat L_h$ 采用[高频场差](ultraviolet.md)记号。中性总表的 Fourier 变换在离开零频时为 $q(k)\widehat B(k)$，它属于二阶，无须在零频指定分布延拓。三维协方差矩阵连续有界，故时间上用 Fejér 核给出
$$
        \mathscr V_h(A)=\frac12\int_{[-\pi,\pi]^2}
            |q(k)|^2 \widehat B(k)^*\widehat L_h(k,0)\widehat B(k)
                                               \frac{d^2k}{(2\pi)^2}.
                                                                    \tag{5}
$$
零场 $\widehat L_0$ 杀掉平行分量，故令
$$
                \tau_0=2\pi^2\int_{[-\pi,\pi]^2}
                       \frac{e(k)^*\widehat L_0(k,0)e(k)}{\lambda(k)}
                                                   \frac{d^2k}{(2\pi)^2}.
$$
被积函数在零附近为 $O(1/|k|)$，严格正性可只保留单方片的闭路贡献，见[零场高频下界](../../../ising-to-o-n/work/xy-cft/smoothing/symbol.md#磁标度给出的下界)中最后的四步路，该步不使用磁标度假设。由[频率正则性](ultraviolet.md#所有场强共用的高阶频率正则性)，被积函数一、二阶导数分别为 $O(|k|^{-2}),O(|k|^{-3})$。它在环面上周期，因跨一条频率缝时相应分量变号，投影也作同样的共轭变换。对距离 $D\gg1$ 的 Fourier 系数，在 $|k|\le2/D$ 积绝对值，外区光滑截断后分部两次，均至多 $C/D$。这证明 (3)。

## 最近尺度以上的有限部

沿[整张面上的共同子列](sheet.md#面和边缘)，
$$
             \Delta_s(p)=s[\widehat L_h(p/s)-\widehat L_0(p/s)]
                                        \longrightarrow\Delta(p)
$$
局部一致。特别 $\alpha_s=s\rho(h)$ 有极限 $\alpha$。取二维变量 $p$，令
$$
 \begin{aligned}
      \Psi(r)&=\int_0^r(1-e^{-u^2/4})\,du/u,\\
      F(p)&=\frac{2\pi^2}{|p|^2}
          \left[\frac{(Jp)^*}{|p|}\Delta(p,0)\frac{Jp}{|p|}
                                     -\alpha e^{-|p|^2}\right],\\
      U(x)&=\int_{\mathbb R^2}e^{\mathrm ip\cdot x}F(p)\,
                                                       \frac{d^2p}{(2\pi)^2}.
 \end{aligned}
$$
有 $F\in L^1$，$U$ 连续、实偶且在无穷远趋零。则比 (1) 更精确的式子是
$$
 \boxed{\quad
       s(\mathscr V_h-\mathscr V_0)(A)
         =-\pi\alpha_s\sum_{i,j}q_iq_j\Psi(|b_i-b_j|/s)
                   +\sum_{i,j}q_iq_j U((b_i-b_j)/s)+o(1).
       \quad}                                                        \tag{6}
$$
特别若全部相对位置除以 $s$ 有有限极限 $x_{ij}$，则 (6) 两项可合并为
$$
          2\pi^2 \int_{\mathbb R^2}
             \left(\sum_{i,j}q_i q_j e^{-\mathrm i p\cdot x_{ij}}\right)
             \frac{(Jp)^*\Delta(p,0) Jp}{|p|^4}
                                                  \frac{d^2p}{(2\pi)^2}.
$$
中心允许在此尺度合并。若全部非对角间距除以 $s$ 趋于无穷，第二项只余 $U(0)\sum_i q_i^2+o(1)$。第一项必须保留实际 $\alpha_s$，未给出乘以增长对数后的收敛速率。

证明时将 (5) 的两场差乘 $s$，改变量 $p=sk$。对 $|p|_\infty\le\pi s$ 令
$$
         G_s(p)=\frac1{2s^2}
                 \widehat B(p/s)^*\Delta_s(p,0)\widehat B(p/s),
$$
其余取零。由 (4) 及[高频小量 (1)–(2)](ultraviolet.md)，
$$
 \left|G_s(p)-\frac{2\pi^2\alpha_s e^{-|p|^2}}{|p|^2}\right|
                \le
      \begin{cases}
         C/|p|,&0<|p|\le1,\\
         C |p|^{-2-\eta},& |p|>1 .
      \end{cases}
$$
所以括号内的有号函数沿给定子列在 $L^1$ 中趋于 $F$，全部 Fourier 反变换一致收敛。对所减的高斯项，按中性将平面波换成减去一的差。若
$$
              G(x)=\int(1-\cos(p\cdot x)) e^{-|p|^2}
                                            \frac{d^2p}{(2\pi)^2|p|^2},
$$
则 $\Delta_x G=(4\pi)^{-1} e^{-|x|^2/4}$，由径向积分及 $G(0)=0$ 有 $G(x)=\Psi(|x|)/(2\pi)$。故得 (6)。不取子列也有相同的 $L^1$ 一致上界，且 $\Psi(r)=\log_+ r+O(1)$，因而 (1) 沿全部尺度成立。
