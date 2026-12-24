# 相关相位扰动和单边绝对净流

研究推导，待复核。对零场 XY，在取配分前允许一整张边相位表按中心高斯和对称独立增量来混合。增大高斯协方差、提高任意一种跳的强度或降低温度参数都使整数荷的 Fourier 矩不增。这里的跳可以同时改动很多边。若一次跳只涉及至多两条边，代价可用普通温度导数控制。特别地，一条边上**净流绝对值**的带荷增量受总重数的带荷增量控制。它补充了[奇重项的增量](sign.md)。

## 有限图上的相位

边定向一次，$n\in\mathbb Z^E$ 为净流。有限连通图、$J_e>0$，零场，$p$ 是总和零的整数荷。取实对称半正定矩阵 $T$，实边表 $v_g$ 与 $t_g\ge0$，先只取有限个 $g$。定义
$$
   w(n)=\exp\left[-\tfrac12 n^{\mathsf T} Tn
               +\sum_g t_g(\cos(v_g\cdot n)-1)\right],\qquad
   Z_p=\sum_{\operatorname{div}n=p}w(n)\prod_e I_{|n_e|}(J_e),
       \qquad G(p)=Z_p/Z_0 .
$$
这是在普通角模型的每条边角差上加相位，然后先对相位平均的结果。相位由协方差 $T$ 的中心高斯和独立的符号跳相加，每种跳独立取 Poisson 次，均值 $t_g$，每次等概率选 $v_g$ 或 $-v_g$。因此对 $v_g=\pi\mathbf1_g$，正好是[成组反号](group.md)的模型，$\eta_g=e^{-2t_g}$。

用 $\langle\cdot\rangle_p$ 记上面和式中的净流律。定义
$$
     Q_e=J_e\partial_{J_e}\log G(p),\qquad
     R(v)=\langle\cos(v\cdot n)\rangle_0
                          -\langle\cos(v\cdot n)\rangle_p .
$$
$R(v)$ 也就是沿该跳增加强度的负对数导数。以下各量非负，
$$
      Q_e,\qquad R(v),\qquad
      \langle(v\cdot n)^2\rangle_p-\langle(v\cdot n)^2\rangle_0 .
                                                                        \tag{1}
$$
故 $G(p)$ 关于 $T$ 在半正定矩阵序下递减。普通整数荷余弦的协方差也非负。

若 $v$ 仅支撑于至多两条边，取各 $|v_e|\le\pi$ 的代表，设 $J_e\le J_*$，则
$$
        \boxed{\qquad
             R(v)\le C_{J_*}\sum_e |v_e| Q_e .
        \qquad}                                                       \tag{2}
$$
另有一条允许在小角处积到一阶奇异性的界。令 $a$ 为支撑于至多两条边的整数表，则
$$
      \boxed{\qquad
       0\le \langle |a\cdot n|\rangle_p-\langle |a\cdot n|\rangle_0
              \le C_{J_*}\sum_e |a_e| Q_e .
       \qquad}                                                         \tag{3}
$$
两上界的常数对其它相位噪声、图大小、$p$ 和两条边的间距都一致。

## 两列定向和共同记录

