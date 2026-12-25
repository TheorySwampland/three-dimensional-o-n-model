# 真实分隔带的逐荷下界和虚角总变差

**研究推导，待复核。** 接续[两窗与真实分隔带](../weight/band.md#真实界面)。固定有限 $N\ge3$。这里给出同时决定临界虚角、逐荷指数及其幂次前因子的估计。用的是零场条件角核，保留真实无钉扎边界。不需要先取高斯极限，不用振幅正关联。临界格点上的虚角总变差上界仍未达到排除 Wick 所需的量级。

## 有限图结论

在同一零场有限铁磁球面图上用 $F_0,C_1,F_1,\dots,C_m,F_m$ 和真实形状 $\mathcal S$。即给定每个 $F_i$ 上自旋模去第一、二色平面的一次整体旋转后的全部资料。各带相对角增量此时独立，密度为 $p_j$。角密度都相对于归一化 Haar 测度 $D\theta=d\theta/(2\pi)$。写
$$
  p=p_1*\cdots*p_m,\qquad p_j[q]=\int e^{\mathrm i q\theta}p_j(\theta)D\theta,
 \quad B_q=\mathbb E\prod_j|p_j[q]|,\qquad
 A(u)=\mathbb E\int |p(\theta+\mathrm i u)|D\theta .
$$
角核是周期整函数，有限图上分母有正下界。改变各块基准只平移角变量。$A(u)$ 是两端相对角作虚移位以后，在保留形状资料下的复测度总变差。也可取 $m=1$，把整个间隙一次积分掉。此时它恰为两端联合边缘密度把右端整体虚转后的总变差。若只保留两端而忘掉中间形状，以下下界仍成立，直接使用单带情形即可。

取两端分别支持在 $F_0,F_m$ 的非负权磁窗 $X,Y$，读第一、二色，单轴方差各归一成一，各自用同一权读两色。取
$$
 Z=(X_1+\mathrm i X_2)/\sqrt2,\quad W=(Y_1+\mathrm iY_2)/\sqrt2,\quad
 c=\mathbb E Z\bar W=\mathbb E X_1Y_1,\quad
 d=1-\tfrac13\mathbb E\left(\frac{X_1+Y_1}{\sqrt{2+2c}}\right)^4 .
$$
设 $c$ 在 $(0,1)$ 的一个固定紧区间。令
$$
         u_*=\operatorname{arcosh}(1/c),\qquad
         s_*=(1-c^2)^{-1/2}.
$$
存在仅依该紧区间的正常数 $a,\delta$，另有对每个 $\epsilon>0$ 的正常数 $a_\epsilon,\delta_\epsilon$，使得对每个正整数 $q$，
$$
 \boxed{\begin{aligned}
 B_q&\ge a\sqrt q\,e^{-u_* q}
                    &&(q\le\delta/\sqrt d),\\
 B_q&\ge a_\epsilon\sqrt q\,e^{-(u_*+\epsilon)q}
                    &&(q\le\delta_\epsilon/d).
 \end{aligned}}                                                     \tag{1}
$$
更强地，左边可换成两个模至多一、只读各自一枚磁窗的 $q$ 荷函数的相关模，函数见下式 (4)。第二行允许从一个固定的很短实区间选择阻尼参数。

由此得到
$$
 \boxed{\begin{aligned}
   A(u)&\ \ge\ \frac{a}{\sqrt d+u_*-u}
                                &&(0\le u\le u_*),\\
   \log A(u_*+\epsilon)&\ \ge\ a_\epsilon/d
                                &&(0<d\le\delta_\epsilon).
 \end{aligned}}                                                     \tag{2}
$$
作为指数和幂次的对照，若两端读数本身是对应的两对标准实高斯，直接对其四维密度作虚转并积分绝对值，就有
$$
       A_{\rm G}(u)=\frac{1-c^2}{1-c^2\cosh^2 u}\quad(0\le u<u_*),
                    \qquad A_{\rm G}(u)=\infty\quad(u\ge u_*).
$$
这是因为取绝对值将高斯精度矩阵中两块间的 $-cI$ 换成 $-c\cosh(u)I$（都还有公因子 $(1-c^2)^{-1}$）。原格有限图上的 $A(u)$ 总有限，(2) 说明其增长至少要达到什么程度。

## 阻尼磁幂

记
$$
 \begin{aligned}
 D(s)&=(1+s)^2-c^2s^2,\qquad L(s)=c/D(s),\\
 H_q(s)&=\frac1{q!}\mathbb E
       [e^{-s(|Z|^2+|W|^2)}Z^q\bar W^q],\qquad
 P_q(s)=D(s)H_q(s)/L(s)^q .
 \end{aligned}
$$
匹配的高斯律给 $P_q=1$。以下证明在包含实段 $[0,s_*+1]$ 的固定复邻域有
$$
 \boxed{\quad
 |P_q(s)-1|\le C d q^2 e^{C d q^2},\qquad
          P_q(0)\ge e^{-C d q^2}
                    \quad(1\le q\le \delta_0/d).
       \quad}                                                       \tag{3}
$$
第二项是实数下界，并不从第一项的大误差部分推得。先说明如何应用。

取 $s>0$，用
$$
      f_{q,s}(z)=(2es/q)^{q/2} z^q e^{-s|z|^2},\qquad
           \sup|f_{q,s}|=1 .                                       \tag{4}
$$
给定形状后，两端乘积只带总角的 $q$ 次谐波。因此
$$
 \begin{aligned}
 B_q &\ge \big|\mathbb E[f_{q,s}(Z)\overline{f_{q,s}(W)}]\big|
      =(2es/q)^q q! |H_q(s)|\\
     &\asymp \sqrt q\, D(s)^{-1}
                  \left(\frac{2cs}{D(s)}\right)^q |P_q(s)| .
 \end{aligned}
$$
用 Stirling 公式。括号内的最大值恰为 $e^{-u_*}$，在 $s_*$ 取得。若 $q\le\delta/\sqrt d$，由 (3) 可使 $|P_q(s_*)|\ge 1/2$，得 (1) 首行。

为取更大的 $q$，在 $[s_*,s_*+1]$ 上截一小闭段 $J$，使 $2cs/D(s)\ge e^{-u_*-\epsilon/2}$ 于其上。取包含 $[0,s_*+1]$、闭包仍在 (3) 邻域内的长方形，删去 $J$。在零点看该狭缝的调和测度为正。对 $\log|P_q|$ 用两常数定理，(3) 给
$$
              \sup_J |P_q|\ge \exp[-C_\epsilon(1+d q^2)] .
$$
所用调和测度有统一正下界。例如以 $s_*$ 为单位，一开始就可用同一长方形和同一小段，因 $c$ 在固定紧区间，狭缝内点的两侧都是正则边界，调和延拓的正性由强最大原理。缩小 $\delta_\epsilon$，令 $C_\epsilon d q^2\le\epsilon q/2$，得 (1) 次行。

逐荷有 $A(u)\ge e^{u q} B_q$，由周期移线即得。取 (1) 次行中 $\epsilon/2$ 及最大的允许 $q$ 就得 (2) 次行。要在临界值取到 (2) 首行，需一起使用许多荷。换元后有
$$
 |f_{q,s_*}(z)|\le
     \exp[-(\sqrt{2s_*}|z|-\sqrt q)^2/2] ,
$$
用 $\log x\le x-1$。因此 $q=k^2$ 时各函数模的和一致有界。对每个形状，把第 $q$ Fourier 系数的模乘上这两个模长，再乘 $e^{u q}$，上界为两模长之积乘 $\int |p(\theta+\mathrm i u)|D\theta$。相加并取平均，得
$$
     A(u)\gtrsim\sum_{1\le k^2\le\delta/\sqrt d} k e^{-(u_*-u)k^2} .
$$
只用 $(u_*-u)k^2\le1$ 的项，并用 $A(u)\ge1$，即得 (2) 首行。

## 全复源上界

令 $V=(X_1,X_2,Y_1,Y_2)$，协方差矩阵为 $\Sigma$，记
$$
      g(b)=\mathbb E e^{b\cdot V}e^{-b^{\mathsf T}\Sigma b/2},
                  \qquad b\in\mathbb C^4 .
$$
点积按双线性，范数按 Hermite。则
$$
            |g(b)-1|\le C d |b|^4 e^{C d |b|^4}.                   \tag{5}
$$
这里需要复向量，单独知道实轴的压力上界一般不够。先取任意单位**实**向量 $h$。以第三轴为纵轴，用归一和窗在该轴上的磁化作主源，$h\cdot V$ 为正交的实扰动。各格点扰动强度至多是主窗权固定倍。故[锥内矩阵与复变量](../response/ising.md#锥内矩阵与复变量)在 $x=0$ 的同一行列式证明给出
$$
                 |g(t h)|\le e^{C d |t|^4}\qquad(t\in\mathbb C).
$$
具体地用该文 (3) 证明中 $\log|1+z|$ 的三次展开上界时 $t$ 可以是复数，四次余项由主源给出的 Schatten 四次和控制。主窗正特征向量的逐点赋权见[两窗实场](../report/xy.md#实场给出的有限图尺度)。

把 $g$ 在零点的第 $n$ 次齐次项记为 $g_n$。常数项一，一至三次项零。对 $n\ge4$，在半径 $(n/(4Cd))^{1/4}$ 的圆上作 Cauchy 估计，得 $|g_n(h)|\le(C'd/n)^{n/4}$。实极化后每个单位实向量列所对应的对称多线性型至多多付 $n^n/n!$，再分实虚部多付 $2^n$。故 $|g_n(b)|\le(C''d|b|^4/n)^{n/4}$。按模四分组求和，得 (5)。

## 高斯积分与系数提取

置 $l=(1,\mathrm i,1,-\mathrm i)/\sqrt2$，令
$$
    U_s(a)=\mathbb E e^{-s V^{\mathsf T}V/2+a l\cdot V}.
$$
共同旋转使 $[a^{2q}]U_s=H_q(s)/q!$。我们证明在上述复邻域及 $d(1+|a|)^2\le c_0$ 内有
$$
       |D(s)e^{-L(s)a^2} U_s(a)-1|
            \le C d(1+|a|)^4 e^{C d(1+|a|)^4}.                     \tag{6}
$$
取 $s$ 的任一平方根，将阻尼写为标准四维高斯特征函数，在积分中把自旋配分写成高斯指数乘 $g$。置 $B=I+s\Sigma$，则
$$
 \begin{aligned}
 U_s(a)
   &=\int e^{-\xi^{\mathsf T}\xi/2+
              (al+\mathrm i\sqrt s\,\xi)^{\mathsf T}\Sigma
                 (al+\mathrm i\sqrt s\,\xi)/2}
                     g(al+\mathrm i\sqrt s\,\xi)\frac{d\xi}{(2\pi)^2}\\
   &= e^{L(s)a^2}
       \int e^{-\xi^{\mathsf T}B\xi/2}
           g(B^{-1}al+\mathrm i\sqrt s\,\xi)\frac{d\xi}{(2\pi)^2}.
 \end{aligned}
$$
第二式平移积分面 $\mathrm i\sqrt s\, B^{-1}\Sigma al$。每图自旋有界，移动时在乘回 $g$ 后是高斯乘指数型整函数，逐坐标移线合法。用到 $\det B=D(s)^2$ 及 $l^{\mathsf T}\Sigma B^{-1}l/2=L(s)$。缩小复邻域使 $\Re B$ 有统一正下界且 $D,L$ 的模上下有界离零。末式以 $1$ 代 $g$ 后积分等于 $1/D(s)$。

在 $|\xi|\le b_0/\sqrt d$ 用 (5)。取 $b_0$ 足够小，使指数中的 $C d|\xi|^4$ 可由高斯吸收，误差即为 (6) 右侧的量级。外部须改用二次界。实线性读数由各单色 Lee–Yang 次高斯界及 Hölder 有 $\mathbb E e^{h\cdot V}\le e^{C|h|^2}$ 于实 $h$。将 $g$ 定义代回，利用
$$
       \Re[-\xi^{\mathsf T}B\xi/2-
          (B^{-1}al+\mathrm i\sqrt s\,\xi)^{\mathsf T}
                    \Sigma(B^{-1}al+\mathrm i\sqrt s\,\xi)/2]
       \le -|\xi|^2/2+C|a|\,|\xi|+C|a|^2 ,
$$
且源的实部至多 $C|a|+|\Im\sqrt{s}|\,|\xi|$。再缩复邻域使 $|\Im\sqrt{s}|$ 一致小，实际被积函数的模至多 $e^{-|\xi|^2/4+C'|a|^2}$。取 $c_0$ 相对 $b_0$ 足够小，外部积分为 $O(e^{-c'/d})$，得到 (6)。

对 $U_s(a)-e^{L(s)a^2}/D(s)$ 在 $|a|=\sqrt{q/|L(s)|}$ 取 $2q$ 阶系数。缩小 $\delta_0$ 即满足 (6) 的范围。圆上不能把 $|e^{L(s)a^2}|$ 换为最大值，否则会多付 $\sqrt q$。其圆平均至多 $Ce^q/\sqrt q$，由余弦离最大值的二次下降即得。故
$$
   |P_q(s)-1|\le C\frac{q!e^q}{q^q\sqrt q}\, d q^2 e^{C d q^2} .
$$
这证明 (3) 的第一项。

## 在无阻尼处保留正底

由[独立正负荷源](../../../continuity/cone-source.md#两个独立荷源及定向作用)，$U_0(a)=\prod_j(1+\lambda_j a^2)$，$\lambda_j\ge0$。事实上 $Z$ 与 $\bar W$ 分别使用一类非负窗，故右半平面无零，偶性给全部零点纯虚，有限图有界性给指数型，按相反根成对分解。于是
$$
               \sum_j\lambda_j=c,\qquad
                    \sum_j\lambda_j^2\le C d .
$$
第二式由 (5) 沿 $b=al$ 的四次系数得到。置 $r_j=\lambda_j/c$，$S=\sum r_j^2$。$P_q(0)=q! e_q(r)$ 是按 $r$ 独立抽 $q$ 次都互异的概率，$e_q$ 为初等对称函数。给定前 $k$ 次互异，各编号的入选概率为 $\gamma_j=r_j e_{k-1}(r_{\ne j})/e_k(r)$。比值 $\gamma_j/r_j$ 随 $r_j>0$ 递减，两编号去掉后直接相减即可。因此按概率 $r$ 取反序协方差，
$$
          \sum_j r_j\gamma_j
           \le \left(\sum_j r_j^2\right)\sum_j\gamma_j=k S .
$$
左侧是下一次重复的概率。只需 $qS\le1/2$，逐步相乘至少为 $e^{-q^2 S}$，遂得 (3) 余下结论。

## 回到真实角信息与格点

令 $I(p)=\int (p')^2/p\,D\theta$。对 $0<u\le C_0$ 有
$$
          \mathbb E I(p)\le C u^{-2} A(u),\qquad
                \mathbb E I(p)=A''(0).                             \tag{7}
$$
第二式在每张有限图直接展开复模并用 $\int p''=0$。第一式由 $p\ge0$，在 $\theta$ 沿下降方向取步长至多 $u/4$ 用二次 Taylor 上界，得到
$$
      (p')^2/p\le C\left(u^{-2}p+
                 \sup_{|h|\le u/4}|p''(\theta+h)|\right).
$$
确实若 $|p'|$ 除以该二阶上界不超过 $u/4$，取此商为步长，否则取 $u/4$。由解析函数的局部积分估计，最后的上确界至多 $C u^{-4}\int_{|z-\theta|\le u}|p(z)|\,d^2z$，在角上积分并利用 $\int|p(\theta+\mathrm i v)|D\theta$ 关于 $v$ 偶且凸即得。凸性由模的次调和性及周期性。多带时 (7) 控制总角信息，未将其与各带信息的调和组合等同。

格上取任何实函数 $\psi$，在 $F_0$ 取零、$F_m$ 取一，各中间 $F_j$ 上为常数。令 $P$ 为旋转平面投影。则有完全实的上界
$$
  A(u)\le\mathbb E\exp\left\{
     \sum_{e=il}J_e[\cosh(u(\psi_i-\psi_l))-1]\,(Ps_i)\cdot(Ps_l)
                        \right\}.                                  \tag{8}
$$
把总角虚移分给各角增量，虚移量为相邻常数差乘 $u$，由周期卷积移线。各带内相应按 $\mathrm i u\psi_i$ 移动每点的平面辐角积分，先固定各点半径。对移动后的边权乘积取模，只有平面内点积多出 $\cosh$ 因子。还原全部真实角积分与形状边缘就得到 (8)。在 (8) 之前保留各带的积分再取模，可保留相位抵消。

采用[临界阈值、周期态和体窗单位](../weight/README.md#临界设定与量词)，取两枚非负光滑体窗以同心方壳分离，沿两窗的归一相关有正下界且离一有间隔的子列。每个尺度取充分大的偶周期图。若在这样的序列能使 $A(u_*)$ 一致有界，或某个固定 $\epsilon>0$ 下 $\log A(u_*+\epsilon)$ 一致有界，就由 (2) 及单窗四阶判据排除 W。角核取真实形状，既未指定同向边界，也未用可积二荷纪录。对于宏观宽度的分隔带，把 $\psi$ 线性铺开再将 (8) 的各点积以一代替，仍只给 $\log A(u)\lesssim_u R$。由 (1) 还可只在一串越来越大的指定整数荷上寻找严格快于 $e^{-u_* q}$ 的衰减，须同时保证 $q$ 在所用的亏损范围内。这些临界估计均未得，故未由此排除四点 Wick。
