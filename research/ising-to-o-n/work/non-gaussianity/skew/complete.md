# 有界总边强下未接场比值也会指数下降

**研究推导，待复核。** 这是[未接场双桥检验](riccati.md)的完全图对照。每点总边强一致有界，外场来自真正的全轴去均值高斯报告，且最大单点场依概率趋零。原图的磁窗有高斯极限。用一个只含非负实积分的精确公式可见，单桥和任意固定条数的未接场桥在同一个指数单位下增长，故双桥比值仍然趋零。

## 结论

固定有限整数 $N\ge3$。本页直接使用单位向量 $s_i$，不含 $\sqrt2$。取 $n$ 点完全图，记
$$
     \delta=n^{-1/3},\qquad \lambda_0=N-\delta,\qquad
     M=\sqrt{\delta/n}\sum_{i=1}^n s_i .
$$
作用为 $\lambda_0|\sum_i s_i|^2/(2n)$。对角线只给常数。原图有
$$
       M\Longrightarrow\mathcal N(0,I_N),\qquad
       \left\langle e^{a |M|^2/2}\right\rangle
                         \to(1-a)^{-N/2}\qquad(0\le a<1).
                                                                    \tag{1}
$$
令 $Q=I-\mathbf1\mathbf1^{\mathsf T}/n$，在所有实轴报告
$O=\sqrt{t\delta}\,Q s+\xi$，$\xi$ 是独立标准高斯表，$t>(N+2)/2$ 固定。在后验图中再加 $x|M|^2/2$，写作
$$
       h=\sqrt{t\delta}\,QO,\qquad
       \lambda=N+(t+x-1)\delta,\qquad
          \frac{\lambda}{2n}\left|\sum_i s_i\right|^2+\sum_i h_i\cdot s_i .
$$

以 $U_k(x)$ 表给定报告后，$k$ 条指定配对的未接场桥的总质量，端点使用 $M$ 中的系数，$U_0=1$。对每个固定 $k\ge1$ 及 $0<a<1$，依真实报告概率，
$$
 \boxed{\qquad
     \sup_{0\le x\le a}
      \left|\frac{\log U_k(x)}{n\delta^2}-J(x)\right|\to0,\qquad
        J(x)=\frac{[2t-(N+2)(1-x)]^2}{4N^2(N+2)} .
        \qquad}                                                     \tag{2}
$$
故 $U_2(x)/U_1(x)^2$ 在整个区间上一致指数下降，哪怕真实磁压强在 $x=a$ 处依概率紧。后者由 (1) 及后验平均即得。这不涉及最近邻模型的几何，尤其不能排除利用它的二荷纪录得到相反的界。

## 完全图的额外坐标

以下固定实向量表 $h$ 和 $\lambda>0$。置
$$
   f(z)=\sum_{l\ge0}\frac{(z/4)^l}{l!(N/2)_l},
      \qquad P(y,r)=\prod_i f(|h_i+y|^2+r).
$$
括号下标为上升阶乘。取 $y$ 为 $N$ 维中心高斯，单轴方差 $\lambda/n$。令 $R_j$ 独立于 $y$，$R_0=0$，$j\ge1$ 时 $R_j$ 为形状 $j$、率 $n/(2\lambda)$ 的 Gamma 变量。写 $A_j=\mathbb E P(y,R_j)$，则 $A_0$ 是真实配分，包括对角常数。

精确有
$$
    U_k(x)=\left(\frac{\delta}{\lambda}\right)^k
       \sum_{j=0}^k(-1)^{k-j}\binom kj\, A_j/A_0 .                   \tag{3}
$$

在配对展开中给所有点加同一个形式源 $z e$，$e$ 的平方为一，与所有 $h_i$ 正交，闭合颜色迹仍为 $N$。这是定义标记的缩写，不要求在 $\mathbb R^N$ 内有这样的实轴。新腿只能内部两两配对，故形式配分 $B(z)$ 满足
$$
      [z^{2k}]B(z)=\frac{A_0}{2^k k!}(n/\delta)^k U_k(x).
$$
加入对角常数仍合法。在一点把额外两腿自缩给颜色迹 $N$，接入原来 $2l$ 枚腿则对每份原配对有 $2l$ 种插法，和恰消掉点配对分母中多出的一项 $N+2l$。

计算 $B(z)$ 时，先把颜色迹换成整数 $d>N$，保持各点的分母 $N(N+2)\cdots$ 不动。单点的源生成级数仍为 $f$ 作用在形式向量平方上。边作用由同一个 $d$ 维高斯平移所有源并取期望产生，各坐标方差 $\lambda/n$。确实共同平移的二阶微分算子是全部顶点对源的内积微分之和，含对角线。把前 $N$ 个分量保留给 $h_i$，在其余 $d-N$ 维的平方半径 $r$ 上，热算子的发生元为
$$
       4r\partial_r^2+2(d-N)\partial_r
$$
而作用时间为 $\lambda/(2n)$。

每份固定总次数的系数都是 $d$ 的多项式。将恒等式取到 $d=N$，额外半径仍以 $r=z^2$ 起步，发生元成为 $4r\partial_r^2$。其热算子作用于 $e^{u r}$ 得
$$
        \exp\!\left(\frac{u z^2}{1-2\lambda u/n}\right),
$$
直接微分验证，或只看 $u$ 的各阶多项式系数。这正是先取 Poisson 均值 $n z^2/(2\lambda)$ 的编号 $j$，再取 $R_j$ 的矩母函数。故
$$
         B(z)=e^{-n z^2/(2\lambda)}
             \sum_{j\ge0}\frac{(n z^2/(2\lambda))^j}{j!}A_j .
