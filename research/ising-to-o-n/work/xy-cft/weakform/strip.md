# 正振子磁迹的复时间带

**研究推导，待复核。** 三维零场自由 XY 于 $\beta_\chi$ 满足[非零全格距磁极限 W](../normalization.md)。沿用[正振子的一枚边界迹](../copy/oscillator.md)，在质量重数空间记
$$
          H=\mathsf M^2/4,\quad Q=R^2,\quad R=\widehat R,\qquad
          K=H+Q,\quad d=\Delta-\tfrac12\in(0,\tfrac14).
$$
$K$ 取闭形式和。令 $\gamma$ 是第一磁分量在一次质量表示 $L^2(m^{2d-1}dm)$ 中的常数一，经 $I$ 嵌入后的形式域对偶元素。定义
$$
      c=\langle\gamma,e^{-H}\gamma\rangle,\qquad
      A(z)=c^{-1}\langle\gamma,e^{-zK}\gamma\rangle,\qquad
      G(z)=(\sinh z)^d A(z)\qquad(\Re z>0).
$$
右半平面中幂取正实轴上为正的全纯支。不要求曲率下界、$b$ 的算子实现、振子离散谱或原点作用。

## 结论

$G$ 延拓为 $|\Im z|<\pi$ 上的**偶全纯函数**。在 $|\Re z|\le1$ 的这段带内一致有界。$G(0)=1$，且 $0<t<\pi$ 时
$$
     e^{-i\pi d/2} A(0^+-it)
             =(\sin t)^{-d} G(-it)\in\mathbb R_{\ge0} .             \tag{1}
$$
这里 $A(0^+-it)$ 指 Abel 边值。这固定了首个开时间段中的相位，没有断言 $G$ 在 $z=i\pi$ 解析。这个端点允许不同的磁谱，见[谱格的正和式](lattice.md)。

