# 把单键判据放宽到对数的对数

**原格推导，待复核。** 沿用[两方向延拓](strip.md)的模型、记号和单键反射估计。本页给更弱的足够条件。定义
$$
 H_R(l)=1+\log\frac{g(l)}{g(R)}+\log(1+R^4 U(l)),
 \qquad
 L_R=1+\frac1R\sum_{l=1}^R\log H_R(l).
$$
这里 $H_R(l)$ 关于 $l$ 不增。$U(l)$ 前用 $R^4$ 为了单调性，改为 $l^4$ 后的 $L_R$ 与上式相差至多常数，由 $R^{-1}\sum_{l\le R}\log(R/l)\le1$ 得到。对全部充分大整数 $R$ 有
$$
 \boxed{\qquad
 R^4\min\{N(R),U(R)\}\ge \exp[-\exp(C L_R)].
 \qquad}                                                              \tag{1}
$$

例如只须 $Y_R$ 有界，且
$$
              \frac1R\sum_{l=1}^R
                 \log\left(1+\log\frac{g(l)}{g(R)}\right)\le C ,
                                                                          \tag{2}
$$
就得同一列、同一距离的统一正下界。第一个假设可用调温前的临界 $Y_R$，故也适合热列。式 (2) 允许任意固定 $p<\infty$ 的 $g(l)/g(R)\le\exp(C(R/l)^p)$，甚至允许
$g(l)/g(R)\le\exp\exp(C(R/l)^{1-\epsilon})$，$0<\epsilon\le1$。这里无需 (2) 的离散被积函数在 $l/R\downarrow0$ 时一致可积。关键是**可拉长两磁点的纵向间距**，给次调和函数的迭代留下空间。

## 先作带上界

只需证明 $W=R^4N(R)\le1$ 时的下界。留一个足够大的整数 $m$ 待选。用[两方向延拓](strip.md#一枚键与两种延拓)同样的几何，但 $y=8mR e_0$，正侧法向键中点第 $0$ 坐标在 $[2mR-1,4mR+1]$。归一仍为 $R^2/g(R)$，横移仍为 $s=k/R$。$u$ 是键中点第 $1$ 坐标除以 $R$。若 $|u|\ge3$，直接沿第 $1$ 轴作同侧反射，得 $|M(0)|\le C\sqrt W$。以下设 $|u|<3$，令 $w=z-u$，$A(z)$ 是沿第 $0$ 轴延拓的函数，$P_\pm(z)$ 为沿第 $1$ 轴的两个半平面延拓。此时
$$
               |A(z)|\le C R^2\qquad (|\Im w|< a m)
$$
且在 $d=|\Re w|\ge 1/R$ 处有
$$
 |P_\pm(z)|\le C R^2\sqrt{U(\lfloor Rd\rfloor)}
             \frac{g(\lfloor Rd\rfloor)+g(8mR)}{g(R)} .
$$
特别在 $d\ge3$，最后上界至多 $C\sqrt W$。两磁点的轴值比例有
$$
           \log\frac{g(R)}{g(8mR)}
               \le C m H_R(\lfloor R/2\rfloor)\le C m e^{C L_R}.     \tag{3}
$$
第一步是轴向对数凸性，第二步由 $H_R$ 不增。

取固定 $0<b<\min(a/4,1/8)$，$h=b/16$。下文仅取 $m$ 足够大使 $bm\ge100$。在 $\Re w=\pm b m$，$|\Im w|\le h m$ 上有
$$
                   |A-P_\pm|\le C R^2 e^{-c mR}.                        \tag{4}
$$
这是[实格点零点比较 (4)](strip.md#网格一致与靠近竖线时的误差)，在以 $\pm bm$ 为心、半径 $bm/2$ 的圆盘中使用，$P_\pm$ 的界是 $C\sqrt W$，实零点有 $\gtrsim mR$ 个。

写 $V(z)=\log^+|A(z)|$，这是非负次调和函数。对
$$
                  d\le bm/2,\qquad |\Im w|\le hm/2
$$
有如下只依赖横坐标的上界 $V(z)\le F_R(d)$，
$$
 F_R(d)=
 \begin{cases}
 C\log(2R), & 0\le d< K\log(2R)/R,\\
 C H_R(\lfloor R d/2\rfloor),& K\log(2R)/R\le d\le1,\\
 C H_R(\lfloor R/2\rfloor),&d>1 .
 \end{cases}                                                         \tag{5}
$$
这里 $K$ 是充分大固定常数。为证第二、三行，对 $w$ 反号后可设 $\Re w=d$。在 $d/2\le\Re w\le bm,\ |\Im w|\le hm$ 的矩形内，差 $A-P_+$ 的对数至多 $C\log(2R)+C H_R(\lfloor R\min(1,d)/2\rfloor)$，由上面的逐点界及单调性可见。在右竖边可用 (4)。右边调和测度从所考察点看至少 $c d/m$，由上一页的双曲正弦小函数按 $m$ 缩放得到。于是
$$
          \log|A-P_+|\le C\log(2R)
                +C H_R(\lfloor R\min(1,d)/2\rfloor)-c'R d .
$$
若右边非正，直接用 $|A|\le1+|P_+|$。若右边为正，取 $K$ 足够大后 $H_R$ 的对应项已能控制 $\log(2R)$，直接用 $A$ 的粗界即可。这就证明了 (5)，只在宽 $K\log(2R)/R$ 的窄条中放弃比较。

## 次调和迭代

由 (5) 得
$$
        \int_0^1\log^+ F_R(d)\,dd\le C L_R,\qquad
                  \sup_{d>1} F_R(d)\le C e^{C L_R}.                  \tag{6}
$$
给出所用的对数对数论证。取 $B_0\ge1$ 高于 (6) 第二个上界，$B_j=2^j B_0$。置
$$
             E_j=\{s\in\mathbb R:F_R(|s|)>B_j\},
                    \qquad l_j=|E_j|.
$$
则 $\sum_{j\ge0}l_j\le C L_R$，因为每个实数至多被计入 $1+(\log^+ F_R)/\log 2$ 次，且所有集合都在 $[-1,1]$ 内。

若在某点 $V>2B_j$，且半径 $16l_j$ 的圆盘仍在 (5) 矩形内，必有盘内一点 $V>4B_j$。否则盘内竖带 $\Re w\in E_j$ 的面积比例至多 $1/(8\pi)$，盘均值至多 $B_j+4B_j/(8\pi)<2B_j$，与次平均矛盾。若 $l_j=0$，则连续性已不许有这样的起点。故只要从内点到矩形边界的距离超过 $16\sum l_j$，便有 $V\le2B_0$。不然从 $j=0$ 逐步构造越来越高的点，仍在固定紧子矩形内，与连续性冲突。

取 $m=\lceil C_* L_R\rceil$，$C_*$ 足够大，取 $B_0=C'e^{C' L_R}$。于是
$$
       \log^+|A(z)|\le C'e^{C'L_R}
         \qquad (|\Re w|\le bm/4,\ |\Im w|\le hm/4).                 \tag{7}
