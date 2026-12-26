# 一个固定余弦时刻和一条固定热轨道

**条件定理，研究推导待复核。** 在三维自由 XY 的 $\beta_\chi$ 取 [W](../normalization.md)。沿用[磁点热轨道](orbit.md)的
$$
   H=\mathsf M^2/4,\quad Q=R^2,\quad K=H+Q,\quad
   E=\operatorname{Dom}\sqrt H,\quad
   V=E\cap\operatorname{Dom}R,\quad L=i[Q,H],\quad
   d=\Delta-1/2\in(0,1/4).
$$
$R$ 仍为外楔交半径。$\gamma$ 为一枚磁点真空标签，$I$ 表一次等距，$H_1=m^2/4$。$\beta$ 表 $\gamma$ 在 $K$ 上的正谱测度下端。下面加强[两次固定余弦检验](wave.md)，取消一个时刻、长窗内的权参数和正部操作。核心是一个对所有充分大时刻都有效的下界。

## 结论

固定任意 $a>0$，只取
$$
    D=1-\cos(a\sqrt H),\qquad s(t)=\tanh(t-1),\qquad
    f(t)=e^{s(t)Q}e^{-tK}\gamma,\qquad t\ge1.
$$
记
$$
  X(t)=\langle f(t),D f(t)\rangle,\qquad
  X_1(t)=\langle I^* f(t),(1-\cos(a\sqrt{H_1}))I^* f(t)\rangle .
$$
若 $\beta<d$，则
$$
   \boxed{\quad
     \limsup_{t\to\infty}\frac{-\log X(t)}{2t}
       \le\limsup_{t\to\infty}\frac{-\log X_1(t)}{2t}
       \le\beta .
   \quad}                                                          \tag{1}
$$
故第一或第二个上极限若至少为 $d$，即得全阶磁共形。可以只在一列时刻作一次磁分量的检验。

不作磁投影时有等价的单轨检验。令
$$
     q(t)=
       \frac{H(Df(t),f(t))+s(t)\Re\{-iL(Df(t),f(t))\}}{X(t)} .
$$
则
$$
    \boxed{\qquad
       \limsup_{T\to\infty}\frac1T\int_1^T q(t)\,dt\ge d
                  \quad\Longrightarrow\quad\text{全阶磁共形}.
    \qquad}                                                        \tag{2}
$$
保留分子两项，可以有正负抵消。两种判据都不用一阶曲率下界、弱交换子界或压强。尚未从 W 取得这些实际热读数。

## 跟随双曲正切

