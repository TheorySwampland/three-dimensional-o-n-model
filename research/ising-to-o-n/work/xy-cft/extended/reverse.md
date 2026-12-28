# 真实小速度给非磁三次正底的反向半阶

**原格研究推导，待复核。** 三维临界自由 XY，沿用[驻定端作参照的真实高度](wind.md)。以 $P$ 表全格真角，$Q$ 表磁聚点。$d\downarrow0,\ L=\log(\mathrm e/d)$，实际字母在所需固定倍 $L$ 的窗口对同一份实驻定律有 $d_{\rho,a}\le d^{1-o(1)}$，$\rho>1$。基点和实际余量如该文，$m_I(t)/L\to\infty$。以下 $a(t)$ 表[真实速度上盖](stress.md)，与距离中半宽权 $a$ 不同。

## 结论

对任何一条底能 $D=3$ 的非磁轨道，任意固定 $0<\epsilon<\rho/2$，可取一份有限磁点环带及[两向真实坐标](ray.md)，使
$$
 \boxed{\quad
      |r_O^-(t)|\le C_\epsilon
        \left(d^{\rho/2-\epsilon}+d^{-\epsilon}a(t)\right).
       \quad}                                                       \tag{1}
$$
可以先指定[单步近似](orbit.md#结论)的任意小固定精度，可保留[正向半阶](../activation/forward.md#要取的坐标)、[全纯读取](scalar.md#结论)及[正斜率](slope.md#结论)。特别在[实际反例列](../activation/velocity.md#先选反例列)上，按该处[速度估计 (2)](../activation/velocity.md#真实速度)，给定任意 $\epsilon,\delta>0$ 有
$$
 \boxed{\begin{aligned}
        |r_O^-(t)|&\le C_\epsilon d^{\rho/2-\epsilon},\\
        \big|W_O(t)^*G\big|
             &\le \delta\,m_{e^t}^*(G)
                          +C_{\epsilon,\delta}d^{\rho/2-\epsilon}
                                                       \|G\|_\infty .
 \end{aligned}}                                                     \tag{2}
$$
$G$ 是任意有界实壁函数。若先取任意包围外部，再用其在该壁的条件预测，所有量亦可直接用于该预测。第二行的 $W_O$ 取整条轨道，不只取对称和。任意有限多条轨道可以共用这个窗口。参数 $\nu$ 先按所需固定精度和实际表取够小。式 (1) 同样适用于底能 $D<3$，见末节。这里未把中心真实三次层当作恰有共形变换律。

## 在短后缀上测正底

先取
$$
       0<x<\frac{\epsilon}{100(25+D)},\qquad
       (A-D-2)x>2\rho .
$$
按[两份单步 (1)、(3)](clasp.md)作选择，取 $\eta=\epsilon/8$，$S=T^k,\ K=ST,\ b_*=\log K$。在同一次选择中保留[正向一步](../activation/forward.md#改进同一个正转移)及原来要求的单步精度。令
$$
  n=\left\lceil x L/\log K\right\rceil,\qquad t_j=t-j b_*,
  \qquad G_0=1,\qquad G_{j+1}=A_{t_{j+1}}^*G_j.
$$
$G_j$ 在 $e^{t_j}$ 的壁上，逐值非负，$\|G_j\|_\infty\le K^{Dj}$。我们只需对 $n\le j<2n$ 上盖
$$
                      c_j=P(w_{t_j}G_j).
$$
记 $U=K^j$。由真分隔，各磁点在小壁预测的写法给
$$
        c_j=U^D P\left[ W_D(t_j)e_O
                   \prod_{i=0}^{j-1} F_i(0)\right] ,
$$
其中[移动网格 (3)](turn.md#一份有限网格)用本次 $R=e^{t_j}$ 作单位。中心始终在同一格点。$D=3$ 的实对称轨道和满足该文 (1)。用[共同移动 (6)](turn.md#共同移动的误差只损固定幂)，得
$$
 |c_j|\le U^D\left(
        \left|P\!\left[W_D(t_j)e_O\prod_{i=0}^{j-1} F_i(1)\right]\right|
                      +C_F U^{20}a(t_j)+C_F e^{-c m_I(t_j)}\right).
                                                                    \tag{3}
$$
原来包围内端的各环已在一个小球中，中心插入在该小球以外。

从最小的新环 $i=j-1$ 开始，给内端初值一，逆序使用[移动后的高幂 (3)](clasp.md#变换后的正向一步)。每份真实预测的上确界至多一。于是在新中心的末壁半宽 $R/J_0$，整个乘积的 $m$ 至多
$$
                    K^{-Aj}+C_F d^{\rho/2-\eta}.
$$
取原中心的 $R/J_0$ 壁，和上述末壁同时切出四倍盒即可配 $W_D(t_j)e_O$，其自身费用有固定上界。格点取整不改这两个严格余量。代入 (3)，用 $a(t_j)\le U^\nu a(t)$ 及深度余量，得到
$$
       |c_j|\le C_F \left(
             U^{D-A}+ U^D d^{\rho/2-\eta}
                   + U^{D+21}a(t) + e^{-c' m_I(t)}\right)
                           \qquad(n\le j<2n).                      \tag{4}
$$
这里只有一枚真中心点，未将任意给定的外测 $G$ 送过共形路径。

## 转置估计与真正长段的归一化

写 $g_j=m_{e^{t_j}}^*(G_j)$。用[对偶一步 (1)](clasp.md#对偶一步)，有
$$
          g_n\le C K^{Dn},\qquad
          g_{j+1}\le K^{-A}g_j+C |c_j|
                                    \quad(n\le j<2n).
$$
初值只用 $u\ge c>0$。代入 (4)，
$$
      g_{2n}\le C_F\left(
       K^{(D-A)n}+ K^{2Dn}d^{\rho/2-\eta}
           +K^{2(D+21)n}a(t)+e^{-c' m_I(t)}\right).               \tag{5}
$$
现在才使用反向真空坐标的总长度 $N=\lfloor c_0 m_I(t)\rfloor\gg 2n$。以 $B_{v,u}$ 表 $u$ 到 $v$ 的正转移乘积，$a_{v,u}=l_v^e B_{v,u}w_u$ 与速度无关。设
$$
          V=\frac{B_{t_{2n},t_N}w_{t_N}}{a_{t_{2n},t_N}} .
$$
按[一维乘积 (4)–(5)](ray.md#一维主项的两向乘积)，$m_{e^{t_{2n}}}(V)\le C$，且 $a_{t,t_N}/a_{t_{2n},t_N}\ge 2^{-2n}$。该比就是同一条归一化链最后 $2n$ 个单步分母之积。因此
$$
       |r_O^-(t)|=
           \frac{|P(VG_{2n})|}{a_{t,t_N}/a_{t_{2n},t_N}}
                 \le C K^{2n}g_{2n}.
$$
$K^n\le C_K d^{-x}$，故 (5) 及选参给 (1)。这里始终保留了更早的完整内端，没有用一根近似列替换长段并付 $\kappa^n$。这使得 $x$ 可在任何单环精度以前先取，$A$ 随后任意提高。用 (1) 和速度估计时各先将 $\epsilon$ 减为所求值的四分之一，再用[整轨道的有界外测 (2)](ray.md#两个实际坐标)，即得 (2)。

## 三以下的底能

若 $D<3$，由[非磁底严格高于二](../pairball/charge.md#结论)有 $2<D<3$。按[层间定位 (1)](rotation.md#结论)，$K_u W_D(t)e_O$ 在 $O_m(a)$ 之外只可能落在能量 $D-1<2$ 的内部不变矢量上。此层没有这样的矢量。确实内部不变的非真空标量能量严格大于一，旋转非平凡的初级能量至少二，见[三以下各层](terminal.md#三次标量行不计中心的有界位移)。真空无非零导数。于是中心条件 (1) 仍成立，证明原样给出上盖。任意有更低正底的非磁三次激发，可再按[同轨道的有界磁词逼近](both.md#从外部向内)用 (2) 第二行。只在指定的实际窗口使用全部这些结论。
