# 合并时小祖先的一项临界矩必发散

**研究推导，待复核。** 取三维最近邻周期磁化率端点 $\beta_*$，固定有限 $N\ge3$，W 和[可积二荷牛顿平台](../plateau/selector.md)。使用[两轴均开边](../reconnect/motion.md)或[一轴开边及条件圆周](../positive/supply.md)的单向运动，$X$ 为只合并的一轴。非负非零光滑紧支磁窗 $f,g$ 驱动，取固定充分小的 $T>0$，$K$ 为有内部且与两窗支撑有正距的紧盒。取光滑紧支 $f_0\ge0$，在 $K$ 及两枚磁窗的支撑的邻域都不小于一。

在两端及累计速度的任意共同极限中，按[全图块的合并](../reconnect/merge.md)记时刻零的磁块为 $\mu_c$，时刻 $T$ 的为 $\nu_C$，保留祖先对应 $c\mapsto\pi(c)$。只须在 $f_0$ 正的区域保留它们。令
$$
      m_c=\mu_c(f_0),\qquad
      d_c=\nu_{\pi(c)}(f)-\mu_c(f)\ge0 .
$$
略去 $m_c=0$ 的块。则
$$
   \boxed{\qquad
                \mathbb P\left\{\sum_c d_c^{4/3} m_c^{2/3}
                                    =\infty\right\}>0 .
                 \qquad}                                             \tag{1}
$$
作为对照，$\sum_c d_c m_c\le\sum_C\nu_C(f)\nu_C(f_0)$ 有所有固定阶矩。更定量地，对于全部充分小的 $\delta>0$，
$$
     \boxed{\qquad
      \mathbb E\sum_{m_c\le\delta} d_c m_c
              \gtrsim \frac{\sqrt\delta}{[\log(1/\delta)]^{3/2}} .
                  \qquad}                                            \tag{2}
$$
这里控制的是早期小块并入晚期大块所获得的磁权。尚未得到与 (1) 或 (2) 冲突的上界。

## 两端的磁测度与累计增量

写 $P_u=\tfrac12{:}\Phi_X(u)^2{:}$，$u=0,T$，实磁场用 $\sqrt2$ 规范。两种运动都有非负测度
$$
               M=\alpha(P_T-P_0),
$$
即累计速度。记
$$
        A_0=\sum_c\mu_c(f)\mu_c,\qquad
        A_T=\sum_C\nu_C(f)\nu_C.
$$
则
$$
                 A_T-A_0=\sum_c d_c\mu_c .                         \tag{3}