$$
这里逐个 $z$ 系数即可。有限图配对展开绝对收敛，可把每个外源换成正的模、集中到同一实轴。另一侧对固定 $j$ 以 $f(s)\le e^{\sqrt s}$ 及高斯、Gamma 的尾部保证可积，按 $h,y$ 分量取模和 $\lambda$ 取正也一样。以上多项式恒等式因而可逐项求和。取系数即得 (3)。

## 原图的尺度

置 $\psi(s)=\log f(s)$。单点球面矩给
$$
        \psi(s)=\frac{s}{2N}-\frac{s^2}{4N^2(N+2)}+O(s^3),\qquad
                  \psi(s)<s/(2N)\quad (s>0).
$$
严格不等式直接比较指数级数。对于 $\lambda'=N-(1-a)\delta$，高斯平移给原图相应配分

$$
       \left(\frac n{2\pi\lambda'}\right)^{N/2}
       \int_{\mathbb R^N} e^{n(\psi(|y|^2)-|y|^2/(2\lambda'))}dy
          \sim\left(\frac{N}{(1-a)\delta}\right)^{N/2} .
$$
令 $y=u/\sqrt{n\delta}$，四次项在固定 $u$ 下趋零，二次项给可积支配。与 $a=0$ 取比即得 (1) 的矩母函数。半径平方的收敛和旋转对称给向量结论。

## 真实后验的两个最大值

记
$$
      \Phi(y,r)=\frac1n\sum_i\psi(|h_i+y|^2+r)
                                  -\frac{|y|^2+r}{2\lambda} .
$$
有 $\max_i |h_i|\to0$ 依概率成立。令 $H_i=h_i/\sqrt\delta$，则 $\sum_iH_i=0$，所有至六次的经验矩依概率收敛到 $\mathcal N(0,t I_N)$ 的对应矩。确实第一项是去均值的高斯，原自旋部分逐点至多为 $2t\sqrt\delta$。固定在这些收敛都成立的任意确定列上工作即可。

写 $y=\sqrt\delta\,u,\ r=\delta v,\ D=|u|^2+v$。由 Taylor 公式一致于 $u,v$ 紧区及 $0\le x\le a$，
$$
     \frac{\Phi(y,r)-\Phi(0,0)}{\delta^2}
          \longrightarrow
          \frac{ 2[2t-(N+2)(1-x)] D-D^2-4t|u|^2 }
                    {4N^2(N+2)} .                                  \tag{4}
$$

这里单点四次项扣掉原值后，除以 $\delta^2$ 平均得到 $D^2+2NtD+4t|u|^2$。当 $v=0$，(4) 的最大值是零。允许 $v\ge0$ 时，唯一最大点为 $u=0,\ v=2t-(N+2)(1-x)>0$，最大值为 $J(x)$。

说明积分只需上述紧区估计。设 $s=|y|^2+r$。在固定小的 $s$ 范围，$\psi(w)\le w/(2N)-c w^2$，且所有 $\max|h_i|$ 已足够小。用 $\sum_i h_i=0$ 和平方的 Jensen 不等式即得
$$
       \Phi(y,r)-\Phi(0,0)\le C\delta^2+C\delta s-c s^2 .
$$
故 $D$ 充分大时右侧至多 $-c s^2/2$。其余远离零的固定紧环上由 $\psi(s)<s/(2N)$ 给固定负上界，$s$ 充分大时由 $\psi(s)\le \sqrt s$ 得 $-c' s$ 上界。

$A_0$ 只在 $r=0$ 上积分，$A_j$ 在 $j\ge1$ 时除 $e^{n\Phi}$ 外的积分权正比于 $r^{j-1}dy\,dr$，归一因子都是 $n$ 的至多固定正负幂次。按 (4) 在最大点附近任意小的定标邻域下估，配以上述上界，由 $n\delta^2\gg\log n$ 得
$$
   \frac{\log A_0-n\Phi(0,0)}{n\delta^2}=o(1),\qquad
   \frac{\log A_j-n\Phi(0,0)}{n\delta^2}=J(x)+o(1)\quad(j\ge1).
$$

为排除 (3) 内的抵消，令 $\nu_1$ 为 $A_1$ 对应的归一积分律。对 $j\ge1$ 固定，
$$
     A_j/A_1=\frac{(n\delta/(2\lambda))^{j-1}}{(j-1)!}
                 \,\mathbb E_{\nu_1}(r/\delta)^{j-1}.
$$
由唯一最大点及相同的尾界，右端最后期望为 $[2t-(N+2)(1-x)]^{j-1}+o(1)$，一致于所取区间。因为 $n\delta\to\infty$，在 (3) 的有限和中第 $k$ 项支配所有较低项。代回即得 (2)。证明还给出
$$
           \frac{U_2(x)}{U_1(x)}
              \sim \frac{n\delta^2}{2N^2}\,[2t-(N+2)(1-x)] .
$$
与此相反，$U_2(x)/U_1(x)^2$ 的对数除以 $n\delta^2$ 趋于 $-J(x)$。

上述作用的总入边强趋于 $N$，单边强度为 $O(1/n)$。这说明只靠总入边强、最大外场及磁窗的有限高斯压力，不足以证明[所需比值下界](riccati.md#在后验图上只需任一正比例的下界)。
