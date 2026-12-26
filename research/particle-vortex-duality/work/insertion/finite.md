# 一座波形周期大小的环面就够作充分检验

**原格定理，研究推导待复核。** 三维零场最近邻自由 XY。压强上端固定正逆温 $\beta_*$，例如 $\beta_\chi$。在一座边长 $m$ 的周期立方体上只读
$$
              Y=m^{-1}\sum_{t,x,y} b_m(x)b_m(y) I_0(t,x,y),
$$
$b_m$ 用[尖峰波形](peak.md)或[正弦](wave.md)，$m$ 是四的倍数。令 $P=m$。下列三项在原来这列上等价，
$$
\begin{aligned}
 &\text{某个 }s>0,\qquad
                     \sup_m \mathbb E_m e^{sY}<\infty ,               \tag{1}\\
 &\text{某个 }\theta>0,\qquad
        \sup_m\mathbb E_m(1+\theta Y/P)^P<\infty ,                     \tag{2}\\
 &\text{某个 }\theta>0,\qquad
        \sup_m\mathbb E_m(1+\sin(\theta Y/P))^P<\infty .              \tag{3}
\end{aligned}
$$
其中 (2) 是一个**带常数平移的普通偶矩**，即 $\theta^P P^{-P}\mathbb E_m|Y+P/\theta|^P$。若希望用中心化变量，可加独立公平符号 $\sigma$，将括号改为 $\sigma+\theta Y/P$，因为 $Y$ 对称。式 (3) 是实相位特征函数在 $0,\theta/P,\ldots,\theta$ 的一个实线性组合，按二项式展开即可。系数的绝对值和不超过 $2^P$，需要相应的精度。

由[单个环面回到同尺度压强 (4)](return.md#只测一张环面上的非恒定波形)，任一项都推出
$$
                \sup_m m^3\Gamma_m^b(s_*)<\infty
                        \quad\text{于某个 }s_*>0 .
$$
因此尖峰时给[任意升温列及全部重叠的结论](union.md)。与[大环面的单读数](readout.md)相比，这里体积只用 $m^3$，阶数只用 $m$。目前对热力学压强只断言充分性。大环面那一版与热力学判据双向等价，且可以完全不加常数平移。

## 证明

对任意固定 $s>0$，按原角积分取模有
$$
             \mathbb E_m e^{sY}\le e^{C_s m}.
$$
因为每边偏移 $O_s(m^{-1})$，每边实部上增至多 $\beta_*(\cosh(C s/m)-1)$，共 $m^3$ 条。取 $s=1$，选固定 $D>2C_1+2$。则对 $0<v\le1/2$，
$$
           \mathbb E_m[e^{vY}\mathbf1_{Y>DP}]
                        \le \exp(C_1m-DP/2)\le1.                    \tag{4}
$$
在 $0\le Y\le DP$ 内有
$$
             (1+\theta Y/P)^P\ge
                           \exp\left(\frac{\theta}{1+\theta D}Y\right).
$$
故 (2) 及 (4) 给 (1)。反向只用 $|1+\theta Y/P|^P\le e^{\theta|Y|}$ 和反号对称，取 $0<\theta\le s$ 即可。式 (3) 在同样取值时也成立。

若 (3) 中 $\theta D\le\pi/2$，则内段有 $\sin(\theta Y/P)\ge 2\theta Y/(\pi P)$，同法即得 (1)。一般的 $\theta$ 可能较大，不能自行为 (3) 缩小输入剂量。此时保留固定输入 $\theta$，在 $0\le Y\le c_\theta P$ 取 $c_\theta=\pi/(2\theta)$，由同一正弦下界得到这一段的小指数矩。对 $Y>c_\theta P$，改用角积分的小剂量版本
$$
              \log\mathbb E_m e^{wY}\le C w^2 m
                              \qquad (0\le w\le1).
$$
取固定 $w\le1$ 足够小使 $Cw\le c_\theta/2$。则 (4) 用 $c_\theta$ 代替 $D$、$v\le w/2$ 仍成立，得 (1)。

## 不加平移的一次矩

若用 $P$ 份独立同分布的同尺度环面样本 $Y_1,\ldots,Y_P$，(1) 还等价于
$$
             \sup_m P^{-1}\left\|\sum_{\alpha=1}^P Y_\alpha
                                            \right\|_{L^P}<\infty .   \tag{5}
$$
正向由指数矩乘积及阶乘上界。反向从 (5) 对总和在某个 $D_0 P$ 得到 $e^{-P}$ 的尾界。在 $2 D_0\le x\le DP$ 取 $k=\lceil D_0P/x\rceil$，前 $k$ 份均 $\ge x$ 且余下总和非负的概率至少 $\tfrac12\Pr(Y\ge x)^k$。所以 $\Pr(Y\ge x)\le e^{-c x}$ 于这段，常数取小即可。更大值由 (4) 处理，小段有界，得 (1)。同理，[大环面正弦回收](readout.md#实相位的回收)中的独立和论证若用 $P'=m\lceil\log(2+m)\rceil$ 份，便可用 $(\mathbb E\sin^{P'}(\theta\sum Y_\alpha/P'))^{1/P'}$ 严格小于一的上极限，不必付切缝费用。

最后 (2)–(3) 的 $P$ 可换成任何满足 $P\ge c m$ 的偶数，只须按 $c$ 调小 (4) 中的 $w$。尚未证明一般可以用固定的阶数替代这枚随尺度增长的矩。