$$
确实 (3) 由逐块合并直接得到。这里用到两端相对原律的一致高于一次的密度矩。可先对状态密度截断，在截断事件上用[合并公式 (1)](../reconnect/merge.md#按同一份开边次序取极限)再去截断。等价地，其证明中单层磁平方的任意固定阶矩改用 Hölder，奇异性及小块平方和的零极限由一致绝对连续性传来。在条件圆周版本中，$X$ 的开边和绝对值也满足这些条件，见该运动的[密度界 (2)](../positive/supply.md#有限图上的运动)。因而 (3) 的所有量在紧盒中皆有任意固定阶矩，求和可以先留有限编号再放开。

固定非负对称光滑紧支近似单位 $\eta$，在原点附近严格正，写 $F_l=\eta_l*F$。取非负光滑 $\chi$ 支在 $K$ 内部，在一座有内部的小盒上为一。只用充分小的尺度，以使所有卷积支撑仍在 $f_0\ge1$ 内。记
$$
             I_l=\int\chi(x) M_l(x) (A_T)_l(x)\,dx .
$$
有 $c>0$，使所有充分小 $l$ 满足
$$
      \mathbb E\int\chi M_l\min\{1,\sqrt l\,(A_T)_l\}
                       \ge c.                                      \tag{4}
$$
说明这个下界。格点上从 $[0,T]$ 独立均匀抽时刻 $u$，$A_T\ge A_u$，$A_u$ 用同一枚 $f$。在有正量的瞬时交点上，$X$ 块的 $f$ 质量有固定正下界，且该点旁半径 $c_0 l$ 内同块质量至少为固定正数乘 $l^{5/2}$。两轴开边时见[两枚块的选择 (4)](../reconnect/clockmass.md#真交点同时看两枚块)，条件圆周时见[稀有位置 (3)](../reconnect/persist.md#一份稀有的位置集合)。可先在更小盒取点，选 $c_0$ 足够小，在该点 $c_0l$ 内 $\sqrt l\,(A_T)_l$ 便也有固定正下界。由 $\eta$ 的正底得到平滑后下界。将瞬时速度在 $u$ 下平均再乘 $T$ 就给 (4)。固定 $l$ 先取格距极限，所有测试都有一致高矩。这个用法不要求把单时刻极限识别为给定轨道的时间密度。

特别 $\mathbb E I_l\ge c/\sqrt l$。令 $l_j=2^{-j}l_0$。还有
$$
       \liminf_n
       \mathbb P\left\{\frac1n\sum_{j=1}^n\sqrt{l_j}\,I_{l_j}
                                         \ge c/2\right\}>0,         \tag{5}
$$
因为 (4) 左侧的积分被 $\sqrt l I_l$ 控制，也被 $M$ 在固定紧盒的质量控制，故对这些截断积分的平均使用 Cauchy 即可。

## 保留一枚块的三次 Wick 余项

定义线性泛函
$$
 \begin{aligned}
   k_l(y)&=\iint\chi(x)\eta_l(x-z)\eta_l(x-y)G(z-y)\,dz\,dx,\\
   b_l(P,\nu)&=\int\chi(x)P_l(x)\nu_l(x)\,dx-\nu(k_l).
 \end{aligned}
$$
在任一端单独写 $(P,\{\nu_c\})$，则
$$
 \begin{aligned}
     \mathbb E\sum_c |b_l(P,\nu_c)|^2 &\lesssim 1+\log(1/l),\\
     \mathbb E\sum_c |b_l(P,\nu_c)-b_{2l}(P,\nu_c)|^2 &\lesssim 1 .
 \end{aligned}                                                       \tag{6}
$$
为证，可在该时刻给所有开块独立补上等概符号 $\sigma_c$。$P$ 可由该时刻的绝对值读出。[单色平方的条件恢复](../thickness/square.md#总平方半径为一时)在原律成立，转到所给时刻用密度矩。磁场 $\Phi$ 的符号展开为 $\sum_c\sigma_c\nu_c$，用[无尘估计](../reconnect/sign.md#任意小团簇的总贡献)即可在每个固定光滑窗上取极限。故 $b_l(P,\nu_c)$ 是
$$
                \mathcal C_l=\int\chi P_l\Phi_l-\Phi(k_l)
$$
对块符号取一次投影的系数。这一构造只在两端各自补符号，无须在两端使用同一组符号。

在原高斯场律下，$k_l$ 项正好是 $P_l\Phi_l$ 唯一的一次内缩并，所以 $\mathcal C_l$ 是三次齐次 Wick 词。对距离 $d\ge C l$ 的两中心，三份跨中心核的乘积为 $O(d^{-3})$。把任一侧半径从 $l$ 改为 $2l$ 再相减，因三个自变量的移动均为 $O(l)$，均值定理给 $O(l d^{-4})$。在 $d<C l$ 内积分前，平滑后的均值为 $O(l^{-3})$，因为每侧至多两个位置重合，放缩后至多一对位置之间有两份相同核。也可对两个约束在同一位置的外腿用 $|x|^{-2}$ 的局部可积性，余下一条边单独积分。积分得 $\|\mathcal C_l\|_2^2\lesssim1+\log(1/l)$ 和 $\|\mathcal C_l-\mathcal C_{2l}\|_2^2\lesssim1$。固定三次高斯 Wick 词的任意固定阶范数受其二阶范数控制，直接按 Wick 配对逐个张量取 Cauchy 即得。故可用密度矩换至该时刻的律，再作条件投影即得 (6)。同样的论证还给 (6) 两个平方和的任意固定阶范数界，阶数不改变右端幂次。

## 所有位置上的尺度平均

对于 $b_{j,c}=b_{l_j}(P_0,\mu_c)$ 和 $e_{j,c}=b_{j,c}-b_{j-1,c}$，有
$$
  \sup_{c,n}\frac1n\sum_{j=1}^n
                 \frac{l_j|e_{j,c}|}{m_c}
                    \le C_*<\infty\qquad\text{几乎处处}.             \tag{7}
$$
此外 $\|\sup_c l_j|b_{j,c}|/m_c\|_p\lesssim_p 1+j$，且此上确界超过 $C(1+j)$ 的尾概率可取 $O(2^{-Aj})$，其中 $A$ 可通过提高 $C$ 任意指定。

确实 $l_j\|k_{l_j}\|_\infty\lesssim1$。另一个测试是
$$
          B_j(y)=l_j\int\chi(x)\eta_{l_j}(x-y)(P_0)_{l_j}(x)\,dx .
$$
只须控制 $\sup_y n^{-1}\sum_{j\le n}|B_j(y)|$。这是[所有中心的控制](../thickness/recovery.md#对所有中心的共同控制)的带号版本，说明如下。固定 $y$，将每个 $B_j(y)$ 乘任意确定符号再相加，作为 $P_0$ 的测试时，其绝对核由
$C\sum_{j\le n}l_j^{-2}\mathbf1_{|z-y|\le C l_j}\le C'|z-y|^{-2}$ 控制。相应高斯二次型的算子范数有与 $n$ 无关的界，由三维 Hardy 不等式，或直接对核 $|u|^{-1}|u-v|^{-1}|v|^{-1}$ 用权 $|u|^{-3/2}$ 作 Schur 检验。后一积分按放缩为常数乘 $|u|^{-3/2}$，原点、$u$ 处及无穷远均可积。平方 Hilbert–Schmidt 范数为 $O(n)$，因为两层的核积分由 $C\min(l_i/l_j,l_j/l_i)$ 控制，直接积 $G^2$ 即得。由实高斯二次型的对角展开，固定充分小 $c>0$ 后，对数指数矩至多为 $C n$。对全部 $2^n$ 种符号及紧盒中网距 $l_n^2$ 的格网用并集界，得到在该网格上平均绝对值的统一指数尾。

为从网格延到连续位置，每个固定 $p$ 下有 $\|\sup_y|\nabla B_j|\|_p\lesssim_p l_j^{-3/2}$。例如一阶、二阶位置导数的点态范数由同阶缩放为 $C_p l_j^{-1}, C_p l_j^{-2}$，在半径 $l_j$ 的球上用一次 Sobolev 嵌入控制一阶导数，覆盖紧盒后取阶数至少为 $6$。所以网格误差的任意固定阶范数为 $O_p(l_n^{1/2})$，可任取足够高阶求和。单层也可用同一格网及同一尾界。对 $\mu_c$ 积分即得所称结论。

## 临界矩

由 (3) 有精确式
$$
    \frac{I_{l_j}}\alpha
       = b_{l_j}(P_T,A_T)-b_{l_j}(P_0,A_0)
                                 -\sum_c d_c b_{j,c}.                \tag{8}
$$
右边前两项分别由 (6) 和块权平方和的矩界控制，一次范数至多 $C\sqrt{1+j}$。现在将 (8) 与上一尺度相减，再乘 $\sqrt{l_j}$ 平均。左侧除去 $1/\alpha$ 后为
$$
       (1-2^{-1/2})\frac1n\sum_{j=1}^n\sqrt{l_j} I_{l_j}
              +\frac{\sqrt{l_n} I_{l_n}-\sqrt{l_0} I_{l_0}}{\sqrt2 n}.
$$
故由 (5) 不能依概率趋零。前两项的差在所述平均后趋零。

若 (1) 不成立，令 $R_k=\sum_{c>k}d_c^{4/3}m_c^{2/3}$，则 $R_k\downarrow0$ 几乎处处。由 Hölder，
$$
 \begin{aligned}
   \frac1n\sum_{j=1}^n\sum_{c>k}
                          d_c\sqrt{l_j}|e_{j,c}|
   &\le
   \left(
    \frac1n\sum_{j=1}^n\sum_{c>k}d_c^{4/3}m_c^{2/3}
                 \left(\frac{l_j|e_{j,c}|}{m_c}\right)^{2/3}
   \right)^{3/4}
   \left(\frac1n\sum_{j=1}^n\sum_c |e_{j,c}|^2\right)^{1/4}\\
   &\le C_*^{1/2} R_k^{3/4}
              \left(\frac1n\sum_{j=1}^n\sum_c |e_{j,c}|^2\right)^{1/4}.
 \end{aligned}
$$
末因子由 (6) 依概率有界，故尾项可略。任意有限编号的平均趋零，直接用 (6)、$d_c$ 的二阶界及 $\sqrt{l_j}$ 求和即可。这与左侧矛盾，证明 (1)。

## 一致尾下界

对 (8) 不作尺度差。重于 $\delta$ 的项由
$$
           \sum_{m_c>\delta}d_c^2
                \le\delta^{-1}\sum_C \nu_C(f)^2\nu_C(f_0)
$$
及 (6) 上控平均绝对值为 $C\sqrt{(1+j)/\delta}$。取 $\delta=B l_j(1+j)$，$B$ 固定充分大。由 (4)，充分大的 $j$ 必有
$$
            \mathbb E\sum_{m_c\le\delta} d_c|b_{j,c}|
                                           \gtrsim l_j^{-1/2}.
$$
按 (7) 后的单层尾界和 $\sum d_c m_c$ 的二阶矩，左边至多
$$
      C(1+j)l_j^{-1}\mathbb E\sum_{m_c\le\delta}d_c m_c
                           +o(l_j^{-1/2}) .
$$
代回 $\delta$，相邻两个门槛比有界，利用单调性填充即可得 (2)。
