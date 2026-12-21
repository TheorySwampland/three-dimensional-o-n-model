# 正场横向质量与一根无场轴上的唯一性

在三维最近邻单位球面铁磁模型上取任意固定有限 $N\ge2$，$\beta>0$，假设 $m_*=0$。例如可以取[两个临界端点](../../continuity/sphere.md)。记唯一平移不变零场 Gibbs 态为 $\pi$，齐次 $hX$ 场的平移不变态为 $\pi_h$，$Y\perp X$。使用单分量归一化

$$
\begin{gathered}
 K_h(x)=\pi_h(Y_0Y_x),\qquad M(h)=\pi_h(X_0),\qquad
 \chi(h)=\sum_x K_h(x)=M(h)/h,\\
 \xi(h)^2=\frac{1}{6\chi(h)}\sum_x|x|^2 K_h(x),\qquad
 \rho(h)=hM(h)\xi(h)^2,\qquad
 \tau(h)=-\lim_{n\to\infty}n^{-1}\log K_h(n\mathbf e_1).
\end{gathered}
$$

$\tau$ 是正场横向的指数质量。下文的 $|x|$ 为欧氏模，$d(x)=|x|_\infty$。以下为研究推导，待复核。

## 判据

若

$$
       \boxed{\qquad
          \liminf_{h\downarrow0} B(h)<\infty,\qquad
                 B(h)=h\sum_{x\in\mathbb Z^3}\sqrt{K_h(x)} ,
       \qquad}                                                        \tag{1}
$$