$$
这一步只从总积分决定磁距离倍数。若改用预先固定的较短磁距离，就需要另外控制 (6) 中小集合上的积分。

## 用外侧与 Ward

在实线段 $bm/8\le w\le bm/6$ 有 $|A(z)|\le C\sqrt W+C R^2 e^{-c mR}$。用 $P_+$ 的直接上界及固定比例小圆盘内的实零点即可。对 (7) 的内矩形删去这条线段，从 $z=0$ 即 $w=-u$ 看所删段的调和测度至少为固定 $\alpha>0$，因为 $|u|<3$，按 $m$ 缩放后位于固定内部紧集，$C_*$ 可预取更大。因此
$$
        |M(0)|\le\exp(Ce^{C L_R})(\sqrt W+C R^2e^{-c mR})^\alpha .
$$
其余五片仍直接用 $C\sqrt W$。代入尺度 $mR$ 的六片梯度，梯度绝对和多出 $m^2$ 因子。按 (3)，$m\le C L_R$，将这两项都收入指数，得
$$
                       \sqrt W+C R^2e^{-c mR}
                              \ge \exp[-C_1e^{C_1 L_R}] .
$$
若 $C_1e^{C_1 L_R}\le cR/2$ 即可吸收格点误差。否则 $R\le C'e^{C'L_R}$，按[单键底界 (10)](strip.md#单键底界)及该节的小逆温路径比较，
$$
                1+\log^+(1/\beta)\le C(1+H_R(\lfloor R/2\rfloor))
                                        \le C'e^{C'L_R},
$$
仍得 (1)。法向到切向沿用[同距离比较](../../../ising-to-o-n/work/infrared/normal.md#转移空间上的恒等式)。

本页不从 $g(R)\lesssim g(2R)$ 推出 (2)。例如还未排除在较小的固定比例半径先有很大一次下降、随后才进入当前尺度平台的情形。若只控制这个单比值，另见[单窗弱尾检验](tail.md)。
