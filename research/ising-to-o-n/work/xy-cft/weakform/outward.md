# 正向高斯热步的边界能量

**研究推导，待复核。** 在三维零场自由 XY 的 $\beta_\chi$ 取 [W](../normalization.md)。工作于[外楔交的质量重数空间](../modular/pencil.md)，记
$$
 H=\mathsf M^2/4,\qquad Q=R^2,\quad R=\widehat R,\qquad
 E=\operatorname{Dom}\sqrt H,\qquad V=E\cap\operatorname{Dom}R.
$$
内积第二槽线性。$S_t$ 为物理伸缩，$S_t^* H S_t=e^{-2t}H,\ S_t^*Q S_t=e^{2t}Q$。按[半径截断的基本式](../copy/harmonic.md#半径截断的基本式)，$L=i[Q,H]$ 为 $V$ 上连续 Hermitian 形式，且
$$
                H[e^{-irQ}v]=H[v]+rL[v]+r^2 Q[v].
$$
若一槽有界半径支撑，另一槽只需在 $E$，在支撑邻域给它作截断即可读 $L$。不另设角向算子域。

## 端点与实时间积分

固定 $T>0$。对 $\Re b>0$ 及 $0\le s\le T$ 置
$$
           a=b e^s,\qquad
           F_b(s)= e^{Q/a}e^{-(a-b)H}e^{-Q/b}.                     \tag{1}
$$
这是收缩。与[反向热终点](heat.md)相较，现在输出端有增长权。定义于整个原空间、允许正无穷的读数
$$
 \begin{aligned}
   D_T[v]&=\lim_{b\downarrow0}
                \frac{\|v\|^2-\|F_b(T)v\|^2}{2b}\\
         &=\frac{1}{4\pi}\int_{\mathbb R}
           \frac{\|(F_{ix}(T)-F_{-ix}(T))v\|^2}{x^2}\,dx .
 \end{aligned}                                                       \tag{2}
$$
第一行的 $b$ 为实数，极限总存在，沿 $b\downarrow0$ 单调不减。第二行在 $x\ne0$ 按 (1) 直接取酉乘积。尤其 $D_T$ 是下半连续二次形式，未必稠定。

若 $\{D_T<\infty\}$ 在原空间稠密，$F_b(s)$ 在 $b\downarrow0$ 时强趋强连续等距半群 $U_s$，在每个紧正时间段含零一致。并且
$$
 \boxed{\begin{gathered}
         U_s S_r=S_r U_s,\qquad  R U_s=e^s U_s R,\\
         D_T[v]=\int_0^T e^s H[U_s v]\,ds
                            \qquad(D_T[v]<\infty),\\
       \partial_s\langle w,U_s v\rangle=iL(w,U_s v)
                     \qquad(0<s<T,\ D_T[v]<\infty).
 \end{gathered}}                                                      \tag{3}
$$
第二式的半径交织按谱演算读。末式是分布等式，$w\in E$ 有界半径支撑即可。若 $v\in V$ 且 $D_T[v]<\infty$，则 $U_\cdot v\in L^2([0,T];V)$，末式可取 $w\in V$。当
$$
        D_T[v]\le N H[v]\qquad(v\in\mathcal C)                     \tag{4}
$$
在 $E$ 图范数稠密的子集 $\mathcal C$ 上成立，$N<\infty$，则 (4) 自动延至整个 $E$。结合[时间平均的参照能量](tail.md)和[磁点的时间平均](label.md)，$N=\int_0^T e^{(1-2d)s}ds$、$d=\Delta-1/2$ 时 (4) 使全阶磁矩共形。不要求 $\mathcal C\subset V$。还未从 W 得到这个上界。

## 先截断输出端

取非负光滑凹函数 $\theta(u)$，在 $0\le u\le1$ 为 $u$，在 $u\ge2$ 为常数，$0\le\theta'\le1$。令
$$
      B=n\theta(Q/n),\quad C_B=(\partial_R B)^2/4\le B,\quad
      L_B=i[B,H],\quad z_n(s)=e^{B/a}e^{-(a-b)H}e^{-Q/b}v .
$$
不等式用 $u\theta'(u)\le\theta(u)$。由[半径相位二次式](../modular/pencil.md#局部相位的精确系数)，对有界光滑截断，两槽相位的解析延拓给
$$
       z_n'=iL_B z_n-a H z_n-(B-C_B)z_n/a
                        \quad\text{于 } E^* .
$$
在每个正时间可直接微分，因中间热步送入 $H$ 算子域，$e^{B/a}$ 保持 $E$。零端 $C_B=0$，即使有零半径投影也有效。与 $z_n$ 配对取实部，积分并从正时间降至零，得
$$
       \|z_n(t)\|^2+
              2\Re b\int_0^t e^s H[z_n(s)]\,ds\le \|v\|^2 .
                                                                    \tag{5}
$$
这里 $z_n(0)=e^{(B-Q)/b}v$ 是收缩像。$B$ 随 $n$ 增至 $Q$。由 (5) 及谱演算，对每个 $t$，(1) 的输入落在最左指数的域中，$z_n(t)$ 强趋 $z_b(t)=F_b(t)v$。它们在 $L^2([0,T];E)$ 弱收敛。故 (5) 对 $z_b$ 也成立。

对每个有界半径支撑的 $w\in E$，可用固定的稍大半径截断和[形式局域性](../copy/harmonic.md#半径截断的基本式)，在 $z_n'$ 中直接以 $Q$ 代 $B$、以零代 $B-C_B$，再取极限。因而
$$
     \partial_s\langle w,z_b\rangle
               =iL(w,z_b)-b e^s H(w,z_b),\qquad z_b(0)=v.          \tag{6}
$$
此处每个这样的配对都绝对连续，包括两端。对固定的紧半径光滑乘子 $\chi$，$\chi z_b$ 在 $L^2(E)$，弱导数在 $L^2(E^*)$，因而有连续的原空间代表。该代表在每个时刻就是 $\chi z_b$，由上述配对可见。

## 流动截断的配对

令 $y,z$ 满足 (6)，参数分别为 $c,b$，允许为零。这里要求 $L^2(E)$ 和有界原空间范数，并对紧半径测试按绝对连续的代表读配对。取 $g$ 为零附近恒一的实光滑紧支函数，
$$
                       D(s)=g(e^{-s}R/n).
$$
由相位的混合二次项，
$$
      i\{L(Dy,z)-L(y,Dz)\}=\langle y,R(\partial_R D)z\rangle .
$$
确实 $-[D,[Q,H]]=R\,\partial_R D$，由 $(\partial_R f)^2/4$ 对 $f=D,Q$ 在固定大截断上极化得到。于是它与 $D'$ 相消。取共同的更大紧截断，可在两槽使用[弱导数乘法法则](focus.md#两条轨道的配对)，得到
$$
        \partial_s\langle y,Dz\rangle=
             -e^s\big(\bar c H(y,Dz)+b H(Dy,z)\big).
$$
积分后让 $n\to\infty$。乘子在 $E$ 一致有界且强趋恒等，由[相位图界](../modular/pencil.md#局部相位的精确系数)的 Fourier 积分和有界半径测试的稠密性即得。故
$$
 \langle y(t),z(t)\rangle-\langle y(0),z(0)\rangle
             =-(\bar c+b)\int_0^t e^s H(y(s),z(s))\,ds.             \tag{7}
$$
对于 $y=z=z_b$，(5) 取等，并由弱连续和范数连续得到强连续。此法避免在增长权的最外侧先假定 $Q$ 矩。

## 解析边界

(1) 与有界半径支撑的第一槽配对时，可把增长权移至第一槽。得到的标量函数在 $\Re b>0$ 全纯，且在 $b=ix\ne0$ 连续到按酉乘积读的值。由收缩界推广到所有第一槽，且因边界值等距，在边界逐点强收敛。故
$$
             f(b)=\langle F_{\bar b}(T)v,F_b(T)v\rangle
$$
有界全纯。以右半平面 Poisson 公式表示 $\|v\|^2-\Re f(b)$，在实 $b>0$ 得
$$
   \frac{\|v\|^2-\|F_b(T)v\|^2}{2b}
      =\frac1{4\pi}\int_{\mathbb R}
           \frac{\|(F_{ix}(T)-F_{-ix}(T))v\|^2}{x^2+b^2}\,dx .
$$
因两边界算子均为酉，边界实部差正是范数平方的一半。单调收敛即得 (2)。

## 等距半群与平均能量取等

固定 $D_T[v]<\infty$。实 $b>0$ 时由 (5) 的等号和 (2)，$z_b$ 在 $L^2(E)$ 一致有界。由 (7) 知 $z_b$ 在 $[0,T]$ 按原空间一致 Cauchy。极限记 $U_s v$，有 $\|U_s v\|=\|v\|$，在 $L^2(E)$ 也弱收敛。于是 (6) 给出 (3) 末式，能量下半连续性先给 (3) 第二行的积分至多 $D_T[v]$。反向用 $y(s)=U_s v,\ z=z_b$ 代入 (7)，由 $\|y(T)-z(T)\|^2\ge0$ 得
$$
       \int_0^T e^s H[z_b(s)]ds
        \le\int_0^T e^s\Re H(y(s),z_b(s))ds
        \le \sqrt{\int_0^T e^s H[y(s)]ds\int_0^T e^s H[z_b(s)]ds}.
$$
故有等号。尤其 $z_b\to y$ 也在 $L^2(E)$ 强收敛。

在有限读数域稠密时，收缩界给全空间的强极限。由
$$
      F_b(s+t)=F_{be^s}(t) F_b(s),\qquad
                   S_r^* F_b(s) S_r=F_{b e^{-2r}}(s)
$$
得到半群律、全紧时间段的收敛及伸缩交换。第一式的中间指数按 (1) 在其域上精确相消。现在把流动截断的配对用于两条参数为零的极限轨道，取 $n=1$ 而 $g$ 任意实光滑紧支、零附近恒定，得
$$
                  U_s^* g(e^{-s}R) U_s=g(R).
$$
在 $g^2$ 也使用，等距性给 $g(e^{-s}R)U_s=U_sg(R)$。由稠密性、谱演算及半群律得到全时刻的半径交织。由此对 $v\in V$ 且 $D_T[v]<\infty$，极限轨道在 $L^2(V)$，(6) 的测试也可按 $V$ 图范数延拓。最后 (4) 的延拓只需 (2) 的下半连续性。
