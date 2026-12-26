# 两个不同偏移的平面外记录熵

研究推导，待复核。固定三维最近邻单位球面的有序逆温及 $N\ge3$，采用[小一幂的同面场](fine.md)中的 $h=r^{2+\delta}$，$r\downarrow0$。记 $n=N-2$，$A=m^2/\rho$，给 $X,Y$ 平面沿第一格轴化学势 $c r$，全图另外 $n$ 根坐标 $z$ 的边缘为 $\Lambda_c$，所有偏移的实场均为 $hX$。先取偶周期立方盒的体极限。

## 结论

每个固定 $c>0$ 和 $d\ge0$，
$$
 \boxed{\qquad
      \liminf_{r\downarrow0}\liminf_{V\to\infty}
        \frac{\mathsf D(\Lambda_c\Vert\Lambda_d)}{V r^3}
         \ge \frac n{24\pi}(c-d)^2(c+2d).
     \qquad}                                                        \tag{1}
$$
特别地，$(c,d)=(1,0),(1,2)$ 的常数分别为 $n/(24\pi)$、$5n/(24\pi)$。两项均用于[三次项系数下界](cubic.md)。第一项可用零场小块的负二次测试，第二项需要正二次测试。后者直接借带偏移、正实场的锥管估计对数配分，避免在该图上使用空间反射正性。

## 块协方差与有界块源

取格点立方块 $C$，边长 $l$ 使 $rl\to b>0$。先让大盒周期为 $l$ 的偶数倍，设
$$
           X_C=\frac r{\sqrt A}\,l^{-3/2}\sum_{i\in C} z_i .