则[可沿任一根轴逼近](axis.md#一根轴下的可逼近态)的零场态都等于 $\pi$。逼近中外部可以有任意垂直于该轴的实向量场，不要求共线。特别地

* 零场有限铁磁图在任何趋向原格的深内点都收敛到 $\pi$，包括普通自由立方体的固定中心，允许 $N\ge5$。不需预设聚点是纯态。
* 任一 Gibbs 态，只要在一根轴上给定幅度的零场 Ising 规格几乎处处唯一，就等于 $\pi$。包括[更一般的符号条件](interface.md)及确定性外自旋落在同一闭半球的情形。

检验 (1) 只需沿一列 $h\downarrow0$，无需上界常数小。以下是由强到弱的两条充分条件

$$
      \tau(h)\gtrsim (hM(h))^{1/3}
             \quad\Longrightarrow\quad
      \frac{\rho(h)}{\tau(h)}=O(1)
             \quad\Longrightarrow\quad B(h)=O(1).                    \tag{2}
$$

在 $N\ge3$ 时，第一项可以只用正场下的一荷能量或化学势检验。取一个垂直于 $X$ 的平面，用沿第一格轴的偏移和周期截面。由[体压强零区间](../../continuity/charge-mass.md#定理)，$\tau(h)=\lim_{L\to\infty} E_{L,hX}(1)$。等价地，对某个固定 $c>0$，只要在 $\mu=c(hM(h))^{1/3}$ 上有 $g_{hX}(\mu)=0$。这里实场和偏移不在同一平面。先固定 $h$ 取体极限，再沿弱场序列检验。式 (1) 还有下文的单方向整层二点版本。

与[单轴磁窗](window.md#一判据)的用途不同。该文的多尺度条件给定一份异态时辨认它的奇异部分，这里用 (1) 直接排除上述范围的异态。单用 $Q(h)=hM(h)\xi(h)^3$ 有界还没有得到 (1)，因为正场二阶长度可能远小于 $1/\tau(h)$。在实际临界点尚未证实 (1)。

## 核的平方根与二进壳

设 $K=K_h$。下面的常数对 $0<h\le1$ 一致。令 $D_j=\{x:2^j\le d(x)<2^{j+1}\}$，$U_j=\max_{x\in D_j} K(x)$。则

$$
        \boxed{\quad
          \sum_{j\ge0} 2^{3j}\sqrt{U_j}
                        \le C\left(1+\sum_x\sqrt{K(x)}\right).
        \quad}                                                       \tag{3}
$$

证明用到正场态的坐标及面对角反射正性，见[正场谱](../../continuity/crossover.md#一谱的局部紧性)。记 $S(r)=\sup_{d(x)\ge r}K(x)$。若 $z\in D_j$，在 $d(x-z)\le\delta 2^j$ 有

$$
        |K(x)-K(z)|\le C\delta S(c2^j)
        \qquad(0<\delta\le\delta_0).
$$

这里 $j$ 充分大。具体地对[反射差分 (7)](../../continuity/maximal.md#从大盒方差到两块)只用单点的 $Y$ 插入。证明中的两个反射平方范数就是间距至少 $c2^j$ 的两个 $Y$ 二点，故上界可用 $S(c2^j)$，不用任意单点函数的上确界。取 $z$ 最大坐标方向的带号单位步 $v$，再取 $v\pm\mathbf e_k$ 各选一号使投影至少为 $d(z)$，三条格基步上单步代价至多为 $C2^{-j}S(c2^j)$。连到 $x$ 只需 $O(\delta 2^j)$ 步，缩小 $\delta_0$ 后沿途法向间隔仍够大，即得此式。

若 $U_j\ge 2C\delta S(c2^j)$，取到最大值的点附近有至少 $c'\delta^3 2^{3j}$ 个位置的核不小于 $U_j/2$，均在 $2^{j-1}\le d(x)\le 2^{j+2}$。这类 $j$ 对左侧的贡献至多为 $C_\delta\sum_x\sqrt{K(x)}$。其余指标的贡献至多为

$$
     C'\sqrt\delta\sum_{j\ge0}2^{3j}\sqrt{S(c2^j)}
             \le C''\sqrt\delta
                   \left(1+\sum_{k\ge0} 2^{3k}\sqrt{U_k}\right).
$$

末步将上确界按 $k\ge j-O(1)$ 的壳求和再换序。固定充分小的 $\delta$ 后吸收即得 (3)。两和对每个 $h>0$ 都有限，由[正场加权旋转](../../ising-ii/positive.md#加权旋转)即可。

因此可用一方向的整层读数 $C_h(n)=\sum_{y\in\mathbb Z^2} K_h(n,y)$ 检验 (1)，准确地说

$$
            1+\sum_x\sqrt{K_h(x)}
              \asymp 1+\sum_{j\ge0} 2^{2j}\sqrt{C_h(2^j)} .            \tag{4}
$$

$C_h(n)$ 在 $n\ge0$ 不增，这是整层和在反射转移中的正谱表示。可先在横向大方片取面积平方根归一化的 $Y$ 和，其轴向二点是 $[0,1]$ 上的正谱矩，送方片边长趋于无穷，由可和性得 $C_h(n)$。对每壳用 Cauchy，且 $\sum_{D_j}K_h\le 6\cdot 2^j C_h(2^j)$，给出 (4) 的一个方向。反向时对 $j\ge1$ 有

$$
 2^{j-1} C_h(2^j)\le
      \sum_{2^{j-1}\le x_1<2^j} K_h(x)
             \le C\sum_{k\ge j-1}2^{3k} U_k .
$$

开根后乘 $2^{3j/2}$，在 $j$ 上先求几何和，再用 (3)，即得所需上界。$j=0$ 直接用 $C_h(1)\le C\sum_{k\ge0}2^{3k}U_k$。

## 排除异态

取可沿 $Y$ 轴逼近的 $\lambda$。若 $\lambda\ne\pi$，两态的 $V$ 投影律不同，其中 $V$ 为 $Y^\perp$ 上的全部坐标。否则由[平稳符号唯一性](../../ising-ii/quartet.md#一维块也可只取绝对值)及 Gibbs 更新，给定该投影后的条件律也必相同。由沿有限实场积分恢复局部矩母函数，可选固定 $i$ 和固定有限支撑 $Y^\perp$ 值实场 $t$ 使 $\lambda^t(V_i)\ne\pi^t(V_i)$。由 $\pi_h\to\pi$，[跨场比较 (3)、(4)](axis.md#一根轴下的可逼近态)给每个充分小的 $h$ 都有

$$
        c_{\lambda,t}\le h\sum_x
               \sqrt{K_\lambda(i,i+x)}\,\sqrt{K_h(x)} ,
           \qquad c_{\lambda,t}>0 .                                  \tag{5}
$$

这里没有对横核作不同图的单调比较。

$K_\lambda$ 非负且不超过一。另有

$$
         a_j=2^{-3j}\sum_{x\in D_j}
                           \sqrt{K_\lambda(i,i+x)}\longrightarrow0.
$$

事实上 $\lambda$ 在每一点的 $Y$ 均值都因共同反号而为零，$(1+Y_i)\lambda$ 是概率。将其分别以 $i+Q_L$ 内的点为根平移后等权平均，任一聚点平移不变且满足原 Gibbs 更新，因为所加单点权只影响接触该点的更新。故聚点为 $\pi$。读取根的 $Y$ 均值，得到 $K_\lambda(i,i+x)$ 在 $x\in Q_L$ 的平均趋零。只用非负性和 Cauchy 即得所言。这一步允许 $\lambda$ 不纯且不平移不变。

式 (5) 的右侧至多为 $h+h\sum_{j\ge0}a_j2^{3j}\sqrt{U_j}$。沿 (1) 的有界子列，(3) 保证去掉 $a_j$ 后的带 $h$ 总和一致有界，每个固定 $j$ 的项又趋零，矛盾。

## 由质量控制二阶尾

对 $0<h\le1$，$\tau=\tau(h)>0$ 且有一致上界。确实轴向二点是 $[0,1]$ 上的正谱矩，指数尾由加权旋转得到。近邻二点一致离零，给定可见坐标后符号二点至少为 $\tanh(\beta|Y_0Y_{\mathbf e_1}|)$，再用两点条件密度的一致下界即可。正谱及中垂面的反射 Cauchy 给

$$
        K_h(x)\le K_h(d(x)\mathbf e_1)\le K_h(0)e^{-\tau d(x)} .
$$

故固定 $h$ 有 $C_h(n)\le C(h)(1+n)^2 e^{-\tau n}$。由 $C_h$ 的正谱矩表示，代表测度支在 $[0,e^{-\tau}]$，从而

$$
             C_h(n+k)\le e^{-\tau k} C_h(n)\qquad(n,k\ge0).
$$

先用 $n=\lfloor l/2\rfloor,\ k=l-n$，再用立方对称，得到

$$
 \sum_x(1+d(x))^2 e^{\tau d(x)/4} K_h(x)
      \le C\sum_{l\ge0}(1+l)^2 C_h(\lfloor l/2\rfloor)
      \le C'\chi(h)\xi(h)^2 .
$$

最后用 $\xi(h)\ge c>0$，这由最近邻二点下界和 $K_h(0)\le1$ 得到。同样不带平方权时有 $\sum_x e^{\tau d(x)/4}K_h(x)\le C\chi(h)$，故 $\xi(h)\le C/\tau(h)$。由 Cauchy

$$
 B(h)^2
     \le C h^2 \chi(h)\xi(h)^2
                 \sum_x(1+d(x))^{-2}e^{-\tau d(x)/4}
     \le C'\frac{\rho(h)}{\tau(h)} .
$$

这证明 (2)。因而若出现上述任一类异态，就必须有 $B(h)\to\infty$，$\rho(h)/\tau(h)\to\infty$ 以及 $\tau(h)/(hM(h))^{1/3}\to0$，三个结论都沿全部 $h\downarrow0$ 成立。
