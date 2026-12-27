# 四分量内标时刻前后的两份正态涨落

**研究推导，待复核。** 采用[真实内标的壳时间](arcclock.md#时间与方向)的四分量三维零场球面、偶周期磁化率端点同温周期极限、W、$3/2<\rho<2$ 宽二荷纪录以及合格图或完整盒。仍先固定壳列取格距极限。在[真实终点的正态涨落](../forecast/normal.md#结论)中，每份壳只测量一段。改用路上一枚可移动的真实内标，可以同时恢复两侧。

## 结论

记 $U=\alpha G$，$\alpha=1/\sqrt2$，$p=U*f$。在 $\nu=\mu^q_{W,f}$ 的联合极限上按实际时间选择切口 $x$，在它的前后各测量一份相同形状和方向的壳势。假定 $r_*\ge e^{-C_* n}$，$n$ 为所选合格壳数，$v=\sum_i w_i$，各壳归一为 $\int U w_i=1$，支撑和测量盒满足[单刀条件](arcclock.md#时间与方向)。写 $\ell_-,\ell_+$ 为刀前、刀后对 $v_x(y)=v(y-x)$ 的时间，按 $\chi(x)dL(x)$ 取切口，$\chi$ 固定非负光滑且紧支在内盒，积分记为 $\mathbb E_\chi$，总质量
$$
                 m=\int\chi(x)h(x)p(x)\,dx .
$$
沿用[参考方差](../forecast/variance.md#结论)的
$$
       V_n= \iint
       \left[U(y-z)(U(y)^{-1}+U(z)^{-1})-1\right]
                   U(y)v(y)U(z)v(z)\,dy\,dz .
$$
则对任意固定复紧集上的 $a,b$，
$$
   \boxed{\quad
    \mathbb E_\chi
        \exp\left(\frac{a(\ell_--n)+b(\ell_+-n)}{\sqrt n}\right)
            = m\exp\left(\frac{a^2+b^2}{2n}V_n\right)+o(1).
          \quad}                                                     \tag{1}
$$
每一固定混合矩的误差为 $O_k(n^{-1/2})$。若 $m>0$、壳方向限在同一座角直径不超过 $\pi/3$ 的锥内，则按总质量归一后，将两份时间各减 $n$ 再除 $\sqrt{V_n}$，极限为两份独立的标准正态。

## 用三根余轴支付圈的高矩

记 $x_{\gamma i}=L_\gamma(w_i(\cdot-x))$，$x_\gamma=\sum_i x_{\gamma i}$。在切口 $x$ 放 $E_{12}+E_{21}$，以第一轴起、第二轴终。其它每枚标记用
$$
                  T=\operatorname{diag}(0,1,\omega,\omega^2),
                     \qquad \omega=e^{2\pi\mathrm i/3}.
$$
切口只能在开路，势只读后段；每枚有标圈在标记数为三的倍数时付 $3/4$，其余为零。因而前述[单刀式 (5)](sectorprice.md#单刀和双刀)在这个选择下也可直接按[单位根展开](unity.md#逐阶公式)作。先在各高度互异处应用物理矩，固定壳时，全部跨切口和各标记的等高及尾项由[至少三枚](height.md#非负标记表)给出，实际刀位 $x$ 可直接用作势中心。只用一个壳 $w_i$ 时有
$$
            \mathbb E_\chi
                \exp\left(c\sum_\gamma\min(x_{\gamma i}^3,x_{\gamma i})\right)
                                \le C                              \tag{2}
$$
且常数独立于该壳的半径。确实取固定小正参数，单圈正级数的对数下界见[三轴小盘](sectorprice.md#无锚时的同一份中心化余量)，右侧的开链只有刀后倾斜，用一层归一、行和及 $p$ 有界即可。圈对数由[三次迹](../frame/ring.md#壳算子)控制。因为各项非负，先取固定系数再求和即可，不使用含任意小半径的格距指数矩。

在第 $i,j$ 两个不同的壳分别用 $T,\bar T$，读各一次。因两根轴间切口必须在开路，若两枚标签在同圈，其系数为 $3/4$，其它允许的开路项亦非负。这里也可[直接保留切口](sectorprice.md#单刀和双刀)。对开路的误差不用作差估计，改用[第三阶无误差的全部读法](../harmonic/rankword.md#一条主路及其余圈)，它直接给出
$$
       \mathbb E_\chi\sum_\gamma x_{\gamma i}x_{\gamma j}
                         = \frac{Nm}{2}\iint w_i(y)w_j(z)U(y-z)^2\,dy\,dz
                         \lesssim 2^{-|i-j|}.                        \tag{3}
$$
同圈两访都来自可见圈，由[跨区二访 (1)](wake.md#结论)及两壳在定标后留有正间隙。这份三位置的读数即使不先对 $x$ 局部化也可由有限个小盒积求和获得。

于是对 $k\ge3$ 及固定 $1\le l<\infty$，
$$
                    \left\|\sum_\gamma x_\gamma^k
                               \right\|_{L^l(\mathbb E_\chi)}
                                          \le C_{k,l}\,n .          \tag{4}
$$
证明与[多壳上同一枚圈 (3)](../forecast/normal.md#末图上的圈不能同时在许多远隔的壳上花时间)相同。具体在 $k$ 份位号的乘积中，跨度两端先抽出各半次，用 (3) 及 Cauchy 支付；其余 $2k-2$ 次按编号和概率两次 Hölder，用 (2) 的各个高矩。这样一次均值有跨度指数下降，而固定更高矩由 (2) 统一有界，插值并对位号求和即得 (4)。

## 令两条主轴的系数任取

给定任意 $a,b\in\mathbb C$，可取 $c,d\in\mathbb C$ 使
$$
       D=\operatorname{diag}(a,b,c,d),\qquad
                     \operatorname{tr}D=\operatorname{tr}D^2=0 .
$$
只须取二次方程 $t^2+(a+b)t+(a^2+ab+b^2)=0$ 的两根。因此在任意固定紧集上其范数有界。对 $j\ge3$，记
$$
   C_D(u)=\prod_\gamma \tfrac14\operatorname{tr} e^{u x_\gamma D},
        \qquad
   J_D(u)=\sum_{j\ge3}\frac{u^j}{2j}\operatorname{tr}(D^j)
                             \operatorname{tr}((\sqrt v U\sqrt v)^j) .
$$
这一次只用形式展开。因为单圈一、二次均为零，仍可用[真实圈的三次尾](height.md#非负标记表)，不需中心化余量。按同一单刀公式逐阶有
$$
   \mathbb E_\chi e^{u(a\ell_-+b\ell_+)} C_D(u)
                = e^{J_D(u)} R_{H}(a u,b u),                       \tag{5}
$$
其中
$$
       H(y,z)=\int\chi(x)h(x+y)p(x+z)\,dx .
$$
$R_H(s,t)$ 表在变量 $y,z$ 上分别施以[参考开链](../forecast/variance.md#结论)的 $R(s),R(t)$，从原点出发而以 $H$ 在两末标处的值收尾。确实在刀前倒读，得到 $h(x+y)$；刀后正读，得到 $p(x+z)$。这里不要求两份**实际**时间事先独立。

函数 $H$ 在所用紧区的各个固定阶导数有界，因可把 $y$ 的平移移到 $\chi,p$ 上。因此两次用[统一对数半径 (1)](../forecast/variance.md#结论)，每次只用另一个变量的零、一阶导数，得到
$$
          R_H(s,t)=R_1(s)R_1(t)
                         [m+O(|s|+|t|)] .
$$
在 (5) 两侧令 $u=w/\sqrt n$ 再乘 $e^{-n(a+b)u}$，右边在任意固定 $w$ 盘内一致等于
$$
                  m\,\exp\left(\frac{w^2(a^2+b^2)}{2n}V_n\right)
                        +O(n^{-1/2}),
$$
因 $|J_D(u)|\lesssim n|u|^3$。故可按每个固定阶读取。

左侧可在任一固定阶以 $O_k(n^{-1/2})$ 费用删去 $C_D$。确实在 $[w^k]$ 中，若有 $j$ 枚非空圈，总标记数为 $l\ge3j$，对各圈的大小求和并以 (4) 付费，任意固定阶矩范数代价至多 $C_k n^{j-l/2}$。余下刀前刀后按[双侧指数矩 (1)](arcclock.md#时间与方向)在 $\sqrt n$ 单位有各固定矩。故 Cauchy 即得所述误差，取有限个 $a,b$ 插值便得各混合矩的断言。未乘圈的左边在每个固定复盘一致有界，仍由同一双侧估计；在两倍大的复盘作 Taylor 尾截断，便得 (1)。最后按[方差的锥内下界](../forecast/variance.md#结论)，$V_n\gtrsim n$ 时可在紧集内改用该归一。

四分量条件用在第三阶路由及两根余轴上。三分量不给定两份任意系数的零平方迹完成，不能由这里的插值推出二侧独立。
