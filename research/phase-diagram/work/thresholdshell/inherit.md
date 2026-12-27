# 两个起点之间的相对幂、柱曲率和共形窗口

研究推导，待复核。三维最近邻零场铁磁 XY，取全格自由态。设
$\beta\in[\beta_\chi,\beta_c]$，允许两端不同。沿用[同盒亏损](../../../ising-to-o-n/work/xy-cft/aperture/drift.md)的记号，另写
$$
 a_s=\sqrt{g_s},\quad g_s=\langle z_0\bar z_{se_1}\rangle,\quad
 b_s^2=\langle z_0^2\bar z_{se_1}^2\rangle,\quad d_s=b_s/g_s ,
 \qquad h_s=(s^3a_s)^{-1}.
$$
$X_s,Y_s$ 分别是一荷和二荷的立方盒和，$m_j^+(s)$ 为 $\partial Q_s$ 固定到零角时原点的 $j$ 荷。下文按所引研究稿的引理复用证明，逐项列出换温度所需的输入。除特别指出，常数均可随这个固定温度改变。

## 结论

有 $\epsilon>0$，对一切 $1\le s\le R$，
$$
 \boxed{\begin{gathered}
 X_R\asymp R^3g_R,\quad Y_R\asymp R^3 b_R^2,\quad
 m_1^+(R)\asymp a_R,\qquad m_2^+(R)\asymp b_R,\\
 (R/s)^{1+\epsilon}\lesssim g_s/g_R\lesssim (R/s)^{3/2-\epsilon},
 \qquad b_s/b_R\lesssim (R/s)^{3/2-\epsilon},
 \qquad d_R/d_s\lesssim(s/R)^\epsilon .
 \end{gathered}}                                                     \tag{1}
$$
同盒归一四阶亏损有正下界。[标准柱曲率 H](../../../ising-to-o-n/work/os/vector/twist.md)和[自由环检验 U](../../../ising-to-o-n/work/xy-cft/winding/replace.md)均成立。H 的上界在整个闭温带一致。齐次正场 $h\asymp h_R$ 下，磁化、二荷均值、增压和横向质量分别可比于
$$
                      a_R,\quad b_R,\quad R^{-3},\quad R^{-1}.        \tag{2}
$$
按[共形不动场](../../../ising-to-o-n/work/xy-cft/comparison/fixed.md)的方差单位，对每个这样的 $\beta$，任意移动长对数尺度区间有密度一的时刻，原格场在其左右预定有限长的窗口上以预定精度逼近同一个共形不动场。这里的不动场可以随时刻和温度改变。没有断言全格距唯一性 W。

## 替换零场可和近似

