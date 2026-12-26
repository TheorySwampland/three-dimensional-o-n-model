# 连续磁通的谱总质量与短距 Maxwell 极限

**研究推导，待复核。** 在[保留高度中间量的选择](history.md#保留一步读数)下，固定 $\kappa,\delta_0,\ell$，取任一共同层族的连续聚点。令 $Y=J/c_e$，$c_e=e/(2\pi)$，写 $b=c_e^2$。[全动量谱](spectrum.md#谱测度)中的测度为 $\nu$，下文 $\bar\nu=\nu/b$。这一步保持物理耦合固定，先取原来的两个极限，最后再缩短测试的物理尺度。它和[零耦合的 Proca 极限](../gauge/weak.md)及[固定格步紫外极限](ultraviolet.md)各用不同的极限顺序。

## 结论

存在 $\sigma>0$，对上述每个聚点有
$$
   \boxed{\quad \|\nu\|=b,\qquad
                 \bar\nu([T,\infty))\le C T^{-\sigma}
                  \quad(T\ge1).\quad}                               \tag{1}
$$
常数可依赖固定参数。因此 $\bar\nu$ 有某个严格正阶的有限矩。特别，[两个轴点核](spectrum.md#谱测度)中的短距系数现在分别为 $b/(2\pi)$ 和 $-b/(4\pi)$，后一项对应横向分量本身。

取 $f_r(x)=r^{-3/2}f(x/r)$。当 $r\downarrow0$ 时，
$$
        \boxed{\quad Y(f_r)\ \longrightarrow\ W(P_T f) .\quad}     \tag{2}
$$
$W$ 是实三分量标准白噪声，$P_T$ 为横向正交投影。收敛适用于任意有限组 $L^2$ 测试的联合律及全部矩。与原场任意固定有限组测试同取时，右侧白噪声可以取成与原场独立。相对于单位磁通流 $J$，(2) 右侧须乘回 $c_e$。这些断言保留全部接触项。

## 排除逃往无穷远的质量

以下说明如何从精确一步和一个特殊方向得到 (1)。取[条件投影 (6)](projection.md#一个没有条件方差损失的方向)构造的实快速衰减 $v$，以及该文的 $h_v$。写
$$
    Q_*=\|P_T h_v\|_2^2=(v,C_\infty v)>0,\qquad B C_\infty v=0 .
$$
设 $a_i=\delta_0 5^{-i}$，$l_i=\ell+(i/2)\log 5$。对每个充分大而**固定**的 $i$，将 $v$ 截断到格步半径 $\lfloor e^{l_i/100}\rfloor$，记为 $v_i$。此时可在所有 $N\ge i$ 的层上应用[实际方差下界 (1)](fluctuation.md#结论)和[高斯条件投影 (1)](projection.md#有限环面)，得到
$$
 \mathbb E X_i(v_i)^2
   \ge (v_i,C_s v_i)-C\|B C_s v_i\|_2^2-C e^{-\alpha l_i},
                    \qquad s=5^{N-i}.
$$
右端最后一个误差已包括[活动积分的有符号权代价](history.md#所需结论)。先按原容许环面取热力学极限，再按给定层族取连续聚点。[两次极限的换算](projection.md#两次极限)给
$$
        \mathbb E Y\big((h_{v_i})_{a_i}\big)^2
             \ge (v_i,C_\infty v_i)
                          -C\|B C_\infty v_i\|_2^2-C e^{-\alpha l_i}.
$$
所有 $i$ 的这些不等式在同一个原聚点上成立，没有在 $N$ 变化时使用移动测试。因 $v$ 快速衰减，截断误差按 $i$ 指数小，$v\mapsto h_v$ 在 $\ell^2$ 到 $L^2$ 有界。由[源方差界](../gauge/source.md#极限和全阶界)，可把测试恢复为 $v$，得到
$$
              0\le Q_*-\mathbb E Y\big((h_v)_{a_i}\big)^2
                         \le C e^{-\alpha' l_i}                    \tag{3}
$$
对某个 $\alpha'>0$ 成立。

将[谱公式](spectrum.md#谱测度)代入，(3) 中间量恰为
$$
 (1-\|\bar\nu\|)Q_*+
       \int d\bar\nu(M)
          \int_{\mathbb R^3}
          |\widehat{P_T h_v}(p)|^2
               \frac{a_i^2 M^2}{|p|^2+a_i^2 M^2}\frac{d^3p}{(2\pi)^3}.
$$
两项非负，令 $i\to\infty$ 得 $\|\bar\nu\|=1$。在内积分选一个有正测试质量的固定频率球。对 $M\ge1/a_i$ 该积分有严格正的统一下界，于是 $\bar\nu([1/a_i,\infty))\le C e^{-\alpha'l_i}$。利用单调性跨过几何间隔，得到 (1)。这一方法只要在一个横向非零方向上达到纯高斯方差，且需实际的全旋转协变把该方差写为同一份质量测度的积分。

## 从二点到全律

只靠次高斯界和方差收敛还不够。这里使用[整数物质流给出的正概率互补式 (4)](matter.md#横向场)，写 $R$ 为其中的横向场。对所有 $f\in L^2$，
$$
 \mathbb E R(f_r)^2=\|P_T f\|_2^2-\mathbb E Y(f_r)^2
   =\int d\bar\nu(M)\int_{\mathbb R^3}
       |\widehat{P_T f}(p)|^2\frac{r^2 M^2}{|p|^2+r^2 M^2}
                      \frac{d^3p}{(2\pi)^3}\ \longrightarrow0 .
$$
后一步由支配收敛。对 $0<\eta<\min(2,\sigma)$，还有
$$
       \mathbb E R(f_r)^2\le C_\eta r^\eta
            \int_{\mathbb R^3}|p|^{-\eta}
                       |\widehat{P_T f}(p)|^2\frac{d^3p}{(2\pi)^3}.  \tag{4}
$$
特别适用于 Schwartz 测试。

由互补式，在 $L^2$ 范数有界的 $k,f$ 上，
$$
 \mathbb E e^{iY(k+f_r)}
      =e^{-(\|P_T(k+f_r)\|_2^2-\|P_T k\|_2^2)/2}\,
                            \mathbb E e^{iY(k)}
             +O\left(\sqrt{\mathbb E R(f_r)^2}\right).
$$
用 $|e^{x+y}-e^x|\le |y|(e^{x+y}+e^x)$、Cauchy–Schwarz 及 $R$ 的共同次高斯界即得。对固定 $k,f$，$P_T f_r$ 弱趋零，因横向投影与缩放交换，且 $L^2$ 等距缩放弱趋零可先对避开原点的紧支测试验证。取任意有限线性组合，得到 (2) 和独立性。次高斯矩控尾给出联合矩收敛。对不含固定宏观窗的 Schwartz 微观测试，特征函数及任意固定阶矩的误差都可取 $O(r^{\eta/2})$。后者只需在互补式中按阶展开，所有余项都至少含一枚 $R(f_r)$，按 (4) 取普通 $L^2$ 界，其余因子取高阶矩界。

同一论证允许多组缩放尺度都趋零、两两比值趋零或无穷大。不同组的横向内积趋零，极限为相互独立的多份 Maxwell 场强。这不消除固定物理尺度的[非零分离四点](../gauge/slice.md#固定有限套分离四点测试)。

## 回到点核

对任意固定阶，全部互离构形上的矩密度及各阶坐标导数也局部一致收敛到 (2) 的 Wick 密度。因为 $Y(f_r)$ 有完全相同的横向次高斯界、平移、反射正性和反号对称。于是[分离解析图](rotation.md#互离密度)给出与 $r$ 无关的局部复邻域和界。用正规族取子列，任意分离小盒上极限已被测试矩确定。导数收敛由 Cauchy 公式。这里的高斯极限是短距结论，未把原有相互作用场认作自由场。