[指数权与加权配对 (4)–(6)](orbit.md#不需要曲率的指数上盖)中，$r=t-1$ 仍给 $f(t)\in V\cap\operatorname{Dom}Q$ 和
$$
       -\langle v,f'(t)\rangle=H(v,f(t))-i s(t)L(v,f(t))
                                            \qquad(v\in V).        \tag{3}
$$
具体地，在 $t$ 的一个小紧邻域固定稍大的 $\bar r$，仍有 $\bar r<t$ 在整个邻域成立。用 $P_l=\mathbf1_{[0,l]}(K)$ 的积分表示，由
$$
  \|e^{(\tanh\bar r)Q}P_l\|+
      \|\sqrt H e^{(\tanh\bar r)Q}P_l\|\le(1+\sqrt l)e^{l\bar r},
           \qquad \|P_l\gamma\|\le C\sqrt{1+l}
$$
保证绝对收敛。为在该邻域使用 $s(t)$，可把 $\bar r$ 取在相应权参数的严格上方。于是带任意固定 $Q$ 整次幂的 Hilbert 范数亦可求导，$E$ 范数的局部连续性用光滑径向乘子或先对低谱用同一上盖和积分。由固定权的配对及 $s'=1-s^2$，原有的 $(1-s^2)Q$ 项恰抵消，得 (3)。在 $t=1$ 取右导数。取 $v=f$ 还有
$$
                    -\tfrac12(\|f(t)\|^2)'=H[f(t)] .                \tag{4}
$$
因余弦相对 $R$ 的传播宽度不超过 $a/2$，$D$ 保持 $V$，见[有限带的交换子](power.md#半径传播与低次幂)。取 $v=D f$ 得
$$
                       -X'(t)/2=q(t)X(t).                          \tag{5}
$$
$X_1(t)>0$，因为一次质量的谱测度为 $m^{2d-1}dm$，余弦乘子零集离散，而
$$
       \Gamma(t):=\langle\gamma,f(t)\rangle
          =\langle\gamma,e^{-tK}\gamma\rangle
          \ge c_\epsilon e^{-(\beta+\epsilon)t}\quad(\epsilon>0).  \tag{6}
$$
第一等式用 $e^{-sQ}\gamma=\gamma$，见[磁迹插值](orbit.md#用磁迹看预解向量)。$X\ge X_1$ 由 $I$ 交织质量。积分 (5) 可见 (2) 的左侧正好是 (1) 的第一个上极限。

## 局部能量和一次截断

记 $u(t)=I^* f(t)$，$R_1$ 为一次半径，$E_1=\operatorname{Dom}\sqrt{H_1}$。对任一固定的光滑偶紧支函数 $\chi$，只要 $2\le B\le e^{t/2}$、$t$ 充分大，就有
$$
 \begin{aligned}
     \|\chi(R/B) f(t)\|_E &\le C_\chi e^{-\beta t} B^\beta,\\
     \|\chi(R_1/B) u(t)\|_{E_1} &\le C'_\chi e^{-\beta t} B^\beta .
 \end{aligned}                                                      \tag{7}
$$
第一式取 $r_B=\log B,\ s_B=\tanh r_B$。按[热轨道上盖 (5)](orbit.md#不需要曲率的指数上盖)，$e^{s_B Q}e^{-tK}\gamma$ 的 $E$ 范数至多 $Ce^{-\beta t}B^\beta$。因为 $0\le(s-s_B)B^2\le2$，剩余乘子 $\chi(y)\exp((s-s_B)B^2y^2)$ 在固定紧支上有一致的各阶导数界。经[径向相位的能量界](../modular/pencil.md#局部相位的精确系数)对 $y=R/B$ 作 Fourier 积分，得第一式。

取稍大的一份外侧截断 $\chi_0$ 在 $\chi$ 的支撑上为一，并在支撑的内侧直至零都为一。由[同阈值下区间的谱序](../atlas/causal.md#三种半径)，
$$
      \chi(R_1/B) I^*=\chi(R_1/B) I^* \chi_0(R/B).
$$
$I^*$ 在两个能量图范数间是收缩，一次坐标的径向乘子有同样界，给第二式。这里不要求 $II^*$ 保持 $V$。

设 $\gamma_1$ 在一次质量表示为常数一。作为 $E_1^*$ 读数，它只支在 $R_1=0$。确实 $e^{-uH_1}\gamma_1$ 在 $E_1^*$ 中趋于 $\gamma_1$，而 $R_1 e^{-uH_1}\gamma_1$ 的范数为 $O(u^{(1-d)/2})$，由[一次高斯](../copy/oscillator.md#高斯向量和半径误差)即得。因而 $\langle\gamma_1,w\rangle$ 可先将 $w$ 乘在零附近为一的任意光滑径向截断。

## 正频共振的代价

记
$$
         F_N=\frac1N\sum_{j=1}^N\cos(ja\sqrt{H_1}),\qquad N\ge2 .
$$
它有半径传播宽度 $Na/2$，在 $E_1$ 上是收缩。一次测试上 $\cos(t\sqrt{H_1})$ 的速度至多 $1/2$，因为在 $R_1$ 坐标 $4H_1$ 是[一次 Hankel 微分式](../atlas/causal.md#标量的一次坐标)。也可直接在质量坐标用一次半径形式 $\|R_1 v\|^2=\|v'\|^2$ 及 Hankel 对合交换两个变量，再用[热核到余弦的证明](../action/radial.md#热核的支撑结论)。具体地 $H_1$ 在半径坐标为导数平方的四分之一，采用该对合确定的形式域。光滑有界径向乘子在导数图域有界，指数权共轭支付导数模上界平方的四分之一。可先在光滑的半径平方函数上计算，再由高斯图核心和一阶图闭性延拓，得到热核界及所称速度。

关键是
$$
                  \|F_N\gamma_1\|_{E_1^*}\le C_a N^{-d}.           \tag{8}
$$
几何和给 $|F_N(m)|\le \min(1,C/(N\,\operatorname{dist}(am/2,2\pi\mathbb Z)))$。在零附近把其平方对 $m^{2d-1}dm$ 积分得 $O(N^{-2d})$。每一正共振点的完整周期里，未加权平方积分为 $O_a(N^{-1})$。对这些周期加和时，权 $m^{2d-1}/(1+m^2/4)$ 的逐段上确界可和。故此部分为 $O_a(N^{-1})$，由 $d<1/2$ 得 (8)。这说明只用一次固定时刻足够，正共振点的代价低于零点。

## 由磁迹给出对所有时刻的下界

取 $2\le N\le e^{t/2}$。在 $\langle\gamma_1,F_N u(t)\rangle$ 中可先给 $u(t)$ 作半径 $O_a(N)$ 的截断，因有限传播和磁迹支撑。由 (7)–(8)，
$$
             |\langle\gamma_1,F_N u(t)\rangle|
                             \le C e^{-\beta t}N^{\beta-d}.          \tag{9}
$$
另一方面
$$
            \|(1-F_N)u(t)\|\le C N\sqrt{X_1(t)} .
$$
这是 $|1-\cos(jx)|\le j|1-e^{ix}|$ 的谱形式。给 $(1-F_N)u(t)$ 乘一份固定的半径光滑截断，零附近为一。截后 $E_1$ 范数至多 $C e^{-\beta t}N^\beta$，因可先在输入端用 (7) 的较大截断，再作用 $1-F_N$。用[磁迹插值 (7)](orbit.md#用磁迹看预解向量)于截后向量并加回 (9)，得
$$
    \boxed{\quad
        \Gamma(t)\le C e^{-\beta t}N^{\beta-d}
             + C (N\sqrt{X_1(t)})^{1-d}
                              (e^{-\beta t}N^\beta)^d .
        \quad}                                                     \tag{10}
$$

设 $\beta<d$。任取 $0<\theta<1/2$，$N=\lfloor e^{\theta t}\rfloor$，再取 $0<\epsilon<(d-\beta)\theta$。将 (6) 用于 (10)，第一项相对左侧一致趋零，于是
$$
     \limsup_{t\to\infty}\frac{-\log X_1(t)}{2t}
           \le \beta+\theta+\frac{\epsilon+\beta d\theta}{1-d}.
$$
先令 $\epsilon$、再令 $\theta$ 趋零，得到 (1)。因此两个检验任一个成立，即由[正振子检验](../copy/oscillator.md#结论)得全阶磁共形。

## 同一判据的高次版本

可把 $1-\cos(a\sqrt H)$ 换成任一固定有界非负谱乘子 $D$，满足
$$
             D\ \ge\ c(1-\cos(a\sqrt H))^j
              \qquad (c>0,\quad j\ge1\text{ 为整数}).
$$
一次空间用相同谱函数。要用 (2)，还要求 $D$ 保持 $V$。例如 $D=(H/(1+H))^j$、$D=(1-\cos(a\sqrt H))^j$ 或 $D=1-\sin(\sqrt H)/\sqrt H$ 均可。把 (8)–(10) 中的 $F_N$ 换成 $1-(1-F_N)^j$，其绝对值至多 $C_j|F_N|$，传播宽度至多 $jNa/2$。余项的范数界变为 $C_j N^j\sqrt{X_1(t)}$，故最后上界中独立的 $\theta$ 换成 $j\theta$，取极限仍给 (1)。