$$
$X$ 表示这些块变量组成的实向量，分量数 $m_B=n V/l^3$，以下同面实场轴与该向量按上下文区分。写 $K_c$ 为 $\Lambda_c$ 下的协方差。由于平面外正交对称，$K_c$ 各坐标独立成块且有同一矩阵。固定 $r$ 的体极限中，普通实场有正指数尾，带偏移图也有[正场局部极限及指数尾 (4)](biased.md#局部收敛与指数尾)。因此周期卷积的符号趋于相应的无限格符号，在各自的格频上一致。这可先截断距离后逐项传递，再用尾估计。尤其 $c>0$ 时 $\|K_c\|\le C_c$ 在体积充分大后成立，因取块平均是正交投影，[原谱的统一界](band.md#结论)可直接用。

取 $\mathcal B_b=[-\pi/b,\pi/b)^3$，$p_j=p+2\pi j/b$，$\chi_b=b^{-3/2}\mathbf1_{[0,b]^3}$，
$$
         w_j(p)= b^{-3}|\widehat\chi_b(p_j)|^2,\qquad
            Q_c(p)=\sum_{j\in\mathbb Z^3}
                       \frac{w_j(p)}{|p_j|^2+c^2}.
$$
$Q_0$ 只在 $p\ne0$ 处使用。$\sum_j w_j=1$。对 $c>0$， $K_c$ 的单坐标符号在以 $b$ 重标后的频率上趋于 $Q_c$，收敛在一次可积范数中。确实，格块频率 $q=b p$ 对应原格频率 $(q+2\pi j)/l$，只取落在原基本格频区的项，其权是
$$
        \left|l^{-3}\sum_{x\in[0,l)^3\cap\mathbb Z^3}
                    e^{\mathrm i(q+2\pi j)\cdot x/l}\right|^2.
$$
这些权总和为一，固定项趋于 $w_j(p)$。每项乘 $S_c^r((q+2\pi j)/(rl))/A$，由[缩放谱 (1)](fine.md#结论)及 $rl\to b$ 有所需收敛。尾用权的总质量及谱的一致界。于是对 $c,d>0$ 及任意连续函数 $\Phi$，
$$
   \lim_{r\downarrow0}\lim_{V\to\infty}
        \frac{\operatorname{Tr}\Phi(K_c,K_d)}{V r^3}
       = n\int_{\mathcal B_b}\Phi(Q_c,Q_d)\,\frac{d^3p}{(2\pi)^3}.
                                                                    \tag{2}
$$
两矩阵同用块上的 Fourier 基。对于阈值处的截断，可用连续逼近或在水平集零测处取阈值。

对任意 $d\ge0$、每个分量模不超过固定 $T$ 的实向量 $v$，有
$$
     \log\mathbb E_{\Lambda_d} e^{v\cdot X}
       =\tfrac12 v^{\mathsf T} K_d v + O_{b,T}(V r^{4-3\delta}).
                                                                    \tag{3}
$$
这是在同面实场 $h$ 上另加逐点模至多 $C_{b,T}r^{5/2}$ 的平面外场。沿该方向乘复参数，在半径 $c_{b,T} h r^{-5/2}$ 圆盘上由[两荷源锥管](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)有无零点。记录边缘为正，故对数增量实部至多 $C h V$，在半径缩半后模有同阶界。反号对称去奇次，由 Cauchy 余量至多 $C h V(r^{5/2}/h)^4$。若只读一块，右侧 $V$ 可以换为 $l^3$，因为体积因子只用于估计所加场的绝对值之和。对 $d>0$ 结合 $\|K_d\|$ 的界，这特别给每个单独分量的一致四阶矩。估计 (3) 不依赖 $v$ 的变化方式。

## 正二次测试

设 $d>c>0$，取 $a=d^2-c^2$，则 $a\,Q_d(p)\le a/d^2<1$。取数 $t_0,t_1$ 使
$$
               d^{-2}<t_0<t_1<a^{-1}.
$$
用非增连续函数 $f$ 在 $[0,t_0]$ 上取 $a$，在 $[t_1,\infty)$ 上取充分小的正常数 $a_0$，使 $a_0\|K_d\|\le1/2$。置 $\Sigma=f(K_d)$。于是 $\Sigma\succeq a_0 I$，$\|\Sigma K_d\|$ 严格小于一且一致离开一。由 (2)，
$$
        \lim_{r\downarrow0}\limsup_{V\to\infty}
             \frac1{m_B}\operatorname{Tr}(\Sigma-a I)^2=0 .
                                                                    \tag{4}
$$

取独立实高斯 $G\sim\mathcal N(0,\Sigma)$，用下列函数作相对熵测试，
$$
             H_T(X)=\log\mathbb E_G
                     [e^{G\cdot X}\mathbf1_{\{\|G\|_\infty\le T\}}].
$$
按 (3) 后再放开高斯积分，
$$
        \log\mathbb E_{\Lambda_d} e^{H_T(X)}
          \le -\tfrac12\log\det(I-\Sigma K_d)
                                  + C_{b,T}V r^{4-3\delta}.        \tag{5}
$$
另一方面令 $y=\Sigma X$，将 $y$ 的每个坐标截到 $[-T/2,T/2]$，记截后向量为 $y_0$。配方后，$H_T(X)-X^{\mathsf T}\Sigma X/2$ 是 $\|G+y\|_\infty\le T$ 的对数概率。只须 $\|G+y-y_0\|_\infty\le T/2$。将高斯中心移回，按此对称小盒内的反号对称性取 Jensen，得到
$$
      H_T(X)\ge \tfrac12 X^{\mathsf T}\Sigma X
              -\frac{|y-y_0|^2}{2a_0}-C m_B e^{-c_*T^2}
                                                                    \tag{6}
$$
于 $T$ 充分大时。这里中心高斯各坐标落在对称区间的联合概率至少是各边缘概率之积。可每次给定最后一个坐标，其余坐标落入对称盒的条件概率随该坐标绝对值不增，因为对称凸集的平移高斯质量偶且按 Prékopa 定理对数凹。逐次应用一维同向关联即可。

在 $\Lambda_c$ 下，
$$
       \mathbb E |y-y_0|^2\le
            2\operatorname{Tr}[(\Sigma-a I)^2 K_c]+C_{a,b,c} m_B/T^2
$$
由截断距离的 Lipschitz 性及单块四阶矩即得。用 (4)–(6) 及相对熵变分，先送体积、再送 $r\downarrow0$、最后放开 $T$，得到 (1) 的左端至少为
$$
         \frac n2\int_{\mathcal B_b}
               [a Q_c+\log(1-a Q_d)]\frac{d^3p}{(2\pi)^3}.          \tag{7}
$$
因为 (2) 的极限中 $f(Q_d)=a$。这里没有从谱的积分收敛推出最大本征值收敛。

## 负二次测试

设 $0\le d<c$，置 $a=c^2-d^2$。用 $-a|X|^2/2$ 作熵测试。实际均值由 (2) 得到，需给 $\Lambda_d$ 下的负指数矩上界。

当 $d>0$ 时用高斯 Fourier 积分，
$$
          \mathbb E_{\Lambda_d} e^{-a |X|^2/2}
                =\mathbb E_G \mathbb E_{\Lambda_d} e^{\mathrm i G\cdot X},
                       \qquad G\sim\mathcal N(0,a I).
$$
这里不能只在所有 $|G_i|\le T$ 上应用 (3) 再平凡地加尾概率，因为体积先增长。下面改为逐块保留高斯的限幅部分。在单个实数上取
$$
           f_T(x)=\mathbb E_{|g|\le T}
                           e^{\mathrm i g x},\qquad g\sim\mathcal N(0,a)
$$
其中下标指未归一的截断积分。则 $f_T(x)\ge e^{-a x^2/2}-\varepsilon_T$，$\varepsilon_T=\Pr(|g|>T)$。故
$$
       e^{-a |X|^2/2}\le\prod_i(f_T(X_i)+\varepsilon_T)
$$
且各因子非负。展开右侧，对选择截断积分的坐标集 $S$，(3) 的纯虚版本按同一复盘及余量成立。取模后把高斯积分放开，该项的期望至多
$$
       \varepsilon_T^{m_B-|S|}
          e^{C_{b,T} V r^{4-3\delta}}\,
                             \det(I+a K_{d,S})^{-1/2},
$$
其中 $K_{d,S}$ 为主子阵。由 Schur 补，
$\det(I+a K_{d,S})^{-1/2}\le
 \det(I+a K_d)^{-1/2}(1+a\|K_d\|)^{(m_B-|S|)/2}$。求和后每个坐标多付的对数代价至多 $C_{a,d}\varepsilon_T$，故可在最后送 $T\to\infty$。得到与 (7) 对应的下界
$$
         \frac n2\int_{\mathcal B_b}
            [\log(1+a Q_d)-a Q_c]\frac{d^3p}{(2\pi)^3}.             \tag{8}
$$

当 $d=0$ 时，$\Lambda_0$ 仍有同面场 $h$。对任意固定 $q>1$，置 $\theta=1-1/q$，用 $-\theta a |X|^2/2$ 作测试。由普通实场 Hölder，
$$
  \frac1V\log\mathbb E_{\Lambda_0}e^{-\theta a |X|^2/2}
    \le \frac{P_V(qh)}q-P_V(h)
          +\frac\theta V\log\mathbb E_{\rm 无场} e^{-a |X|^2/2},
$$
$P_V$ 为有限盒普通增压。前两项取体极限后是 $O_q(h^{3/2})=o(r^3)$，因为实际磁化的一阶项抵消。最后一项用[零场块压强 (8)](entropy.md#小块的频率)取 $\omega=c r$，块宽尺度相应为 $c b$，放大压缩周期后即得 (8) 中含对数的项乘 $\theta$ 所需的界。具体地，将那里的三维频率按 $p\mapsto p/c$ 缩放，算子的符号变为 $c^2 Q_0(p)$。再送 $q\to\infty$ 得 (8)。

以上可一直用整铺周期。若原周期不整除 $l$，只在能整铺的部分测试，余下至多 $O_l(V^{2/3})$ 点。固定 $r$ 后，各期望的卷积主阵可与小块周期矩阵按归一迹比较，截断距离后仅边界有差别，长尾由指数可和性控制。负二次测试在 $d=0$ 时也可先切去余条，沿完整小块的端面重新闭合周期，两个实图的对数配分改变量均至多 $O_l(V^{2/3})$。因此下界对体积下极限成立。

## 缩小格块

两种被积函数都非负。(7) 用 $x/(1-a x)$ 的凸性得 $Q_c\ge Q_d/(1-a Q_d)$，(8) 用 $x/(1+a x)$ 的凹性得 $Q_c\le Q_d/(1+a Q_d)$。两者均可由 $a|Q_c-Q_d|$ 放大，后者至多
$$
                     \frac{a^2}{(|p|^2+c^2)(|p|^2+d^2)} .
$$
在 $d=0$ 时仍可积。送 $b\downarrow0$，$w_0(p)\to1$。由支配收敛，两式都变成
$$
       \frac n2\int_{\mathbb R^3}
           \left[\frac{d^2-c^2}{|p|^2+c^2}
                  +\log\frac{|p|^2+c^2}{|p|^2+d^2}\right]
                                           \frac{d^3p}{(2\pi)^3}
            = \frac n{24\pi}(c-d)^2(c+2d).
$$
末式可对 $d^2$ 求导，积分内两份倒数之差的积分为 $(d-c)/(4\pi)$，再从 $d=c$ 积回即可。$d=c$ 时原式恒为零。
