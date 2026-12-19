# 整段正场的可积谱亏损

采用[整段齐次场](fieldrange.md)的三维最近邻 XY、$\beta=\beta_\chi$、全格自由极限及真实自由侧壁转移。写 $A(h)=hM(h)=h^2\chi_h$。对 $L\ge2$，用 $A(h)=L^{-3}$ 唯一选定 $h=h(L)$。以 $\mathcal S_h(v)=\chi_h\pi_h\{E\le v\}$ 记正场横向轴谱中质量不超过 $v$ 的磁化率。定义
$$
 d(L)=\sup_{0<\delta\le1}
 \frac{\delta}{\log(2L)}
 \log_+\left(\frac{L}{\max\{1,\mathcal S_{h(L)}(\delta/L)\}}\right).
$$
其中 $\log_+(x)=\max\{0,\log x\}$。有 $0\le d(L)\le1$。为区分两种信息，$m(h)$ 表示同一谱的质量下缘，有
$d(L)\ge \tfrac12\min\{1,L m(h(L))\}$
（从下方取 $\delta\uparrow\min\{1,Lm\}$）。即使 $m$ 极小，只要某个窗口内的谱权太少，$d$ 仍会检测到。

## 与纪录的比较

设 $T=\mathcal T_R=\max_{j\le R}\mathcal T_j$ 为充分大的纪录。对**所有** $\max(2,R/T)\le L\le R$，
$$
 \boxed{\qquad d(L)\le C\left(\frac{L}{R}+\sqrt{\frac{R}{TL}}\right).\qquad}     \tag{1}
$$
特别地，对每个 $b\ge0$ 有
$$
 \boxed{\qquad
 \int_{\max(2,e^b R/T)}^{e^{-b}R} d(L)\,\frac{dL}{L}\le C e^{-b/2}.
 \qquad}                                                            \tag{2}
$$
空区间按零计。常数只依赖临界模型，同时对全部窗口宽度和场值一致。不需要二阶矩体积上界或二点函数的附加幂律。与[整段场的式 (2)](fieldrange.md)相比，这里把除去两端的长度与亏损的关系定量化，允许两端只各去掉固定对数长度。整段积分即使在纪录发散时也有固定上界。

## 证明

记 $r=R/L\in[1,T]$，$f=1/r+\sqrt{r/T}$。只需处理 $L$ 充分大，否则均摊角差给 $T\le C R$，故 $f\ge c/\sqrt L$ 已够。固定任意 $0<\delta\le1$，可设 $\delta\ge C_0 f$，否则 $d$ 的该项至多 $C_0 f$。下文 $C_0$ 取充分大的固定常数。

当 $h\le h_*=\sqrt T/R^2$ 时，[可调质量窗 (3)](fieldrange.md)给所有 $a\ge1$ 同时有
$$
 \mathcal S_h\left(\frac{C_1}{R}(1+U/a)\sqrt{1+r^3/T}\right)\ge cR e^{-C_2 a},
 \qquad U=1+\log(h_*/h).
$$
这里 $U\le C\log(2L)$，因为 $h\ge A=L^{-3}$，且 $h_*\le1$。取
$$
 a=1+2 C_1 U f/\delta .
$$
因 $\sqrt{1+r^3/T}/r\le f$，上式的谱窗至多 $\delta/L$。于是
$$
 \log_+\frac{L}{\max\{1,\mathcal S_h(\delta/L)\}}
 \le [C_3-\log r+C_4 U f/\delta]_+.
$$
常数项不能简单除以 $\log(2L)$ 后留下。若 $r\ge e^{C_3}$，它与 $-\log r$ 的和非正。若 $r< e^{C_3}$，则 $f\ge e^{-C_3}$，直接用 $d\le1$。这就给出小场支。

当 $h>h_*$ 时，[单频率下界 (1)](frequency.md)给 $A\xi^2/R^2\ge c T/R^3$，故
$$
 \xi\ge cL\sqrt{T/r}.
$$
质量大于 $\delta/L$ 的几何分量，其半二阶矩至多 $L^2/\delta^2\le \xi^2/2$，末步用 $\delta\ge C_0\sqrt{r/T}$。重用[大场的整层估计 (4) 和其后推导](fieldrange.md)，将对数换为 $\log(2L)$ 即得
$$
 \mathcal S_h(\delta/L)\ge c\,\xi/\log(2L)
 \ge c\, L\sqrt{T/r}/\log(2L).
$$
对数替换是因为 $1/m\le C\chi_h\le C/h\le C L^3$。临界性用于该整层估计中的自由态红外界以及 $\chi_h,\xi\to\infty$，大场支这里只与 $h_*$ 比较，$L$ 充分大时 $h$ 本身仍然充分小。因此
$$
 \frac{\delta}{\log(2L)}
 \log_+\frac{L}{\max\{1,\mathcal S_h(\delta/L)\}}
 \le \frac{\delta}{\log(2L)}
       \log_+\left(C\sqrt{r/T}\log(2L)\right)
 \le C\sqrt{r/T}.
$$
取上确界即得 (1)。所有谱操作先逐个固定 $h$，没有对不同场下的谱投影作单调性假设。

为说明 (2) 的可测性，$\pi_h$ 在变量 $p=e^{-E}\in[0,1]$ 上弱连续。事实上 $\chi_h^{-1}\sum_{x_1=j}K_h(x)$ 是 $[(1-p)/(1+p)]\,d\pi_h$ 的第 $|j|$ 阶矩，随 $h$ 连续，来自正场局部矩连续及[正场紧区间的一致衰减](../lee/screen.md)。这些矩决定 $[0,1)$ 上的测度，剩余点 $1$ 的质量由总量确定。由紧性与矩唯一性即有弱连续性。因此移动的闭区间质量可测，定义 $d$ 时从下方逼近 $\delta$ 可将上确界只取有理数，因为缩小窗口不会增大 $\mathcal S$。最后对 (1) 两项沿 $dL/L$ 直接积分得到 (2)。

这个结论仍允许 $d(L)$ 在很长的区间中持续接近零。尚缺排除这种现象的临界格点下界。
