# 任意有限分量的角流矩阵和光锥边缘

**研究推导，待复核。** 三维最近邻零场铁磁 $O(N)$，$N\ge2$，任取偶周期立方盒极限。用[虚频上界](mirror.md)的 $j_i,d_0$，对键中点位移 $z=x+(e_j-e_i)/2$ 写
$$
 K_{ij}(z)=d_0\mathbf1_{i=j,z=0}-\langle j_i(0)j_j(x)\rangle,\qquad
 Y_m(z)=\frac{e^{-m|z|}}{4\pi|z|},\qquad
 c(s)=\widehat K_{33}(s,0,0).
$$
则存在一份固定的有限正测度 $\sigma$ 于 $[0,1]$，总质量至多 $d_0$，对任意 $\epsilon>0$ 有
$$
 \boxed{\begin{aligned}
   \widehat K(k)&=c(|k|)\left(I-\frac{kk^{\mathsf T}}{|k|^2}\right)
                   +O_\epsilon(|k|^{2-\epsilon}),\qquad 0<|k|<1,\\
   K_{ij}(z)&=\int(\partial_i\partial_j-\delta_{ij}\Delta)
                         Y_m(z)\,d\sigma(m)
                   +O_\epsilon(|z|^{-5+\epsilon}),\qquad |z|\ge1 .
 \end{aligned}}                                                     \tag{1}
$$
在第一式取任意固定 $l$ 阶频率导数，误差多付 $|k|^{-l}$。在第二式取任意固定 $l$ 阶空间格差，误差多付 $|z|^{-l}$。容许 $\sigma(\{0\})=c(0+)>0$。此处不证明临界刚度消失。

这是对 [XY 角流公式](current.md) 的加强，去掉了其中自旋二点有严格反常幂、同缝非负性及 $N=2$ 的限制。关键是在复转角的高处分别处理横向极化与散度约束，得到不随虚角高度增长的上界。

## 两种标量在光锥附近

取第一坐标作时间，第二、三坐标的动量记为 $p,q$，谱能量为 $t$。记
$$
        a=4\sinh^2(t/2),\qquad y=2-2\cos p,\qquad w=2-2\cos q .
