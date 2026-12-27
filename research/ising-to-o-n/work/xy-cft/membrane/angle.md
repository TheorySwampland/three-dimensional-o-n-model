# 两张相交的图与真平面的转角

**条件定理，研究推导待复核。** 沿用[折面图](hinge.md)的 W、U、H、(P)、正时距磁词 $F,G$ 及完整中面 $X$。实值的中面预测写 $f,g$，允许有限线性组合及所述高度平均。记 $e_{f,g}(x)$ 为[平面正能量密度](../pruning/density.md)。本页使用[两块薄层的交叉估计 (6)](seam.md#两份实际预测增量)，所用两个图不必嵌套。角度公式在真实欧氏概率空间中成立。

## 预测的二阶距离

对全局 Lipschitz 的实函数 $a$，记 $P_a(t)$ 为给定 $z<t a(x)$ 真磁记录的条件期望。这里高度采用加号，$P_0(t)F=f$。任意两份全局 Lipschitz 的 $a,b$ 均有
$$
  \boxed{\quad
   \lim_{t\downarrow0}
    \frac{\langle(P_a(t)-P_b(t))F,(P_a(t)-P_b(t))G\rangle}{2t}
                       =\int |a-b|\,e_{f,g}\,d^2x .
     \quad}                                                         \tag{1}
$$

先用同一 $F$。若 $b\le a$，左边分子正是两个预测二阶矩的差，故由[预测的一阶导数 (1)](hinge.md#结论)成立。一般的 $a,b$ 先取 $c=a\wedge b$，按一条嵌套路径分别从 $c$ 出发，得到
$$
             \limsup_{t\downarrow0}
                 \frac{\|(P_a(t)-P_b(t))F\|_2^2}{2t}
                            \le 2\int |a-b| e_{f,f}\,d^2x .        \tag{2}
$$
这已经保证可在 $L^1(e_{f,f}\,d^2x)$ 中逼近两个高度后再计算左边的极限。确实对平方根使用三角不等式即可。由零次与二次能量矩有限，截断再磨平可把 $a,b$ 均限于紧支光滑函数。

若 $a=c+u$、$b=c+v$，其中 $c,u,v$ 光滑紧支、$u,v\ge0$ 且支撑正离，则两份从 $c$ 出发的增量在二阶内积中只有 $o(t)$ 的交叉项，正是[条件信息的推论](seam.md#两份实际预测增量)。故 (1) 成立。剩下只需在 $a=b$ 附近作逼近。取光滑非负 $\varphi_\delta$，在 $s\le\delta$ 为零，$s\ge 2\delta$ 为 $s$，并同 $s_+$ 一致相差至多 $2\delta$。置
$$
            u=\varphi_\delta(a-b),\quad v=\varphi_\delta(b-a),
                  \quad c=a-u .
$$
两支撑紧且互离，$c+v$ 与 $b$ 一致相差至多 $4\delta$。用 (2) 令 $\delta\downarrow0$ 即得 (1)。再极化到 $F,G$。所有关于两份增量的证明对高度平均仍成立，因[一阶导数的高度平均](hinge.md#高度平均)保留了各自的二阶上界，交叉估计另只需固定高矩。

## 真实转角

固定切向单位向量 $u$ 及实数 $c$。在平面内绕直线 $u\cdot x=c$ 向法向转动 $\alpha$，取使平面变为 $z=(\tan\alpha)(u\cdot x-c)$ 的方向。记 $R_\alpha$ 为在真实磁场函数上搬动全部读取位置的酉群。则
$$
  \boxed{\qquad
       \lim_{\alpha\to0}
          \frac{\langle(R_\alpha-1)f,(R_\alpha-1)g\rangle}
               {2|\alpha|}
                     =\int |u\cdot x-c|\,e_{f,g}(x)\,d^2x .
          \qquad}                                                   \tag{3}
$$
对固定 $a=u\cdot x-c$ 和 $t=\tan\alpha$，整面分隔、欧氏转动不变给
$$
               P_a(t)F=R_\alpha E[R_{-\alpha}F\mid X].
$$
因为支撑离开原面正距，全部旋回后的词仍在正侧。固定正时间余量下反射 Gram 核可微到任意固定阶，故
$$
                 \|E[R_{-\alpha}F\mid X]-f\|_2=O_F(|\alpha|).
$$
具体在反射内积中旋转两份正侧准备后，跨侧保留间隔，同侧各词内也有不同高度的间隔。对两份角度各求一次导数的积分一致有界，按两次微积分即有上述平方估计。同一论证适用于 $G$。于是 (1) 中把 $P_a(t)F$ 换成 $R_\alpha f$，除以 $\sqrt{|t|}$ 后误差趋零。取 $b=0$，得到 (3) 的正角一侧，负角用酉性。两份不同轴的转动也可分别换成图投影。若都以角度 $\alpha$ 运动，则把 (3) 中的 $R_\alpha-1$ 换为两转动之差，右边相应为两份仿射速度之差的绝对值。

## 角频率尾

将真欧氏二阶空间复化。写 $R_\alpha=e^{i\alpha J}$，$J$ 的频率是整数，因为转过 $2\pi$ 为恒等。令 $p_n=\|\mathbf 1_{\{n\}}(J)f\|_2^2$，$M=\int |u\cdot x-c| e_{f,f}\,d^2x$。则
$$
                   \boxed{\qquad
                    \lim_{L\to\infty} L\sum_{|n|>L}p_n
                                         =\frac{2M}{\pi}.
                         \qquad}                                    \tag{4}
$$
这里 $J$ 是真概率空间的转角生成元，没有将其绝对值当成反射空间的 Lorentz 生成元。

确实 $\sum_n(1-\cos n\alpha)p_n=M|\alpha|+o(|\alpha|)$ 且全实轴由 $C|\alpha|$ 上盖。令 $\alpha$ 为方差 $2s$ 的中心高斯数，支配收敛给
$$
                \sum_n(1-e^{-s n^2})p_n
                      =2M\sqrt{s/\pi}+o(\sqrt s).
$$
写 $U(y)=\sum_{n^2>y}p_n$，则对每个 $\sigma>0$，
$$
        \int_0^\infty e^{-\sigma y} L U(L^2y)\,dy
                              \longrightarrow \frac{2M}{\sqrt{\pi\sigma}} .
$$
右边是 $2M/(\pi\sqrt y)$ 的 Laplace 积分。为说明可在 $y=1$ 取值，先乘 $e^{-y}$，将两边测度推到 $q=e^{-y}\in[0,1]$。取整数 $\sigma\ge1$ 即得全部非负整次矩收敛，故由多项式逼近得有限测度弱收敛。于是原积分在任意固定紧正区间的质量收敛。利用 $U$ 非增，分别取 $1$ 两边短区间的平均上盖和下盖，再缩短区间，即得 (4)。
