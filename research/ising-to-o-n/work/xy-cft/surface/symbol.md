# 光锥边缘的局部张量及任意多次测量

**条件定理，研究推导待复核。** 取[半波极限](half-wave.md)的真自由 XY 磁子列、柱曲率界和空间频带。可以在真格点的每个时间零小矩形内用局部三分量的有界函数构造对称张量。以下给它在光锥边缘的首项，任意有限次测量、时刻和顺序可用同一构造。极限包含全部物理能带输出，算子范数对输入的相位和空间范围一致。这里先送格距，之后只测 $E-|p|$ 保持固定轮廓、$|p|$ 趋于无穷的态。没有对固定能量的磁词给出点场。

## 局部读数与目标

记 $D_0=-i\nabla$，$V(k)=(|k|,k)$，$k\ne0$。令 $\chi$ 支在正半轴的固定紧区间 $[a,b]$ 内，$\chi$ 光滑。用[单磁腿嵌入 (1)](half-wave.md#频带)的 $W_\beta$，残余能量轮廓 $\beta$ 满足
$$
                  \int_0^\infty(1+l)^2|\beta(l)|^2l^{-\gamma}dl
                              <\infty,\qquad\gamma=3/2-h .
$$
$j$ 为磁空间嵌入，$\tau\downarrow0$，输入为 $j W_\beta\chi(\tau|D_0|)$。

取原点为心的开矩形 $D_r=(-r,r)^2$，以 $D_{r-\delta}\Subset D_{r+\delta}$ 作[格点三分量](../energy/constant.md)的内外矩形，取内份 $A=(A^0,A^1,A^2)$，保留[半波极限](half-wave.md)中的动量号。三个分量都支在 $D_{r+\delta}$。取实 $\varphi,\rho\in C_c^\infty(\mathbb R)$，满足
$$
       \varphi(t)=t\ \ (|t|\le2b),\qquad
       \rho(t)\ge0,\quad \rho(t)=1/t\ \ (a/2\le t\le2b).
$$
令 $X_\mu=\varphi(\tau A^\mu)$，$Y=\rho(\tau A^0)$，取
$$
             Z_{\mu\nu}=\tfrac12(X_\mu Y X_\nu+X_\nu Y X_\mu).
                                                                    \tag{1}
$$
真格点上它是自伴矩阵表，对每个实向量 $v$，
$v^\mu v^\nu Z_{\mu\nu}\ge0$。全空间范数只依赖两个截止函数。支撑在原矩形，不需要用全局能量取逆。

记 $\widehat Z$ 为 (1) 在全部物理能带极限中的作用。把它平移到 $y$ 并作实时间 $T$ 的 Heisenberg 演化，记为 $\widehat Z(T,y)$。对 $f\in C_c^\infty(\mathbb R^{1+2})$ 取
$$
       \mathcal Z_{\mu\nu}(f)=\frac1{|D_r|}
                        \int f(T,y)\,\widehat Z_{\mu\nu}(T,y)\,dT\,d^2y .
$$
下文依次取 $\tau\downarrow0,\ \delta\downarrow0,\ r\downarrow0$，用 $\limsup_*$ 表该顺序的上极限。对任意固定 $m$，
$$
 \boxed{\quad
    \limsup_* \left\|\prod_{i=1}^m\mathcal Z_{\mu_i\nu_i}(f_i)
                               jW_\beta\chi(\tau|D_0|)
        -jW_\beta\,\mathrm{Op}_\tau
                    \left(\chi(|k|)\prod_{i=1}^m z_{\mu_i\nu_i}(f_i)\right)
              \right\|=0 ,
       \quad}                                                       \tag{2}
$$
其中
$$
    z_{\mu\nu}(f)(x,k)=
       \frac{V_\mu(k)V_\nu(k)}{|k|}
                    \int f(T,x+T k/|k|)\,dT .
                                                                    \tag{3}
$$
$\mathrm{Op}_\tau$ 按 $x$ 的 Fourier 反演定义，$e^{iq\cdot x}a(q,k)$ 对应 $e^{iq\cdot x}a(q,\tau D_0)$，即先作用 Fourier 乘子。次序可任意，因为首项相乘在通常标量意义下进行。$\beta$ 在任意固定紧集中变化也成立。

由 (3)，在 (2) 的意义下有
$$
     z_{00}=z_{11}+z_{22},\qquad
     z_{0\nu}(\partial_T f)+\sum_{i=1}^2 z_{i\nu}(\partial_i f)=0.
$$
后一式沿每条光线是紧支测试的全导数积分。也可只对空间积分，在各自固定时刻取有限个读数，此时 (3) 略去时间积分。因而这些守恒关系允许张量的其它测试同时存在，不需分离其支撑。

## 外部输入可遍及全平面

先把[半波 (2)](half-wave.md#频带)的外侧乘子 $\psi$ 扩为在无穷远处恒为常数、在 $\overline W$ 的固定邻域恒零的光滑函数。仍用该文 (7) 的半波测试 $g_\tau$，先取输入 $v$ 为 Schwartz 函数。由[有号单侧界 (5)、(6)](signed.md#连续谱权)，
$$
          \int D_1(g_\tau(t,\cdot))^{1/2}\,dt
                      \le C \tau^{1-h-\gamma/2}\|v\|_2 .
$$
这里正半轴上的轮廓先取任意小时间窗的 Fourier 变换，$C$ 允许依赖时间窗。删除 $W$ 的小邻域只改动上述量和真空能量图范数任意幂小。事实上被删区域有界，核中的空间变量 $y'$ 虽可无界，在此仍有相位梯度下界 $c(1+|y'|)/\tau$。对 $y'$ 用二次 Cauchy 即可。

实际外侧读数可先在远处再截成紧支。对于每个固定 $\tau$ 和 Schwartz 输入，做此截断再放开时在 Schwartz 拓扑收敛。使用[半波乘法 (5)](half-wave.md#与另一侧真空向量相乘)，在另一侧真空上以有号单侧界 (6) 控制，得到的代价乘上 $\tau$ 后趋零。不再有空间盒直径的因子。这样恢复半波 (8) 的趋零，其余论证相同，常数对单位输入一致。最后由稠密性得全空间版本。

## 真实的有界函数

先说明每个 $\widehat A^\mu$ 在全部物理能带的极限空间 $\mathcal R$ 上的自伴性。仍记 $\widehat H$ 为此空间的总能量。由[能带间界 (4)](../energy/constant.md#结论)，在固定 $r,\delta$ 下，对任一固定 $j$，
$$
         \|{\rm ad}_{\widehat H}^{\,j}(\widehat A^\mu)u\|
                                \le C_j\|(1+\widehat H)u\| .
$$
确实在单位带对上，交换子只多付带差加二的固定次幂，按两种行和相加即得。故在 $\operatorname{Dom}\widehat H$ 上的对称算子本质自伴。具体地以 $R_\lambda=(1+\lambda(1+\widehat H))^{-1}$，则
$[\widehat A^\mu,R_\lambda]=\lambda R_\lambda[\widehat H,\widehat A^\mu]R_\lambda$
一致有界且强趋零。先对有限带检验，再按图范数延拓。在伴随域上乘 $R_\lambda$，所得向量在原定义域中且算子值趋于伴随作用，见[预解式论证](../energy/flow.md#平滑与自伴性)。

在有限物理带的核心向量 $u$ 上，格点作用的整个超积输出等于 $\widehat A^\mu u$。给定非实 $z$，在 $(\widehat A^\mu-z)u$ 上作用格点预解式的超积，结果就是 $u$。这些输入在 $\mathcal R$ 中稠密，且预解式一致有界，所以预解式完整保留 $\mathcal R$，作用为极限预解式。由连续函数演算，对每个固定 $\tau$，$\widehat Z$ 正是用 $\widehat A^\mu$ 的函数按 (1) 作乘积。其空间平移可由最近整步的格点平移实现，紧参数下的积分也可先在有限向量上用求积。任意固定次序的格点乘积有相同的输出解释。

## 内外两式和空间积分

写 $J=jW_\beta$，取光滑乘子 $m(k)$，紧支于 $a/2<|k|<2b$。先在内侧有余量的空间乘子 $\psi$ 上，由[半波估计 (2)](half-wave.md#频带)，
$$
         (\tau\widehat A^\mu J-J V_\mu(\tau D_0))m(\tau D_0)\psi
                               =o_{\rm op}(1).                     \tag{4}
$$
该证明只须 $m$ 光滑紧支并远离零，径向性没有作用。估计在这样的 $m$ 的任意同支撑光滑紧集中一致，可用能量图范数界和有限网取得。在外侧则将 $V_\mu$ 换成零。对固定 $\varphi_0\in C_c^\infty(\mathbb R)$，有
$$
   \varphi_0(\tau\widehat A^\mu)Jm(\tau D_0)\psi
       = J(\varphi_0(V_\mu)m)(\tau D_0)\psi+o_{\rm op}(1).
$$
事实上先用 $e^{is\tau\widehat A^\mu}$，对 $s$ 紧集用 Duhamel 公式，(4) 中的乘子多带 $e^{it V_\mu}$，再按 $\widehat\varphi_0$ 积分。外侧右端保留 $\varphi_0(0)$。逐次用于 (1)，在内侧右端的总因子为
$$
                    M_{\mu\nu}(k)=V_\mu(k)V_\nu(k)/|k| ,
$$
在外侧为零。实际分量间不必交换。

暂固定 $T=0$。取 $0\le\psi_-,\psi_+\le1$，$\psi_-$ 支在 $D_{r-\delta}$，在 $D_{r-2\delta}$ 恒一。$\psi_+$ 支在 $\overline D_{r+\delta}^c$，在 $D_{r+2\delta}^c$ 恒一。以余项 $\psi_0=1-\psi_- -\psi_+$ 补成单位。对任意 $y$，各式可将 $\widehat Z$ 和所有 $\psi$ 一同空间平移，误差一致，因为 $J$ 交织空间平移。

在 $\widehat Z(0,y)Jm(\tau D_0)$ 的输入端插三项分割，逐项乘 $f(0,y)$ 再积分。余项对任意单位向量 $v$ 的代价至多
$$
       C \int |f(0,y)|\,\|\psi_0(\cdot-y)v\|_2\,d^2y
               \le C\|f(0,\cdot)\|_2\|\psi_0\|_2 .
$$
先固定 $r$，再送 $\delta\downarrow0$，即使除以 $|D_r|$ 这一项仍趋零。内侧的 $\psi_-$ 乘子可在 $\tau\to0$ 时换到 Fourier 乘子之前，误差 $O_{r,\delta}(\tau)$，见[半波估计末节](half-wave.md#任意固定时间的传递)。所以在先送 $\tau$、再送 $\delta$ 的算子范数意义下有
$$
   \frac1{|D_r|}\int f(0,y)\widehat Z_{\mu\nu}(0,y)\,d^2y
                      \ Jm(\tau D_0)
          =J f_r(0,x)(M_{\mu\nu}m)(\tau D_0)+o_{\rm op}(1),
      \qquad
          f_r(T,\cdot)=f(T,\cdot)*\frac{\mathbf1_{D_r}}{|D_r|}.       \tag{5}
$$

## 固定实时间与乘积

按半波演化式，时间 $T$ 的左端只需将空间乘子换为
$$
                 e^{iT|D_0|} f_r(T,x)e^{-iT|D_0|}.
$$
对紧 $T$ 一致，因为中途所用的剩余能量轮廓 $e^{-iTl}\beta(l)$ 构成紧集。对单频 $e^{iq\cdot x}$，换序因子为 $e^{iT(|p+q|-|p|)}$。在 $|p|\ge a/(2\tau)$ 上，
$$
       \big|\, |p+q|-|p|-\widehat p\cdot q\,\big|\le C_a \tau |q|^2,
                                     \qquad \widehat p=p/|p|.
$$
对 $\widehat f_r(T,q)$ 积分，得 (3) 中 $f$ 换成 $f_r$ 的首项，先保留 $m$。直接取 $m(k)=\chi(|k|)$ 给出单次结论，再令 $r\downarrow0$。这里算子范数受符号的空间 Fourier 系数关于 $q$ 的绝对积分控制，在紧 $k$ 带上先对 $k$ 取上确界。

为说明多次情形，取略放宽但仍在 $a/2<|k|<2b$ 内的光滑截止，恒一于原支撑的邻域。每做完一步首项，输出在该截止之外有任意幂小的范数。事实上从原支撑移出至少要求 $|q|\ge c/\tau$，而 $f_r$ 有任意阶一致 Fourier 衰减。又对两个光滑符号的乘积，按空间 Fourier 形式移动一个乘子时，系数的 $k$ 变量只变 $\tau q$，故用一阶 $k$ 导数和一阶 $q$ 矩取得 $O(\tau)$ 的误差。于是两个符号的量子化乘积可用其逐点积的量子化代替。所有符号均可在频带外预先光滑截止。

由此按从右到左的顺序使用单次结论，每次只在新出现的 $J$ 后面补上述频率截止，已经出现的空间算子放在右边作为有界输入。固定 $r$ 时，左边未动的每个实际积分范数至多 $C\|f_i\|_1/|D_r|$，可在送 $\tau,\delta$ 时保持不动。最后送 $r\downarrow0$，只剩光滑符号 $f_{i,r}\to f_i$ 的通常收敛，即证 (2)。

由于 $\varphi(0)=0$，这批读数的首项针对上升能带。在任意固定物理能量输入上先送 $\tau\to0$，每个 (1) 的作用反而趋零。故 (2) 中的无迹和守恒是该能带上的传播结论，未识别[四磁腿系数](../stress/diagonal.md) $B$。