与[成组反号的双流展开](group.md#已披露的方向乘积)一样，以 $k$ 为无向总重数，每支编号箭头有两列正负号 $\sigma,\tau$，两列的净流都为 $p$。各边的方向和写为 $a_e(\sigma)=\sum_i\sigma_{e,i}$，记向量为 $A$，第二列记为 $B$。这里 $A,B$ 只在本节使用，和 (3) 的 $a$ 无关。两份物理净流为 $n=(A+B)/2$ 和 $m=(A-B)/2$，有
$$
 w(n)w(m)=e^{-A^{\mathsf T}TA/4-B^{\mathsf T}TB/4}
      \prod_g e^{-2t_g}\exp\{2t_g\cos(v_g\cdot A/2)\cos(v_g\cdot B/2)\}.
$$
展开最后一批指数，记 Poisson 次数为 $l_g$。每列的共同乘子是
$$
   \psi_l(A)=e^{-A^{\mathsf T}TA/4}\prod_g \cos(v_g\cdot A/2)^{l_g}.
$$
它可有符号，但它本身是某个边相位概率的 Fourier 变换，具体地取高斯协方差 $T/2$，另加每个 $g$ 恰 $l_g$ 次独立的 $\pm v_g/2$。记此边相位为 $Y$。对角表 $\theta$ 及 $Y$ 写
$$
       L_l(f)=\mathbb E_Y\int e^{-ip\cdot\theta}
                        f(\nabla\theta+Y)\,d\theta ,\qquad
       C_k(x)=\prod_e\cos(x_e)^{k_e}.
$$
$L_l$ 与 $k$ 无关。用 $\mathbb E_l$ 平均独立的均值 $2t_g$ 的 Poisson 次数，记
$$
   [H]=\mathbb E_l\sum_k\prod_e\frac{(2J_e)^{k_e}}{k_e!}\ H(k,l).
$$
在两列目标各为 $p$ 时得到
$$
           Z_pZ_0=[|L_l(C_k)|^2].
$$
换成任意共同正弦插入也一样，先在每列做方向求和，再用 Fourier 变换。两份物理角以和差表示时，给两层各插相同的两个正弦即证明余弦协方差非负。更具体地，令
$$
  O_v C_k(x)=\frac{C_k(x+v/2)-C_k(x-v/2)}{2} .
$$
则
$$
 \begin{aligned}
  Z_pZ_0 Q_e
    &=\big[k_e|L_l(\sin x_e\ C_{k-\mathbf e})|^2\big],\\
  Z_pZ_0 R(v)
    &=2\big[|L_l(O_v C_k)|^2\big].
 \end{aligned}                                                        \tag{4}
$$
零重的项在第一行取零。第一行对物理重数之差用 $\sum_i\sigma_{e,i}\tau_{e,i}$。第二行用
$\cos(v\cdot m)-\cos(v\cdot n)=2\sin(v\cdot A/2)\sin(v\cdot B/2)$。这就证明了 (1) 的前两项。第三项也可以对 $R(hv)$ 令 $h\to0$，除以 $h^2/2$。绝对收敛由有限图上全部 Bessel 矩有界保证。

## 单变量的两种平移

令 $x=\cos u$，$y=\sin u$。半和、半差有展开
$$
 \begin{aligned}
  \frac{\cos(u+t)^m+\cos(u-t)^m}{2}
     &=\sum_{0\le k\le m/2} A_{mk}(t) x^{m-2k},\\
  \frac{\cos(u-t)^m-\cos(u+t)^m}{2}
     &=y\sum_{0\le k\le (m-1)/2}B_{mk}(t)x^{m-1-2k}.
 \end{aligned}
$$
对 $m\ge1$，
$$
      |A_{mk}(t)|\le\binom mk,\qquad
      |B_{mk}(t)|\le\binom mk\min(1,m|t|).                             \tag{5}
$$
证明把 $z=x^{-2}$ 当作形式变量。$A_{mk},B_{mk}$ 分别是
$$
  \Re(\cos t+i\sin t\sqrt{1-z})^m ,\qquad
  (1-z)^{-1/2}\Im(\cos t+i\sin t\sqrt{1-z})^m
$$
的 $z^k$ 系数。令 $P(z)=1-\sqrt{1-z}$，则括号内为 $e^{it}-i\sin t\,P(z)$。$P$ 的系数非负且常数为零，在所需的 $k\le m/2$ 范围，取 $P^j$ 的项可将 $\binom mj$ 放大到 $\binom mk$。对虚部，$j=0$ 时用 $|\sin(mt)|$，$j\ge1$ 时至少有一个 $|\sin t|$ 因子。再用
$$
          \sum_{j\ge0} P(z)^j=(1-z)^{-1/2}
$$
以及 $(1-z)^{-1}$ 的每项系数都是一，得到 (5)。$m=0$ 的半和是常数一。

## 在幂级数权下求和

取 $w_m=(2J)^m/m!$，$n=m-2k$。由
$$
         \binom mk\sqrt{\frac{(m-2k)!}{m!}}
                    \le \frac{2^k}{k!}
$$
可见，半和的矩阵元乘 $\sqrt{w_m/w_n}$ 后至多 $(4J)^k/k!$。在半差中 $n\ge1$，应从第一式 (4) 的 $n w_n$ 取权，于是
$$
    \sqrt{\frac{w_m}{n w_n}}|B_{mk}(t)|
        \le\frac{(4J)^k}{k!}
                        \frac{\min(1,m|t|)}{\sqrt n}
        \le\frac{(4J)^k\sqrt{1+2k}}{k!}\sqrt{|t|}.                    \tag{6}
$$
对这两类矩阵以固定 $k$ 的移位分项，在平方和范数中用三角不等式，再对 $k$ 求和。若平移只涉及两条边，整体半差是第一变量半差乘第二变量半和，加第一变量半和乘第二变量半差。两变量的矩阵元相乘，按 (6) 即证 (2)。$L_l$ 中其它所有角变量及 $l$ 都可以先固定。

对 (3)，用整数 $d$ 满足的恒等式
$$
       |d|=\int_{-\pi}^\pi\frac{1-\cos(dz)}{1-\cos z}\frac{dz}{2\pi}.
$$
不能直接对 (2) 的右边作此积分。应在 (6) 的第一步就取 $t=a_e z/2$，对 $dz/(2\pi(1-\cos z))$ 取平方和范数。由 $1-\cos z\ge2z^2/\pi^2$ 和在 $|z|\sim1/(m|a_e|)$ 处分段，
$$
     \int_{-\pi}^\pi
           \frac{\min(1,m^2 a_e^2 z^2/4)}{n(1-\cos z)}\frac{dz}{2\pi}
                      \le C(1+2k)|a_e|.
$$
$a_e=0$ 时直接取零。固定两个移位下标取完平方和范数后再相加，仍是阶乘可和。代入 (4) 即得 (3)。

## 可加入的连续幅度

(3) 也允许在 $w(n)$ 中另乘若干 $e^{-u_g|a_g\cdot n|}$，系数 $u_g\ge0$。先截掉上式积分在原点附近的一小段并作有限正和逼近，再用支配收敛即可。若所有 $a_g$ 都只涉及至多两条边，(3) 和逐参数链式法则给
$$
 G_{J',0}(p)\le G_{J,u}(p)\le G_{J,0}(p),\qquad
    J'_e=J_e\exp\left(-C_{J_*}\sum_g u_g |(a_g)_e|\right).
$$
除显式列出的新参数外，其它共同相位扰动保持不动。$J_e\le J_*$，常数取 (3) 的统一常数。特别每条边加入足够小的 $e^{-u |n_e|}$，不会把假设温带的内点直接推到磁化率有限的一侧。这里对任意多边的共同相位跳只证明了 (1)，未将 (2)–(3) 的常数扩展到大割。
