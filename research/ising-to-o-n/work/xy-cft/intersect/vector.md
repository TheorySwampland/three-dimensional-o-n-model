# 不等长热隙下的有限周期向量谱界

**研究推导，待复核。** 三维最近邻 XY 的 $\beta_\chi$。采用[周期低频位移](../modular/periodic.md)及其[整层量子版本](../modular/quantum.md#位移谱界与八个独立变量)。把[全格的第三轴快度](../modular/vector.md)用到一张正交周期板上。热隙一长一短，较长一侧容纳一张任意大但固定的复快度盘。以下只估计局部插入产生的正谱质量，没有断言有限周期每一本征向量的动量锥。

## 记号和结论

以 $x$ 为法向，$y,t$ 的周期均为 $n=Kd$，$d$ 趋于无穷，$K$ 为可取充分大的固定整数。必要时 $d$ 在固定整除列上取值。记正转移除以顶特征值为 $e^{-H}$。按两根切向平移同时对角化，本征值记为 $E_i,p_{i,y},p_{i,t}$。令
$$
         q_{ij}=(q^y_{ij},q^t_{ij})
                  =(p_i-p_j)\bmod 2\pi
$$
各取主支。以 $B$ 记宽 $2a$ 的 $x$ 板，除去相应的空转移范数。板中央有一枚整数层 $t$ 法向的任意量子收缩，支撑在中心 $x,y$ 两轴半径 $\epsilon d$ 的小盒内。也可取经典收缩。中心的有界格步误差可以吸收到支撑余量中。

给定 $0<c<1$ 及 $0<u_0<u_1<\infty$。可指定 $K$ 的下界，$K$ 固定后选 $\epsilon>0$ 充分小及 $a/d$ 充分小但固定，保留至少 $\epsilon d$ 的板内余量。则有 $b>0$，在 $u_0d\le U\le u_1d$ 上一致地，
$$
 \boxed{\quad
 \sum_{E_i,E_j\le b,\ |q_{ij}|_\infty\le b}
     e^{-(U-2a)E_i-(n-U-2a)E_j+c U |q_{ij}|_2}
                           |B_{ij}|^2\le e^{o(d)} .
 \quad}                                                              \tag{1}
$$
不含动量权时所删各项之和至多 $e^{-c'd}$，$c'>0$ 可随上面全部固定参数改变。这里两侧之和固定为 $n$，实际使用时第二侧可以额外加长。

## 保留第三轴的两点式

先取 $0<\zeta_0<1/10$，在任一预定正紧段 $l\le u\le L$ 上，只要 $K$ 足够大，即可对两根切向轴分别用
$$
 \sum_{\mathcal I}
   e^{-(ud-2a)(E_i+E_j)+(1-\zeta_0)ud |q^\nu_{ij}|}
                 |B_{ij}|^2\le e^{o(d)},\qquad \nu=y,t .             \tag{2}
$$
$\mathcal I$ 是两个能量和两个动量差均不超过小常数的指标。确实，对板用辅助法向周期 $2h$，其中 $h=n/(2k)$，$k$ 为固定正整数。$K$ 足够大时，有限个这样的 $h$ 可以从下方逼近 $ud$ 到任意预定相对精度。按所需的每个整数 $k$ 及[周期板核 (1)](../modular/periodic.md#周期及目标)的整除要求取共同的 $d$。该结果用稍好斜率即得 (2)。当切向轴取 $y$，原有量子插入法向 $t$ 垂直于所用的 $x,y$ 平面。此时每一张斜板及其反射中该法向都不变，沿 $t$ 还原即为同向收缩，故[周期量子板的证明](../modular/quantum.md#一枚记录的斜板)更直接。取同一小能带时，不带正动量权的丢弃项之和为 $O(e^{-c'd})$。这是原有 Hilbert–Schmidt 误差在实位移零处的平方，再对两根轴取并。缩小截止时，新舍弃部分有一处高能量或由 (2) 吸收。对板的反射、取共轭及格轴置换同样成立。

令 $0\le k_0\le\pi$ 暂为第三轴阈值。在三轴同为周期 $n$ 的环面取两枚局部插入，分别为该板中的收缩和它沿 $x$ 的反射共轭。第二枚离第一枚的位移用 $d(z,w)$ 表示 $x,y$ 分量，$t$ 方向用沿实际周期平移的 Fourier 投影保留 $|q^t|\ge k_0$。取实格点后，按 $x$ 法向的正转移读，有截断表达
$$
 F_x(z,w)=
 \frac1{\operatorname{Tr}e^{-nH}}
 \sum_{\mathcal I,\ |q^t_{ij}|\ge k_0}
    e^{-(dz-2a)E_i-(n-dz-2a)E_j+i d w q^y_{ij}}
                             |B_{ij}|^2 .                            \tag{3}
$$
若平移方向选择相反，仅须同时改动 $q$ 的符号。在 $y,-x,-y$ 三个正交法向上用同一对实际插入写相应表达，矩阵元乘积一般改成两份板核的乘积，绝对值可用两次 (2) 和 Cauchy 控制。跨 $x$ 或 $y$ 缝用实际周期，所取正实部小于周期，所以可固定提升。

在各自复管
$$
   (1-\zeta_0)\operatorname{Re}z>|\operatorname{Im}w|,\qquad
                  l<\operatorname{Re}z<L<K/2
$$
中有 $e^{o(d)}$ 界，其余三个方向以相应旋转后的坐标写。每个固定实格点的原读数与相应表达相差指数小，对 $k_0$ 一致。这里第三坐标条件可在**两种板方向上同时保留**，因为固定 $x,y$ 的实格点位移后，同一对插入沿 $t$ 的全部 $n$ 个位移都是同一组读数。故 $t$ 的离散 Fourier 投影在不同读法中完全相同。也可先在每个方向用原始谱和读取该投影，再以 (2) 限能量及其余动量。相邻管交叠时，在所需紧内区由[实格点插值和三圆传递](../modular/tilt.md#交域估计)得相差 $O(e^{-c'd})$，因为交集凸且含实开盒。

## 有限复快度盘

任取大常数 $A_0$、小常数 $\varepsilon>0$。固定 $v$ 在一个正紧段中，取
$$
                    z=v\cosh\xi,\qquad w=-i v\sinh\xi .
$$
以下 $v$ 的范围只须包含 $u/\cosh A$，$u_0\le u\le u_1$，$|A|\le A_0$。在 $|\xi|\le D+1$ 上，$D>A_0+2$ 为待取的大常数。把法向转过 $j\pi/2$ 后，若 $\xi=s+i\theta$，相应法向实部及切向虚部为
$$
 v\cosh s\cos(\theta-j\pi/2),\qquad
                -v\sinh s\cos(\theta-j\pi/2).
$$
只在余弦大于 $1/2$ 的开区用相应法向。四个开区覆盖全盘。故可先选 $l,L$ 使所有用到的法向实部都留有严格余量，再取 $\zeta_0$ 小到 $\tanh(D+1)<1-\zeta_0$，最后选 $K$ 及几何。所有交叠处的余量在所用的紧集上一致有效。

用[复快度盘的拼接](../modular/vector.md#复快度的任意大固定圆盘)，将四个表达按光滑单位分解相加，用 Cauchy–Green 校正指数小的 $\bar\partial$，得到 $|\xi|\le D$ 上全纯的 $G$，模至多 $e^{o(d)}$。在实快度轴 $[-A_0,A_0]$ 和原点小邻域，与 (3) 相差 $O(e^{-c'd})$，对 $v,k_0$ 一致。

在 $|\xi|\le s_0$ 上取 $s_0>0$ 足够小，仅依赖 $\varepsilon$，使
$$
            |\operatorname{Im}w|+(1-\varepsilon)v
                           \le (1-\zeta_0)\operatorname{Re}z .
$$
后续总取 $\zeta_0<\varepsilon/4$。由 (2) 的两式在同一 $u=\operatorname{Re}z$ 下作 Hölder，即得
$$
          |F_x(z,w)|\le \exp\{-(1-\varepsilon)v d k_0+o(d)\}.
$$
只在 $k_0\le k_*$ 上用这一式，$k_*>0$ 选得足够小，使校正的指数误差也能保留，故同一上界适用于 $G$。先取 $D$ 足够大使 $\log(D/A_0)/\log(D/s_0)>1-\varepsilon$，再选所有管和截止参数。由三圆定理，回到 $|A|\le A_0$ 上的 (3) 有
$$
 \sum_{\mathcal I,\ |q^t_{ij}|\ge k_0}
 e^{-(U-2a)E_i-(n-U-2a)E_j+ U(\tanh A) q^y_{ij}}
                              |B_{ij}|^2
          \le \exp\{-(1-2\varepsilon)U(\operatorname{sech} A)k_0+o(d)\},
 \qquad U=vd\cosh A .                                                \tag{4}
$$
这里各项在实快度上非负，消去了时间周期迹的次指数因子。

在 $[0,k_*]$ 上对 (4) 作指数层积分，斜率取 $(1-3\varepsilon)U\operatorname{sech} A$。于是缩小动量差截止至 $k_*$ 以后，可在左边加权
$\exp((1-3\varepsilon) U(\operatorname{sech} A)|q^t_{ij}|)$，和仍至多 $e^{o(d)}$。给定 $c<1$，先取 $\varepsilon$ 小、$A_0$ 大，在 $[-A_0,A_0]$ 上选固定有限个 $A$，使
$$
  \max_A\big[(\tanh A)p+(1-3\varepsilon)(\operatorname{sech} A)|q|\big]
                                  \ge c\sqrt{p^2+q^2}.
$$
对这些 $A$ 的正上界求和，得 (1)。

## 一侧很长的开板

若在 $x$ 方向的实际两段留白分别为 $dz-a$、$V$，其中 $z$ 取复数，$2\operatorname{Re}z\in[u_0,u_1]$、$\operatorname{Re}V\ge n/2$，沿 $y,t$ 作复位移 $d(w,s)$，则将板取为矩阵
$$
          e^{-(dz-a)E_i-V E_j+i d(wq^y_{ij}+sq^t_{ij})} B_{ij}
$$
并只保留 (1) 的谱。在 $|(\operatorname{Im}w,\operatorname{Im}s)|_2\le c\operatorname{Re}z$ 上，Hilbert–Schmidt 范数至多 $e^{o(d)}$。这是在 (1) 取 $U=2d\operatorname{Re}z$。在真实整格位移上，原板与截断表达的同一范数差至多 $e^{-c'd}$。两端位置允许有界格步偏差，只需预留任意小的固定比例余量。

该结论需要**一段足够长的空隙**。不能用不等长的 (1) 估计两端都只留 $U/2$ 的板，后者会丢掉 $E_j$ 上的长周期阻尼。