[闭温带自由谱](../../../ising-to-o-n/work/infrared/sharpness/extension.md)给 $G(x)\to0$、$X_R\gtrsim R$、滑动红外界和位置比较。普通自由态由有限自由盒直接取得。它本身平移不变，故可用[零磁化时的支撑面](../../../ising-to-o-n/work/continuity/face.md)和[尾平凡性](../../../ising-to-o-n/work/continuity/glue.md)。端点 $m_*(\beta_c)=0$ 用[体磁化起点](../../../ising-to-o-n/work/continuity/boundary.md#选态的范围)。没有给任意 Gibbs 态添加平移不变条件。立方对称、坐标及面对角反射正性、单轴 Wick 及跨组比较均在这个固定温度成立。由 Ginibre 和 $\beta_\chi$ 处的[超三半增长](../../../ising-to-o-n/work/xy-cft/aperture/drift.md)还有
$$
                     X_R(\beta)\gtrsim R^{3/2+\delta_0}.
$$
这里只传绝对下界，不能由温度单调性直接传两半径的比。

谱方面逐字用[磁化起点的条件轴谱 (4)–(5)](../xy/endpoint.md#在磁化起点构造轴谱)。其中横频趋零、窄锥比较只用反射、二点趋零及位置比较，磁场定标紧性、旋转不变性和分离解析性只用上述格点性质和 $X_R\gtrsim R$。因此可取轴频 $F$，令 $S_R=2(1-\cos(1/R))F(1/R)$，得 $S_R\asymp X_R/R^2$ 递减，且
$$
 S_{2R}/S_R\to1
    \quad\Longrightarrow\quad
  \text{该列任一磁聚点为高斯自由场}.
$$
不在 $\beta>\beta_\chi$ 使用从下侧趋近的可和零场列。后述重定标只涉及同一温度的不同格距。

## 原格递推

1. [首越筛选 (1)、(5)](../../../ising-to-o-n/work/xy-cft/aperture/height.md)中，实际见证的首越损失来自原格删弱图的**当前**耦合，良层只要求 $g_l\gtrsim X_l/l^3$，由盒和增量、位置及滑动红外取得。最小常数截断为一时，右边半直线上 $x_k-(1+2\delta)k$ 的最小点由上述绝对下界存在。全高斯区间所用的局部恢复取固定倍率，仍用本温度的有限桥和磁聚点。
2. [近纪录 (2)](../../../ising-to-o-n/work/xy-cft/aperture/record.md)的普通与二荷历史比较用有限图交换、删图和轴值。平稳表由尺度平移取得，非高斯位置的轴谱严格下降用上节的 $S_R$。再按[修正纪录](../../../ising-to-o-n/work/xy-cft/aperture/drift.md#新纪录右端的全部普通历史)取单根常数的对数加一小倍负对数亏损。该段用同图四窗比较、近纪录后缀和真实桥接触的亏损放大，故同样得超三半相对增长和亏损正下界。于是 $g_R\asymp X_R/R^3$，由轴谱一步下降还得普通盒和的严格上幂。具体地，若存在 $S_{2R}/S_R\to1$ 的无界列，方差归一方盒磁和的第四矩必趋于高斯值，违背正下界。用方盒时可在光滑非负大窗的亏损内保留方盒，因配对亏损逐项非负。
3. [两弱端命中](../../../ising-to-o-n/work/xy-cft/aperture/product.md)只要超三半相对增长及无高斯聚点，给[两头首次入口 (2)](../../../ising-to-o-n/work/xy-cft/aperture/interval.md)所需的普通桥命中常数。该处的根标签、停时、删弱和重配均为本温度操作。这给 $Y_R$ 的结论及 $b_s/b_R$ 的上幂。$d_R/d_s$ 用该文首个单向比较。
4. 由[全尺度正场](../../../ising-to-o-n/work/xy-cft/aperture/history.md)及[柱曲率的二荷判据](../../../ising-to-o-n/work/xy-cft/column/history.md#只检验真二荷磁化率)得到 H。标准柱是几何固定的两端相位曲率，由[相位 Rayleigh 比较 (2)](../../../ising-to-o-n/work/lee/phase/rayleigh.md)在 $\beta_c$ 处的上盖可沿用到整个温带。由 $Y_s/Y_R\lesssim(s/R)^{2\epsilon}$，[正场与环的统一估计 (1)–(2)](../../../ising-to-o-n/work/xy-cft/operator/uniform.md)中的 $D_n^\sigma$ 在全部二进尺度有界，取充分小的 $\sigma$ 即可。纪录传递、正场 Ward 和硬端逼近都在一个固定温度作出。由此得 U 和 (2)。

最后，[全正边界 (1)](../../../ising-to-o-n/work/xy-cft/crown.md)只取到二荷。写明其中 W 的替代。单片反射费用由 H 控制，固定倍率的 $g,b$ 比较已有。辅助腿距 $r=\lfloor\eta R\rfloor$ 时只要 $\sqrt{g_R/g_r}\lesssim\eta^{(1+\epsilon)/2}$ 可吸收，先定小 $\eta$ 再取大 $R$。该文 (5) 在 $k=2$ 只要一枚普通轴阶的辅助点。下界由分隔整面两侧条件独立。故 (1) 成立。

## 逐聚点使用

在以上输入下，[全格距无关的正场与硬端](../../../ising-to-o-n/work/xy-cft/operator/uniform.md)覆盖全部趋零格距列。任一磁聚点均可使用[条带率](../../../ising-to-o-n/work/xy-cft/comparison/tilted.md)、[运动表的输入](../../../ising-to-o-n/work/xy-cft/armmotion/end.md#运动表的全部输入)。这里取固定温度自由耗尽，同一有限网的真实平移、反射和角变量，硬端由 U 替换，所需的尺度一致性来自 (1)–(2) 和 H。因而[长窗证明](../../../ising-to-o-n/work/xy-cft/comparison/fixed.md#从直臂到共形不动场)可继续用。先取不变概率支集上的直臂等号，再由轴窗的单调量取等，得到支集上的全磁词共形性。由同温度的平移经验概率即得文首的密度一断言，磁维数在 $(1/2,3/4)$ 内的一个紧区间。不同温度之间没有用同一条格距列先验地选到同一不动场。
