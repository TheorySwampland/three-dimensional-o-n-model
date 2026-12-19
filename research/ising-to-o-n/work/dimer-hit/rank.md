# 任意分量的秩一压力与四点判据

取任意 $2\le N<\infty$，有限零场铁磁球面图上的一个非负非零测试 $f$。将 $M=\sum_i f_i s_i$ 定标至 $\mathbb E (M^1)^2=1$。同样允许固定有限窗上的局部极限。写
$$
 d=-\kappa_4(M^1)/3,\quad
 \psi(h)=h^2/2-\log\mathbb E e^{hM^1},\qquad \psi(T)=1,\quad T>0,
$$
$$
 A(t)=\mathbb E e^{t|M|^2/2},\qquad
 B(q)=\mathbb E e^{q M\cdot M'},
$$
$M'$ 取独立同律。$d$ 是[四点刚性](rigidity.md)的 $d(f)$。本页的双层耦合只保留一个空间模式，全部 $N$ 个内部坐标均参与。没有声称把 $M\cdot M'$ 换成局部竖边和后仍有同样结论。

## 实场尺度

由[单点割证明](pin.md#秩一割的自由子图比较)的实场比较，
$$
 Q(h)=\frac{\psi'(h)}h
     =1-\frac{\mathbb E_h M^1}{h}
$$
在 $h>0$ 非减且属于 $[0,1]$，其中 $\mathbb E_h$ 是施加 $h M^1$ 后的期望。$Q(0)=0$ 取连续值。因而 $\psi(h)/h^2$ 也非减。有限窗有界性给出 $T$ 的存在性，且 $T\ge\sqrt2$，过水平一时严格递增。特别
$$
 \psi(h)\le h^2/T^2\quad(0\le h\le T),\qquad
 \psi(h)\ge h^2/T^2\quad(h\ge T).
 \tag{1}
$$
还有不借助零点定理的有限图下界，
$$
 \boxed{
 \psi(h)\ge c\,\frac{d}{\log^2(e/d)}\min(h^4,h^2),
 \qquad T\le C\frac{\log(e/d)}{\sqrt d}.
 }
 \tag{2}
$$
$d>0$ 由[三条同窗腿下界](rigidity.md#三条同窗腿的增强)，且 $d\le1$。

为证 (2)，由次高斯估计 $\mathbb E e^{tM^1}\le e^{t^2/2}$，原点附近的复矩母函数及固定阶导数一致有界。在充分小的固定复圆盘内，矩母函数离一至多 $1/2$。因 $Q$ 为偶函数，$R(x)=Q(\sqrt x)$ 在 $|x|\le2a$ 解析且一致有界，$a>0$ 可取绝对常数。并且 $R(0)=0$、$R'(0)=d/2$。对 $0<x\le a$，其 $n$ 次 Taylor 多项式在 $[0,x]$ 上由 $R(x)+C x 2^{-n}$ 控制，来自单调性及 Cauchy 系数界。用区间端点 Markov 多项式不等式，
$$
 d/2\le(2n^2/x)(R(x)+C x 2^{-n}) .
$$
取 $n=\lceil C_0\log(e/d)\rceil$，$C_0$ 足够大，即得 $R(x)\ge cdx/\log^2(e/d)$。积分 $\psi'=hQ(h)$，再用 $\psi(h)/h^2$ 单调性给出 (2)。

## 有限图压力比较

有
$$
 \boxed{ B(1)\asymp_N A(1)\asymp_N T^N . }                            \tag{3}
$$
固定 $0<q<1$，记
$$
 D_1(q)=-\tfrac N2\log(1-q^2)-\log A(q^2),\qquad
 D_2(q)=-\tfrac N2\log(1-q^2)-\log B(q).
$$
则
$$
 c_{N,q}\frac{d}{\log^2(e/d)}\le D_1(q)\le D_2(q)\le2D_1(q)
 \le C_{N,q}T^{-2},
 \qquad D_1(q)\ge c_{N,q}\exp(-C_{N,q}T^2).
 \tag{4}
$$

确实，由单轴次高斯和旋转不变性，条件在原 $M$ 上给 $B(q)\le A(q^2)$。反向使用[指数内积](subtraction.md#指数内积的测试)，即在核 $e^{q x\cdot y}$ 下对原律与标准高斯律用 Cauchy–Schwarz，得到
$A(q^2)^2\le B(q)(1-q^2)^{-N/2}$。单层的高斯辅助积分给
$$
 e^{-D_1(q)}
 =\mathbb E_Z e^{-\psi(q|Z|/\sqrt{1-q^2})},\qquad
 Z\sim\mathcal N(0,I_N).
$$
用 (2) 并保留自变量在 $[1,2]$ 的事件可得首个下界。保留自变量在 $[T,2T]$ 上的事件，用 (1) 即得最后的下界。上界由 $1-e^{-\psi(h)}\le h^2/T^2$ 及左侧期望有一致正下界给出。

在极点，$A(1)=(2\pi)^{-N/2}\int e^{-\psi(|h|)}\,dh$，由 (1) 给出 (3) 的单层式。对双层，记独立两份都按向量场 $h$ 倾斜的期望为 $\mathbb E_{h,h}$。由[秩一辅助场公式](crossover.md#秩一倾斜的辅助场)，
$$
 B(1)=\pi^{-N/2}\int e^{-2\psi(|h|)}
       \mathbb E_{h,h}e^{-|M-M'|^2/4}\,dh.
$$
在 $h$ 方向的单层方差至多 $\mathbb E_{|h|}M^1/|h|\le1$，其余方向方差等于这个比值，由 Ward 等式和协方差支配得到。Jensen 使积分中的期望至少为 $e^{-N/2}$，故双层亦有 (3)。

## 双侧窗口的主项

给定 $T\to\infty$ 的一列，抽取使 $e^{-\psi(T r)}\to L(r)$ 在 $r>0$ 几乎处处成立的子列，存在性由单调性。由 (1)，$r<1$ 时 $L(r)\ge e^{-r^2}$，$r>1$ 时 $L(r)\le e^{-r^2}$。对每个固定 $s<2$，
$$
 \boxed{
 \begin{aligned}
 T^{-N} A(1+s/T^2)
   &\to (2\pi)^{-N/2}\int_{\mathbb R^N} e^{s|u|^2/2}L(|u|)\,du,\\
 T^{-N} B(1+s/T^2)
   &\to (2\pi)^{-N/2}\int_{\mathbb R^N} e^{s|u|^2}L(|u|)^2\,du .
 \end{aligned}}
 \tag{5}
$$
在 $e^{M\cdot M'}/B(1)$ 的倾斜下，
$$
 (M/T,M'/T)\Longrightarrow(u,u),\qquad
 u\sim L(|u|)^2\,du\bigg/\int_{\mathbb R^N} L(|w|)^2\,dw .
 \tag{6}
$$

写 $t=1+s/T^2$，充分大时为正。在普通单层积分及上述双层积分中将实际实场取为 $Tu$，则
$$
 \begin{aligned}
 T^{-N} A(t)&=(2\pi t)^{-N/2}\int
     e^{s|u|^2/(2t)-\psi(T|u|)}\,du,\\
 T^{-N} B(t)&=(\pi t)^{-N/2}\int
     e^{s|u|^2/t-2\psi(T|u|)}
        \mathbb E_{Tu,Tu}e^{-t|M-M'|^2/4}\,du.
 \end{aligned}
$$
当 $|u|>0$ 是 $L$ 的连续收敛点且 $L(|u|)>0$ 时，对任意固定向量 $b$，
$$
 \mathbb E_{Tu} e^{b\cdot(M-Tu)}
 =e^{|b|^2/2}\exp\!\big(\psi(T|u|)-\psi(|Tu+b|)\big)
 \longrightarrow e^{|b|^2/2}.
$$
最后一步只用单调函数在连续点附近的夹逼。两份中心化向量因此趋于独立标准高斯，积分中的差模式期望趋于 $2^{-N/2}$。在 $L=0$ 的收敛点，完整被积函数趋零。由 (1) 及 $s<2$ 有统一可积的高斯尾。支配收敛证明 (5)，第二式插入有界连续测试即得 (6)。这一步只用于最高模式自身，不需[全局部读数的强场估计](transverse.md)。

## 临界场的接口

沿[任意分量端点](../continuity/endpoint.md)中的收敛序列，取任何固定非负非零光滑紧支窗，以该窗单分量方差一为单位。则下列条件等价：

* 全向量场的弱极限是高斯场。
* $d\to0$。
* $T\to\infty$。
* $B(1)\to\infty$。
* 对任一固定 $0<q<1$，$D_2(q)\to0$。

前两项由[四点刚性](rigidity.md)等价。若极限高斯，则由一致次高斯性，$M^1$ 的矩母函数在每个固定实数处趋于标准高斯值，故 $T\to\infty$。反向见 (2)，其它各项用 (3)、(4)。无须假设二点平方尾紧，因为这里没有把其它空间模式纳入耦合。该判据尚未确定临界时 $B(1)$ 是否一致有界。

## 每个格点的实场偏差

(2) 还有逐点版本。仍取 $G_{ff}=1$，令 $a_i=G_{if}$、$r_i=U(ff|fi)$，$m_i(h)=\mathbb E_h s_i^1$。若 $a_i>0$，则
$$
 \boxed{
 a_i-\frac{m_i(h)}h
 \ge c\min(h^2,1)\,\frac{r_i}{\log^2(e a_i/r_i)}
 \ge c_N\min(h^2,1)\,\frac{a_i^3}{\log^2(e/a_i)}\quad(h>0).
 }
 \tag{7}
$$
由[三腿下界](rigidity.md#三条同窗腿的增强)及 $W_{ff|fi}\ge0$，有 $2N a_i^3/(N+2)\le r_i\le a_i$。按[单点割证明](pin.md#秩一割的自由子图比较)，
$Q_i(h)=1-m_i(h)/(h a_i)$ 在正轴非减且非负。在零附近用球面正配对展开得到
$$
 |\mathbb E[s_i^1 e^{zM^1}]|
 \le\mathbb E[s_i^1 e^{|z|M^1}]\le |z|a_i e^{|z|^2/2}.
$$
因此 $Q_i(\sqrt x)$ 在固定小复圆盘一致有界，不因 $a_i$ 趋零而改变；其原点导数为 $r_i/(2a_i)$。将 (2) 的实区间多项式证明中的 $d$ 换成 $r_i/a_i$ 即得第一式，再用三腿下界得到第二式。$a_i=0$ 时右端可取零，此时无场响应以及全部正向响应都为零。

上述对数还可略微改进。令
$$
 \mathcal L(\delta)=\frac{\log(e/\delta)}
                         {\log(e+\log(e/\delta))},\qquad 0<\delta\le1 .
$$
在 (2)、(4) 中可用 $\mathcal L(d)$ 替代 $\log(e/d)$，在 (7) 的首个下界中相应使用 $\mathcal L(r_i/a_i)$。事实上先给 $Q_i(\sqrt x)$ 或 $Q(\sqrt x)$ 乘 $Z(\sqrt x)=\mathbb E e^{\sqrt x M^1}$。实正轴上乘积仍非负、非减，零点及原点一阶导数不变。新函数在整个复 $x$ 平面解析且绝对值至多 $2e^{|x|/2}$，由前面的正配对估计和偶性得到。对 $0<x\le1$，$n$ 次 Taylor 截断误差至多 $C x(C/n)^n$，只需在半径 $2n$ 上用 Cauchy 公式。故对原点导数 $\delta/2$ 取 $n=\lceil C_0\mathcal L(\delta)\rceil$ 已使误差的 Markov 代价至多 $\delta/4$。最后除去实轴的 $Z(\sqrt x)\le e^{1/2}$，即得改进。