$$
在反射空间中写 $W=[j_1(0)],A=[j_2(0)],B=[j_3(0)]$。这些向量的联合谱记为平方范数测度，例如 $\|A\|^2$ 表示 $d\mu_A$，混合配对在共同控制测度下作。由[相位曲率的算子界](../../../ising-to-o-n/work/ward/density.md#任意固定分量数时的必要条件)，实角流的协方差作为算子至多为 $d_0 I$，因而每个向量的横动量谱对 Haar 测度绝对连续，原时间关联也无常数项。下文固定几乎处处的 $(p,q)$，在该条件谱中估计。

只写 $0<t\le t_0$ 的小能量部分。由实轴的时间零频上界及[面对角反射的虚频上界 (2)](mirror.md)，
$$
     \int\frac{\|A\|^2}{t}\le C,\qquad
     \int\frac{t\|B\|^2}{a-y}\le C .                              \tag{2}
$$
原时间正距离 $n\ge2$ 上，$D_3=K_{33}$ 的谱为 $-\|B\|^2$，$T=\sum_i K_{ii}$ 的谱为
$$
                  e^t\|W\|^2-\|A\|^2-\|B\|^2.
$$
这里频率乘子是 $e^{-nt}$，法向键的反射将起点挪一格并反号。由[时间一层的角流分部式 (2)](../../../ising-to-o-n/work/infrared/normal.md#转移空间上的恒等式)，
$$
         e^t\|W\|^2
              =\frac1a\|(1-e^{-\mathrm i p})A+(1-e^{-\mathrm i q})B\|^2.
$$
[格点谱锥](../erosion/cone.md)给 $a-y\ge c w$。展开平方，对交项用 Cauchy，得 $T,D_3$ 两种谱的全变差都至多
$$
                  C\left(\frac{a-y}{a}\|A\|^2+\|B\|^2\right).
$$
故任取其中之一的谱 $d\nu$ 都有
$$
                  \int_{0<t\le t_0}\frac{t}{a-y}\,|d\nu|\le C.      \tag{3}
$$
当 $a=y$ 时，第一项的系数为零，第二项没有质量，故该处按零贡献解释。对迹必须在同一谱点上先把两种分量相减，逐分量取绝对值会失去这个权。

## 高处复转角

如[标量格点旋转](rotation.md)，在第一、二坐标的平面半径 $r$ 上用角 $x+\mathrm i b$，不动第三坐标整数。令 $s=|b|$。在 $|x|\le\pi/4,\ s\le u,\ t\le\kappa e^{-u}$ 上，指数的实部至多
$$
      -c r\left(t e^{-s}+e^s\frac{a-y}{t}\right).                 \tag{4}
$$
确实 $|p|\le t+C t^3$，从 $t-|p|\ge c(a-y)/t-C t^3$ 即得，取 $\kappa$ 小使 $e^s t^3$ 可吸收。$s\le1$ 时只用 $(a-y)/t\le C t$ 即可。

把 (4) 的一部分与 (3) 配合，代价为 $C e^{-s}/r$，来自 $\sup_{v\ge0}v e^{-cr e^s v}$。余下部分用 $t\gtrsim |p|$ 和 $t e^{-s}+e^s(a-y)/t\gtrsim |q|$。在横动量作积分后得到截断角函数
$$
      |F_u(x+\mathrm i b)|
      \ \lesssim\ \frac{e^{-s}}r
                  \int_{[-\pi,\pi]^2}
                        e^{-c r(e^{-s}|p|+|q|)}\,dp\,dq
      \ \lesssim\ r^{-3}.                                          \tag{5}
$$
在 $|x|\le\pi/2$ 仍有一致常数界，差别截断的估计同[标量式 (6)](rotation.md#两个法向的解析表示)。大能量端用未吸收进测度的 $e^{-(n-1)t}$ 处理法向键，故实轴插值的尾界仍指数小。两种标量都在所转平面内有四重对称。

由[随高度移动谱截断](rotation.md#随高度移动谱截断)及其后的 Fourier 展开，角误差至多
$$
            C r^{-3}e^{-4Y}+O_l(r^{-l})
            \lesssim r^{-5}(\log r)^9,\qquad
       Y\ge\tfrac12\log r-\tfrac94\log\log r .
$$
这里可按任意固定 $l$ 取尾。对迹及对角元分别作[小平面半径的插值](tensor.md#平面半径很小时)，得到对光滑低频插值的旋转误差 $O_\epsilon((1+|z|)^{-5+\epsilon})$。该处的 Chebyshev 放大可小于任意正幂。

## 由标量回到矩阵

复用[标量恢复与零散度](tensor.md#频率球面上的标量恢复)，说明无需预设绝对可和。$T^\circ,D_i^\circ$ 本身可作为缓增分布。旋转差已经可积，且在任一原点球上的积分恒零，所以全空间积分零。用偶性及 $1-\cos(k\cdot z)\lesssim\min(1,|k|^2|z|^2)$，频率旋转差为 $O_\epsilon(|k|^{2-\epsilon})$，这里可取 $0<\epsilon<1$。由谱密度在非零处光滑，这是非零处的逐点结论。取迹球面上的常数和各对角元绕自身轴的常数，由原文的倍增论证得主对角，梯度零模 $v_i=2\sin(k_i/2)$ 再给非对角。

所用粗导数界 $\|\partial^l\widehat K(k)\|\le C_l |k|^{-l}$，零阶直接由算子界。正阶也可直接从联合谱读出。用 (2) 的第一项对两个切向分量，并以时间一层恒等式控制法向。在任意大距离 $R$ 取绝对值最大坐标为时间，每个 $l$ 阶差分在小能量上多付 $C_l t^l$。取 $\sup_{t\gtrsim |(p,q)|} t^{l+1}e^{-cRt}$ 再在两维动量积分得 $O_l(R^{-3-l})$。混合项用同一谱上的 Cauchy 或两端反射，平移一格不改估计。大能量尾仍指数小。对乘了 $|z|^l$ 量级单项式的核作二进壳层求和，外壳分部任意多次，即得 $l\ge1$ 的粗导数界。实插值及除去小坐标可取任意小幂损失，故第一式连同各阶导数成立。

## 固定质量与实空间

对 $q\ne0$，取 $\widehat K_{33}(s,0,q)$，由[实角切片](mirror.md#实角切片)及 $\widehat K_{33}(0,0,q)=0$，
$$
        \widehat K_{33}(s,0,q)
          =\int\frac{2-2\cos s}{2-2\cos s+m^2}\,d\lambda_q(m),
          \qquad \lambda_q([0,\infty))\le d_0 .
$$
确切地，对切向向量 $B$ 在横动量 $(0,q)$ 的谱，取 $m^2=a(t)$，权为 $2\sinh t/a(t)$，$t=\infty$ 的部分舍去。送 $q\to0$，在紧化质量轴上取一列弱极限 $\lambda$。非零频率连续，故 $s\ne0\bmod 2\pi$ 时左端趋向 $c(s)$。取 $\sigma=\lambda|_{[0,1]}$，即得 $c(0+)=\sigma(\{0\})$，其余质量在低频贡献 $O(s^2)$。按[逆变换](current.md#逆变换)将 $2-2\cos s$ 改为 $s^2$ 并分二进频率壳层，便得 (1) 的第二式与差分版。

特别地，在[全尺度法向下界](../../../ising-to-o-n/work/ward/peak.md)指定的 $\beta_*$ 临界态中，记
$$
       B_0(r)=\frac{1}{2\pi r^3}\int(1+mr)e^{-mr}\,d\sigma(m),\qquad
       C_0(r)=\frac{1}{4\pi r^3}\int(1+mr+m^2r^2)e^{-mr}\,d\sigma(m).
$$
则 $B_0(r)\gtrsim_\delta r^{-4-\delta}$ 对每个 $\delta>0$ 成立，$C_0\ge B_0/2$。在各自的中点位移 $z$ 上，(1) 的主项为
$$
             B_0(|z|)\,\omega_i\omega_j
                  -C_0(|z|)(\delta_{ij}-\omega_i\omega_j),
                    \qquad \omega=z/|z|.
$$
故按矩阵整体的法向尺度 $B_0$ 计，每个方向的相对误差至多 $O_\epsilon(|z|^{-1+\epsilon})$。固定共同的**起点**位移时，九个中点相差有界，仍有同一精度。事实上 $B_0$ 的下界使积分中 $mr>C\log r$ 的尾可忽略，其余主项的一阶导数至多 $O(r^{-1}\log^3 r)B_0(r)$。对于 $\beta_c$ 与 $\beta_*$ 未识别的情形，不能据此把该下界自动移到其它温度。这里也没有得到 $r^4 B_0(r)$ 有界。
