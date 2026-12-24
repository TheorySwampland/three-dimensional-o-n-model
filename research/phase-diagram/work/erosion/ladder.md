# 一条真键的角流平方不能在一般图上再提一份磁关联

[单荷通量判据](../../../ising-to-o-n/work/xy-threshold/profile.md#同一壳上的放大要求)需要在平方角流与能量响应的比较中保留一份远距自旋二点。本页给出一般图逐项比较的反例。仅用零场两体 XY 铁磁，图可取正方格的子图，所有存在的边取同一个耦合。推导待复核。

## 结论

记 $C_{ab}=\cos(\theta_a-\theta_b)$，$S_{ab}=\sin(\theta_a-\theta_b)$，$G(a,b)=\langle C_{ab}\rangle$。在 $G(a,b)>0$ 时，取一条有向真键 $e=uv$，令
$$
 j_e(a,b)=\frac{\langle S_e S_{ab}\rangle}{G(a,b)},\quad
 b_e(a,b)=\frac{\operatorname{Cov}(C_e,C_{ab})}{G(a,b)},\quad
 P_e(a,b)=\frac{G(a,u)G(b,v)+G(a,v)G(b,u)}{G(a,b)}.
$$
固定任意 $\delta>0$。存在固定的 $J>0$，在一列等耦合 $J$ 的有限自由图上，下列两个比值都可以任意大，
$$
 \frac{j_e(a,b)^2}{b_e(a,b)\,G(a,u)^\delta},
 \qquad
 \frac{j_e(a,b)^2}{b_e(a,b)\,P_e(a,b)^\delta}.                        \tag{1}
$$
甚至可以先取同一条无限长的细分梯子，再将 $b$ 送往一端。$a$ 与 $e$ 之间隔 $n$ 列时，两商的下界都随 $n$ 指数增长。若只考虑第二式，还可以把 $ab$ 也选为一条真键。

这排除了只靠一般有限图或任意标号重图逐项给出 (1) 的一致上界，包括随距离只损失对数幂的上界。梯子是窄条，所取 $J$ 大，且三点的次序为 $e,a,b$。因此没有否定三维全格、求和后或必须跨过分离割的比较。

## 细分梯子的传递算子

梯子每列有上、下两个主点。每条横档、每条相邻列的同侧连边都用 $L$ 步的路实现，内部点度二且不同路内部不交。这只须把方格间距改为 $L$ 后保留这些线段上的单位步。每条单位步取强度 $J=KL$。先取 $K$ 足够大，再取有限整数 $L$ 足够大，二者均与梯长无关。

单条 $L$ 步路的两个主点之间的角权是 $e^{KL\cos s}$ 的 $L$ 重圆卷积。除以正常数后记为 $F_{K,L}(s)$。可以选常数使固定 $K$ 时
$$
 F_{K,L}\longrightarrow F_K,\qquad
 F_K(s)=\sum_{j\in\mathbb Z}\exp[-K(s+2\pi j)^2/2]                       \tag{2}
$$
在 $C^1$ 收敛。为说明这一点，记 $I_m(t)$ 为 $e^{t\cos s}$ 相对 Haar 概率的第 $m$ 个 Fourier 系数，$a_m(t)=I_m(t)/I_0(t)$。取 $F_{K,L}$ 的零阶系数与 $F_K$ 相同，则归一系数为 $a_m(KL)^L$。固定 $m$ 时 $t(1-a_m(t))\to m^2/2$，可在 $[-\pi,\pi]$ 内把角乘 $\sqrt t$，用 $1-\cos s\ge 2s^2/\pi^2$ 支配再取极限。又
$$
 I_m(t)^2-I_{m-1}(t)I_{m+1}(t)
   =\int I_{2m}(2t\cos r)(1-\cos(2r))\,\frac{dr}{2\pi}\ge0.
$$
这是两角取和差后的公式，$I_{2m}$ 的幂级数全为偶次非负项。故 $a_m(KL)^L\le a_1(KL)^{L|m|}\le e^{-|m|/(4K)}$ 对充分大的 $L$ 成立，逐项极限 $e^{-m^2/(2K)}$ 正是 (2) 的归一 Fourier 系数。由此得 $C^1$ 收敛。

令主点的相对角 $s=\theta_{\rm top}-\theta_{\rm bottom}\in[-\pi,\pi)$，公共角 $r=\theta_{\rm bottom}+s/2$ 对 $2\pi$ 取模。测度是两个 Haar 概率的积。写 $F=F_{K,L}$ 或 $F_K$，两列间取实对称核
$$
 T((r,s),(r',s'))=
 \sqrt{F(s)F(s')}\,
 F\big(r-r'+(s-s')/2\big)
 F\big(r-r'-(s-s')/2\big).
$$
这是把横档权均分给左右的传递核。它是紧的正半定算子，因为两横路的 Fourier 系数非负。核处处严格正，首特征值 $\lambda_0$ 简单，归一首向量可取严格正。也可直接对极大 Rayleigh 商先取绝对值，严格正性排除有变号的首向量。故首向量只依赖 $s$ 且为偶函数，记作 $g$。由核的对称性，荷 $p$ 的子空间 $e^{\mathrm i p r} f(s)$ 不变，限制后的实核 $T_p$ 还保持 $s$ 的奇偶性。以下需要

* $T_0$ 在奇子空间的首特征值 $\lambda_o$ 和归一首向量 $g_o$，
* $T_0$ 在偶子空间正交于 $g$ 时的首特征值 $\lambda_e$，
* $T_1$ 在全空间的首特征值 $\lambda_c$ 和归一首向量 $g_c$。

令 $r_i=\lambda_i/\lambda_0$，$i=o,e,c$。下面证明对充分大的 $K,L$，这些首值均简单，$g_c$ 可取实偶，且
$$
 0<r_o,r_e,r_c<1,\qquad
 \boxed{\quad r_o^2>r_e r_c^{\delta}.\quad}                            \tag{3}
$$

## 热核极限中的奇偶谱

先看 $F=F_K$。把两条横路的绕数之差记为 $m$，对公共角做一个 Fourier 积分，就有
$$
 T_p(s,s')=\frac{\sqrt\pi}{2\pi\sqrt K} e^{-p^2/(4K)}
 \sqrt{F_K(s)F_K(s')}
 \sum_{m\in\mathbb Z}(-1)^{pm}\exp[-K(s-s'+2\pi m)^2/4].
$$
确实两个绕数 $j,k$ 的公共角中心平移 $\pi(j+k)$，当 $j-k=m$ 固定后，它们拼出实轴上的高斯积分，留下 $(-1)^{pm}$。在 $L^2(ds/(2\pi))$ 上作酉缩放 $x=\sqrt K s$ 至 $L^2(dx)$，区间外补零。除去整体常数 $\sqrt\pi e^{-p^2/(4K)}/(4\pi^2 K)$，所得核在 Hilbert–Schmidt 范数下与
$$
       T_*(x,y)=\exp[-(x^2+y^2+(x-y)^2)/4]
$$
相差 $O(e^{-cK})$，其中 $c>0$，只需 $p=0,1$。事实上在 $|x|,|y|\le\pi\sqrt K/3$ 内，所有非零绕数相对零次项的总和是 $O(e^{-cK})$。余下区域用 $\sqrt{F_K(x/\sqrt K)}\le C e^{-x^2/4}$ 和最后一列高斯和有界，积分高斯尾即可。

设 $\alpha=\sqrt3/2$，$t=(2+\sqrt3)^{-1}$，$\lambda_*=\sqrt{2\pi/(1+\alpha)}$。核 $T_*$ 的第 $m$ 个特征值为 $\lambda_*t^m$，首项 $m=0$。事实上它把 $x^m e^{-\alpha x^2/2}$ 映为同一高斯乘次数 $m$ 的多项式，首项系数为 $\lambda_*[2(1+\alpha)]^{-m}$，这是直接配方所得。自伴性给出按次数正交化后的特征向量，奇偶性为 $(-1)^m$。多项式乘这个高斯稠密，因为与全部这些函数正交的 $L^2$ 函数乘高斯后，其整 Laplace 变换在零点的各阶导数全为零。前两支归一特征向量可取 $g_*(x)=c_0 e^{-\alpha x^2/2}$ 和 $g_{o,*}(x)=c_1 x e^{-\alpha x^2/2}$，$c_0,c_1>0$。

由极小极大原理及这些固定谱隙，
$$
 r_o=t+O(e^{-cK}),\qquad r_e=t^2+O(e^{-cK}),\qquad
 r_c=e^{-1/(4K)}(1+O(e^{-cK})).
$$
相应的归一特征向量 $g,g_c,g_o$ 选符号后，在上述缩放中分别距 $g_*,g_*,g_{o,*}$ 为 $O(e^{-cK})$。这可以把近似特征方程正交投影到对应极限特征向量的补空间，用谱隙除去误差得到。$g_c$ 的奇偶由与 $g_*$ 的内积非零确定。因 $1-e^{-\delta/(4K)}\sim\delta/(4K)$，(3) 对 (2) 的极限算子严格成立。固定这样的 $K$，由 (2) 的一致收敛，有限 $L$ 的各列核在算子范数下趋于此极限，故对充分大 $L$ 上述简单性、奇偶性及严格不等式都保留。

## 真键有非零的奇投影

取横档最上方的单位步 $e$，由上向下。给定两个主点后，其 $S_e$ 的均值是
$$
       U(s)=-\frac{1}{KL}\,\partial_s\log F_{K,L}(s).
$$
只微分上方端点即可。$U$ 为奇，$C_e$ 的条件均值 $V$ 为偶，$|V|\le1$。需要的三个内积是
$$
       \langle U g,g_o\rangle\ne0,\quad
       \langle g_o,\sin(s/2)g_c\rangle\ne0,\quad
       b_0:=\langle g,\cos(s/2)g_c\rangle\ne0 .                      \tag{4}
$$
后两式先看热核情形。第二式乘 $\sqrt K$ 后极限为 $\langle g_{o,*},x g_*\rangle/2>0$，第三式趋一。第一式把 $U$ 换为 $-(\partial_s\log F_K)/\sqrt K$，在缩放下该乘子趋于 $x$，整个区间上模长至多为 $C\sqrt K$。前者见非零绕数相对误差，后者由高斯和逐项求导、按最近的绕数作比较得到。因此特征向量的指数小误差可忽略，内积趋于 $\langle xg_*,g_{o,*}\rangle>0$。固定 $K$ 足够大，由 (2) 把乘子传回 $\sqrt K L U$，常数非零。由此 (4) 与 (3) 可以同时实现。

## 先送去一枚远端

令列号取整数。先在每端带 $\sqrt F$ 的自由长梯子上固定要测的列，再令两端分别离开。正首特征值简单，故所得有限列读数等于把外端向量换成 $g$，每步用 $T/\lambda_0$。取 $a$ 在列零上方，$b$ 在列 $N$ 上方，$e$ 为列 $-n$ 上述单位步。主点的复自旋是 $e^{\mathrm i r} e^{\mathrm i s/2}$，所以
$$
        G(a,b)\sim b_0^2 r_c^N\qquad(N\to\infty).
$$
对固定 $n$，把 $e$ 上任一实读数条件化成 $W(s)$，则
$$
 \lim_{N\to\infty}
 \frac{\langle W(s_{-n}) e^{\mathrm i(\theta_a-\theta_b)}\rangle}{G(a,b)}
    =\frac{\langle Wg,(T_0/\lambda_0)^n [ e^{\mathrm i s/2}g_c]\rangle}{b_0}.
                                                                    \tag{5}
$$
这里 $T_{-1}=T_1$，沿 $0$ 到 $N$ 的段只保留首投影，其系数就是 $b_0$。在 (5) 取 $W=U$ 读虚部，由 (4) 和奇子空间的谱隙，得到对充分大 $n$
$$
       |\lim_N j_e(a,b)|\ge c r_o^n .
$$
取 $W=V$ 读实部并扣除真空均值，常数投影正好消掉，故
$$
       0\le \lim_N b_e(a,b)\le C r_e^n.
$$
从 $e$ 的任一端到 $a,b$，条件化后是模至多一的荷一列读数，用 $T_1$ 的范数即得
$$
      G(a,u),G(a,v)\le r_c^n ,\qquad
      G(b,u),G(b,v)\le r_c^{N+n},\qquad
      \limsup_N P_e(a,b)\le C r_c^{2n}.
$$
故 (1) 的两商至少按 $(r_o^2/(r_e r_c^\delta))^n$ 增长。分母中的 $b_e$ 不会因取极限变零而造成歧义，因为[两份定向的平方界](../../../ising-to-o-n/work/xy-threshold/profile.md#单位源和温度预算)在有限图即给 $j_e^2\le b_e(2\langle C_e\rangle+b_e)$，可传入上述极限。对任意指定的 $n$ 先取充分大的有限 $N$，再取两端足够长的有限自由梯子，保留下界的固定比例即可。

若 $ab$ 改为列零的同向横档单位步，$G(a,b)$ 是固定正常数。此时角流二点直接为 $\langle U g,(T_0/\lambda_0)^n U g\rangle\ge c r_o^n$，能量协方差至多为 $C r_e^n$，两组跨端点积仍至多为 $r_c^n$。给出同样的结论。