更具体地，取[外楔交一次嵌入](../atlas/causal.md#质量差与零半径)的
$b_o(\tau)=1-\|u(\tau+i)\|^2$。在一次半径的 $dx=d\log r$ 表示写 $g_s$ 为 $e^{-sH}\gamma$ 的一次向量，Fourier 变换用酉约定。则
$$
 \boxed{\quad
       G''(0)=\frac{2}{c\,\Gamma(3-d)}
           \int_\mathbb R b_o(\tau)
           \left|\widehat{e^x g_1}(\tau)\right|^2
           \left|\Gamma\left(\frac{3-d+i\tau}2\right)\right|^2\,d\tau .
       \quad}                                                       \tag{2}
$$
所以 $G''(0)=0$ 即有全阶磁矩共形。以下证明其实只需 $0<d<1$ 和引用的质量关系。

## 把时间移到势的系数上

物理伸缩 $S_a$ 满足
$$
    S_a^*HS_a=e^{-2a}H,\qquad S_a^* Q S_a=e^{2a}Q,\qquad
                       S_a\gamma=e^{da}\gamma .
$$
对 $z>0$ 取 $a=\frac12\log z$，从而
$$
           z^d A(z)=F(z^2),\qquad
           F(w)=c^{-1}\langle\gamma,e^{-(H+wQ)}\gamma\rangle
                                      \quad(w>0).                   \tag{3}
$$
以下证明 $F$ 延至 $\Re w>-\pi^2$，并在该半平面的任一有界部分满足
$$
           |F(w)|\le C\big(1+(\pi^2+\Re w)^{-d}\big).              \tag{4}
$$

取光滑非负凹函数 $\vartheta$ 在 $[0,1]$ 为恒等，在 $[2,\infty)$ 为常数。令
$$
       Q_N=N\vartheta(R^2/N),\qquad T_N(s,w)=e^{-s(H+wQ_N)} .
$$
$0\le Q_N\uparrow Q$，并有 $(\partial_R Q_N)^2\le4 Q_N$，因为 $0\le\vartheta'\le1$ 且 $r\vartheta'(r)\le\vartheta(r)$。每个固定 $N,s>0$ 的 $T_N(s,w)$ 为整算子函数，由有界扰动的迭代积分即得。对角迹可由
$$
 \begin{aligned}
       v_N(t,w)
         &=e^{-tH}\gamma-w\int_0^t T_N(t-s,w)Q_N e^{-sH}\gamma\,ds,\\
       F_N(w)&=c^{-1}\langle v_N(1/2,\bar w),v_N(1/2,w)\rangle
 \end{aligned}                                                       \tag{5}
$$
定义，内积第二槽线性。$v_N=T_N(t,w)\gamma$ 按对偶初值解释，因 $\|e^{-sH}\gamma\|^2=c(2s)^{-d}$，将初值先换成 $e^{-\epsilon H}\gamma$ 再送 $\epsilon\downarrow0$ 即得。故 $F_N$ 整且实轴非负。

## 一步的高斯权

设 $b=\max(1,-\Re w)<\pi^2$，选
$$
     \delta=\frac{\pi-\sqrt b}{4\pi},\qquad
     a(s)=\sqrt b\cot\big(\sqrt b(s+\delta)\big)
                         \quad(0\le s\le1/2).
$$
有 $a\ge0,\ a'+a^2=-b$。对 $0\le s\le t\le1/2$，
$$
            \|e^{a(t)Q_N} T_N(t-s,w)e^{-a(s)Q_N}\|\le1 .            \tag{6}
$$
确实以 $u=T_N(t-s,w)e^{-a(s)Q_N}\xi$，$v=e^{a(t)Q_N}u$。先取算子域输入，按[半径截断的基本式](../copy/harmonic.md#半径截断的基本式)在 $e^{aQ_N}$ 上计算，
$$
 \tfrac12\partial_t\|v\|^2
      =-H[v]+(a'-\Re w)Q_N[v]
                           +\tfrac{a^2}4\|(\partial_R Q_N)v\|^2
      \le -H[v].
$$
所需乘子有界且导数在零为零，故包含 $R=0$ 的部分。对初值可先让 $e^{-a(s)Q_N}\xi$ 在算子域，再以稠密性延拓。

用[一次半径的高斯及同阈值谱序](../copy/oscillator.md#高斯向量和半径误差)，
$$
       g_s(x)=(2/s)^d e^{dx}\exp(-e^{2x}/s),\qquad x=\log r .
$$
$\|e^{a(s)Q_N}Q_N e^{-sH}\gamma\|$ 至多为
$\|e^{a(s)r^2}r^2 g_s\|$，因为被积平方是半径的非减函数。直接积分得
$$
      \|e^{a(s)Q_N}Q_N e^{-sH}\gamma\|
                    \le C s^{1-d/2}(1-sa(s))^{-1-d/2}.
$$
在 $0\le y\le\pi/2$ 上 $1-y\cot y\ge c_1 y^2$，所以
$$
       1-sa(s)\ \ge\ \frac{\delta}{s+\delta}+c_1 s(s+\delta).
$$
对 $s\le\delta$ 积分有界，对 $s\ge\delta$ 所付至多
$$
           C\int_0^{1/2} s^2(\delta+s^3)^{-1-d/2}\,ds
                  \le C_d\delta^{-d/2}.
$$
代入 (5)，利用 (6) 和 $a(1/2)\ge0$，得到 $\|v_N(1/2,w)\|\le C(1+|w|\delta^{-d/2})$。对 $\bar w$ 同样成立，故 $F_N$ 满足一致的 (4)。

## 去掉截断和读取边值

正实 $w$ 时 $H+wQ_N$ 的闭形式递增至 $H+wQ$。因此热群强收敛。具体可对 $(1+H+wQ_N)^{-1}$ 的极小问题取弱极限，按每个固定截断的形式下半连续性得极限极小元，再由范数项取得强收敛，以连续函数演算得到热群。因 $H\le H+wQ_N$，$T_N(1/2,w)$ 从 $\operatorname{Dom}\sqrt{1+H}$ 的对偶到原空间一致有界。用 $e^{-\epsilon H}\gamma$ 在该对偶中逼近 $\gamma$，得 $F_N(w)\to F(w)$。于是由 (4) 的局部有界性和全纯唯一性，整个半平面内有全纯极限，仍记 $F$。实轴上仍非负。

在 $|\Im z|<\pi$，$\Re z^2>-\pi^2$，故 (3) 给出所求偶延拓
$$
                   G(z)=\left(\frac{\sinh z}{z}\right)^d F(z^2) .
$$
$G(0)=F(0)=1$，(1) 也随之成立。在 $|\Re z|\le1$ 的有界带中只须控制两个端点。令 $x=|\Re z|,\ y=\pi-|\Im z|$。若 $x\le y$，由 $|\sinh z|\le C(x+y)$ 和 $\pi^2+\Re z^2\ge\pi y$，用 (4) 得一致上界。若 $x>y$，用偶性转至右半面，按谱正性 $|A(z)|\le A(x)=x^{-d}F(x^2)$，也得一致上界。

## 原点二阶系数

由 $F_N'(0)$ 的 Duhamel 式和解析收敛，
$$
       F'(0)=-\frac1c\int_0^1
          \langle e^{-(1-s)H}\gamma,Qe^{-sH}\gamma\rangle\,ds .
$$
确实先用 $Q_N$ 即得相同表达，展开 (5) 的两半并对 $\epsilon$ 初值取极限。按高斯和谱序，$\|\sqrt{Q_N}e^{-sH}\gamma\|\le C s^{(1-d)/2}$，可支配收敛。把 $Q$ 换成一次半径 $r^2$ 时，
$$
          \langle g_{1-s},r^2 g_s\rangle=c d s(1-s).
$$
因此 $G''(0)=2(F'(0)+d/6)$ 等于两份半径差的交叉形式积分乘 $2/c$。由[一次半径差的乘子](../atlas/causal.md#质量差与零半径)及
$$
              \widehat{e^x g_s}(\tau)
                 =s^{(1-d-i\tau)/2}\widehat{e^x g_1}(\tau),
$$
在 $s$ 积分得到 beta 积分，即 (2)。所用乘子偶，故正负频率约定不影响结果。$\widehat{e^x g_1}$ 是非零常数乘 $\Gamma((1+d-i\tau)/2)$。因此 (2) 为零迫使 $b_o=0$ 几乎处处，由[同阈值比较](../action/moment.md#两个二次矩的谱序)及[真实截锥的逐频下界](../atlas/lower.md#结论)得到全阶共形。
