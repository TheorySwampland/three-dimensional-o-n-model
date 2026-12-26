# 用磁质量向外传递两流下界

**原格推导，待复核。** 补齐[磁盒比的六次幂加任意小量](ratio.md)中很大的磁盒比，得到统一于全部无序温度的结论。另给与[固定温度的两流谱底](../mass/threshold.md)相容的一条定量读数。

## 结论

三维最近邻零场 XY，每个 $0<\beta\le\beta_\chi$ 取全格自由态。设磁质量为 $m=-\lim_{n\to\infty}n^{-1}\log g(n)$，$g$ 是磁点积轴值，$X_R$ 是磁盒和。采用相同的[法向、切向单键单位](ratio.md#定理) $N,U$。任意 $\epsilon>0$ 有 $c,d>0$ 和 $R_0<\infty$，与 $\beta$ 无关，对每个整数 $R\ge R_0$ 有
$$
   \boxed{\qquad
     \inf_{dR/2\le l\le dR} l^4\min\{N(l),U(l)\}
           \ge c\left(2+\frac{X_R}{R^3g(R)}\right)^{-6-\epsilon}.
             \qquad}                                                 \tag{1}
$$
另存在绝对常数 $A,C>0$，对所有充分小的 $m>0$，单键转移谱满足
$$
         \boxed{\qquad
           \min\{\nu_N([2m,A m]),\,\nu_U([2m,A m])\}\ge m^C .
          \qquad}                                                    \tag{2}
$$
这里 $N(l)=\int e^{-(l-1)E}\,d\nu_N(E)$，$U(l)=\int e^{-lE}\,d\nu_U(E)$。若有零转移特征值，按 $E=\infty$ 计。结论不指定最小 $A$，也没有断言用物理单键单位放大后其低谱质量有严格正下极限。

## 磁质量和轴值

由[单自旋的正转移](../mass/threshold.md#谱的下限)，$g(l)\le e^{-ml}$ 且 $g(n+1)/g(n)\to e^{-m}$。对所有 $r\ge1$，
$$
       g(r)\ge c r^{-2}e^{-m(r+1)},\qquad
                         \beta\ge c e^{-m}.                         \tag{3}
$$
确实对 $0$ 到 $n e_t$，$n>r+1$，用[首次离盒切割 (6)](../../../ising-to-o-n/work/infrared/scale.md)及坐标压缩，
$$
             g(n)\le C\beta r^2 g(r)g(n-r-1).
$$
先固定 $r$ 再送 $n\to\infty$，并用 $\beta\le\beta_\chi$ 得第一式。以单点为盒同理有 $g(n)\le 3\beta g(n-1)$，得第二式。远于 $1/m$ 后还可直接使用[整层原子给出的下界](../mass/midpoint.md#多远以后无需再测)。

记 $K_r=2+X_r/(r^3g(r))$。由于 $1\le X_r\le (2r+1)^3$，有
$$
              r^{-3} e^{mr}\le K_r\le C r^2 e^{m(r+1)}.             \tag{4}
$$

## 低谱窗口的权重

取 $m\downarrow0$，令
$$
                       r=\left\lceil m^{-1}\log(1/m)\right\rceil .
$$
于是 $K_r\le r^4$ 于充分小的 $m$ 成立。按[多项式盒比下界 (1)](ratio.md#定理)取 $B=4$ 和 $\epsilon=1$。对其给出的 $l=\lfloor d_0 r\rfloor$，有
$$
                    \min(N(l),U(l))\ge c r^{-32}.
$$
两个谱测度的质量都至多 $\beta_\chi^2$，下端均为 $2m$，见[原格谱底 (1)](../mass/threshold.md)。因此 $A m$ 以上的尾部对上述读数的贡献至多
$$
          \beta_\chi^2 e^{-(l-1)A m}
             \le \beta_\chi^2 m^{A d_0/2}.
$$
取 $A d_0/2>34$，则余下区间的质量至少 $c r^{-32}/2$。可取 $C=34$ 并进一步缩小温度对应的质量范围，得到 (2)。

尤其存在 $m_0\in(0,1)$、$C_0$ 使
$$
        \min\{N(l),U(l)\}\ge e^{-C_0 m l}
        \qquad (0<m<m_0,\quad ml\ge\log(1/m)).
                                                                      \tag{5}
$$
只保留 (2) 的谱区间即可。

## 质量离零的温度

增大 $C_0$ 后，所有 $m\ge m_0$ 且 $l$ 充分大时也有 (5) 的下界。给出统一性细节。先证 $U(1)\ge c\beta^4$。沿切向键的垂直平分面折叠，用[两条磁弦的非负展开](../mass/threshold.md#一条固定长弦与一条键的比较)中长度一的情形。每个被标的正弦是 $2U_x\cdot V_x$，此处的 $U_x,V_x$ 为所引文的折叠自旋。两枚标记取同一个内部颜色，在连接两个折叠站点的时间边上各取一次该色 $U$ 和 $V$ 项，所有其余接触这两个点的边项取零次。两端均积分 $(U^1)^2(V^1)^2$，在单点先验中严格为正，端点权 $e^{\beta(2a-1)}$ 一致有正下界。其余站点保留原配分。删掉的作用只含固定条边，归一化至多损失固定常数。加上两次时间边的一阶系数及两枚流的 $\beta^2$，下界即得。

$U$ 的对数凸性及 $U(0)\le \beta_\chi^2$ 给
$$
              U(l)\ge U(1)^l U(0)^{1-l}
                      \ge \exp[-C(1+m)l]\qquad(l\ge1),
$$
末步用了 (3)。再用[反向比较 (5)](../../../ising-to-o-n/work/infrared/normal.md#反向比较的半径损失可任意小)的一个固定比例，得 $N(l)\ge c U(\lceil9l/8\rceil)$ 于充分大的 $l$。该比较只用反射、谱锥、零散度和同缝正性，常数统一于此温度区间。由于 $m\ge m_0$，吸收固定常数即可。

## 去掉盒比的上限

固定 $0<d_1<1$ 使 $C_0d_1\le1$。再取 $B_1>\max(8,4/d_1)$。当 $mR\ge B_1\log R$ 时，$K_R\ge e^{mR/2}$。若 $m<m_0$，还有 $m\ge R^{-1}$ 及 $m\lfloor d_1 R\rfloor\ge \log(1/m)$。故由 (5) 及上一节，
$$
      \min\{N(\lfloor d_1 R\rfloor),U(\lfloor d_1 R\rfloor)\}
                                 \ge e^{-mR}\ge K_R^{-2}.
$$
当 $mR< B_1\log R$ 时，(4) 给 $K_R\le R^{B_1+4}$ 于充分大的 $R$ 成立，故可用[多项式盒比下界](ratio.md#定理)给定的 $d_2$。固定 $d=\min(d_1,d_2)$，两轴单调性及固定半径换算给 (1)。

本页在 $K_R$ 很大时给的是有损失的原格估计。即使沿 $mR$ 有界的温度列，(2) 也容许格距极限只留下高于 $2m$ 的磁流读数。
