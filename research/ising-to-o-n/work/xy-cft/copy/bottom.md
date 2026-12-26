# 向外传播直接给共形，不再要求原点作用

**条件定理，研究推导待复核。** 在[正振子谱底](oscillator.md)的三维零场自由 XY、$\beta_\chi$ 和 W 下，沿用
$$
   d=\Delta-\tfrac12\in(0,\tfrac14),\qquad
   H_*=\mathsf M^2/4,\quad Q_*=R^2,\quad K_*=H_*+Q_*,\quad
                       E=\operatorname{Dom}H_*^{1/2}.
$$
$R$ 取外楔交半径。$S_t$ 为[物理伸缩](../atlas/causal.md#三种半径)，$\gamma$ 为一枚真磁点的真空标签。

## 结论

只假设[向外传播 (1)](drift.md#一个向外传播条件)，包括该文的自伴实现、双向能量域及局部图界，**不假设**该文的 (2)。则
$$
                  \boxed{\qquad
             \mathbf1_{[0,h)}(K_*)\gamma
                     =\mathbf1_{[0,h)\cap\{d\}}(K_*)\gamma .
                    \qquad}                                        \tag{1}
$$
特别地，$h\ge d$ 时即有全部磁矩共形。

因此只要[弱交换子界](../weakform/operator.md#两个结论)
$$
      \boxed{\qquad
         |i\{b(w,Cw)-b(Cw,w)\}|\le (3-2\Delta) C[w]+K_1\|w\|^2
                 \qquad(K_1<\infty)
              \qquad}                                               \tag{2}
$$
在 $C$ 的有界谱段并成立，就得到 W 后的全阶共形。这里 $b=B/2$ 只用其原来的形式，$C$ 是[正半径算子笔](../modular/pencil.md)的常数形式。由[自伴核心](../weakform/operator.md)及[物理能量界](../weakform/energy.md#低阶项)，按[质量换算](source.md#从物理时间转到质量)取 $U_t=S_t Z_t$，则 (2) 给 $h=1-(3-2\Delta)/2=d$。没有对 $Z_t$ 变换磁点后的实空间、最低磁层重数或系数符号提出要求，亦未用压强条件。**有限常数的 (2) 仍待在 XY 证明。**

## 把热乘积中的权改为双曲正切

固定 $\tau>0$，令
$$
       s(t)=\tanh t,\qquad J(t)=e^{-s(t)Q_*}.
$$
对任意 $\xi\in E$ 有
$$
 \boxed{\begin{aligned}
       w(t)&=e^{s(t)Q_*}e^{-tK_*}\xi\in E,\\
       \|w(t)\|&\le\|\xi\|,\qquad
       H_*[w(t)]\le(\cosh t)^{-2h}H_*[\xi] \qquad(0\le t\le\tau).
 \end{aligned}}                                                     \tag{3}
$$
证明采用[加权后的一步](drift.md#加权后的一步)。取 $R$ 支撑有界的 $\psi\in E$。以该文的 $L=i[Q_*,H_*]$ 表一次项，按该处 (6) 的相位多项式，在 $0\le s\le1$ 得
$$
  K_*(\psi,e^{-sQ_*}\eta)=
      H_*(e^{-sQ_*}\psi,\eta)-is L(e^{-sQ_*}\psi,\eta)
                       +(1-s^2)\langle Q_*e^{-sQ_*}\psi,\eta\rangle .
                                                                    \tag{4}
$$
对支撑不受限的 $\eta\in E$，只按左槽的有界半径作局部配对，故在 $s=0$ 亦可使用。取 $W_{\epsilon,t}=U_{\epsilon s(t)}e^{-\epsilon H_*}$，则
$$
 \begin{aligned}
   &\langle\psi,J(t+\epsilon) W_{\epsilon,t}\eta\rangle
                     -\langle\psi,J(t)\eta\rangle\\
   &\qquad=-\epsilon K_*(\psi,J(t)\eta)+o_\psi(\epsilon)
 \end{aligned}                                                       \tag{5}
$$
在 $E$ 单位球及 $t\in[0,\tau]$ 上一致。确实固定前面的 $J(t)$，按[热步和伸缩步](drift.md#加权后的一步)有 $-H_*$ 和 $i s(t)L$ 两项。把 $J(t)$ 换到 $J(t+\epsilon)$ 多出的项为 $-s'(t)Q_*J(t)$，恰补齐最后一项。统一性来自 $\{J(t)\psi\}$ 在 $E$ 中紧且有共同的有界半径支撑，$Q_*J(t)\psi$ 在原空间连续。这里 $s'=1-s^2$ 很重要。

取 $\epsilon=\tau/n$，$\xi_0=\xi,\ \xi_{j+1}=W_{\epsilon,j\epsilon}\xi_j$。原范数不增，且
$$
       H_*[\xi_j]\le
         \exp\left(-2h\epsilon\sum_{i=0}^{j-1}s(i\epsilon)\right)
                                                         H_*[\xi] .
$$
按[固定权的热乘积](drift.md#等距步长的热乘积)，由 (5) 可在 $\{J(j\epsilon)\xi_j\}$ 的插值上取得弱极限 $v(t)$。补充起点 $t=0$ 的细节。$J(t):E\to E$ 一致有界，因 $e^{-s r^2}$ 作为半径乘子的导数一致有界，或对固定高斯的 Fourier 表示作伸缩。故插值在 $E$ 中有界。在 $t>0$ 有 $\|\sqrt{Q_*}J(t)\|\le C_\tau t^{-1/2}$，所以在远离零的时间段上也有共同的 $K_*$ 形式界。紧半径的测试由 (5) 给等度连续，故在零点按原空间弱取到 $\xi$。在每个 $0<t_0\le t\le\tau$ 上，按该文的积分式与有界谱唯一性证明，$v(t)=e^{-(t-t_0)K_*}v(t_0)$。固定 $t>0$ 先让 $t_0\downarrow0$，强连续热群及原范数有界给 $v(t)=e^{-tK_*}\xi$。最后 $\xi_n$ 在 $E$ 中取弱极限 $w$，必有 $J(\tau) w=v(\tau)$。$J(\tau)$ 无核，取原范数及能量下半连续，使用 $\int_0^\tau\tanh t\,dt=\log\cosh\tau$ 得 (3)。

## 低谱的局部方程

以下固定 $0<\lambda<h$，$P=\mathbf1_{[0,\lambda]}(K_*)$。对 $\eta=P\eta$ 在 (3) 取 $\xi=e^{tK_*}\eta$。它属于 $E$，因为 $K_*$ 在所取谱上有界。于是
$$
       \boxed{\quad
        H_*[e^{(\tanh t)Q_*}\eta]\le
                     \lambda (\cosh t)^{-2h}e^{2t\lambda}\|\eta\|^2
                               \longrightarrow0 .
        \quad}                                                      \tag{6}
$$
记 $f_\eta=e^{Q_*}\eta$，只在有限半径段读取。它不必在整个 Hilbert 空间内。在任一有界半径的邻域，乘光滑紧支后 $e^{(\tanh t)Q_*}\eta$ 依 $E$ 范数收敛至 $f_\eta$ 的同一截断，因乘子和任一固定阶导数一致收敛。由 (6) 及形式局域性，
$$
           H_*(\psi,f_\eta)=0,\qquad
       \langle\psi,K_*\eta\rangle=-iL(e^{-Q_*}\psi,f_\eta)
                                                                    \tag{7}
$$
对每个有界半径 $\psi\in E$ 成立。前式用 Cauchy，后式用 (4) 的 $s=1$。含 $f_\eta$ 的配对都先在 $\psi$ 的支撑邻域截断，见[径向一次项](drift.md#径向一次项)。此处包括支撑碰到 $R=0$ 的测试，不把零端的边界条件删去。

## 恢复低谱上的对易

令 $Z_a=S_{-a}U_a$。$S,U$ 交换，由所取实现直接得到。$Z_a$ 与 $R,U_t$ 交换，并双向保持 $E$。还有
$$
                      H_*[Z_a\zeta]\le C_a H_*[\zeta]               \tag{8}
$$
对每个实 $a$ 成立。对 $a\ge0$ 用 (1) 所引的向外传播上界及 $S_{-a}$ 的精确缩放。一般地，由 $E$ 图界先有 $\|\zeta\|^2$ 的附加项，将 $\zeta$ 换为 $S_b\zeta$，用 $S_b Z_a=Z_a S_b$ 及 $H_*[S_b\zeta]=e^{-2b}H_*[\zeta]$，使 $b\to-\infty$ 消去该项。这证明负 $a$ 时亦有 (8)。

对 $\eta=P\eta$，将 $Z_a$ 用于 (6)，由 (8) 其极限仍为零。$Z_a$ 保持 $K_*$ 的形式域并与半径截断交换，故可沿 (7) 先作形式计算，
$$
 \begin{aligned}
   K_*(\psi,Z_a\eta)
        &=-iL(e^{-Q_*}\psi,Z_a f_\eta)\\
        &=-iL(e^{-Q_*}Z_{-a}\psi,f_\eta)
          =\langle\psi,Z_a K_*\eta\rangle .
 \end{aligned}                                                       \tag{9}
$$
中间的 $L$ 交换由[伸缩的弱导数 (4)](drift.md#径向一次项)及 $Z_a U_t=U_t Z_a$ 取得。因 $Z_a$ 与 $R$ 交换，测试支撑保持有界，局部配对也可这样用。由有界半径测试在形式域稠密，(9) 给 $Z_a\eta\in\operatorname{Dom} K_*$ 且 $K_*Z_a\eta=Z_a K_*\eta$。逐次应用得所有幂，$\|K_*^n Z_a\eta\|\le\lambda^n\|\eta\|$，故 $Z_a$ 保持 $P$ 的像。用 $-a$ 得满射，因而 $Z_a$ 在此低谱上为与 $K_*$ 交换的酉。

## 低谱上的热群是带权伸缩

对 $t\ge0$ 定义收缩
$$
              F_t=e^{-(1-e^{-2t})Q_*}U_t .
$$
因 $U_t^* R U_t=e^t R$，有 $F_t\eta=e^{-Q_*}U_t f_\eta$，右边在有限半径段上解释即可。取有界半径 $\psi\in E$，
$$
 \begin{aligned}
    \partial_t \langle\psi,F_t\eta\rangle
        &= i L(U_{-t}e^{-Q_*}\psi,f_\eta)\\
        &=-\langle e^{Q_*}U_{-t}e^{-Q_*}\psi,K_*\eta\rangle
          =-\langle\psi,F_t K_*\eta\rangle .
 \end{aligned}
$$
首式仍用[弱导数 (4)](drift.md#径向一次项)，在任意紧时间段上给 $f_\eta$ 作一次固定截断即可。第二式用 (7)，测试 $e^{Q_*}U_{-t}e^{-Q_*}\psi$ 有有界半径支撑且属于 $E$。在 $P$ 上 $K_*$ 有界，故取积分式迭代或用指数级数解得
$$
                   F_t P=e^{-tK_*}P .                               \tag{10}
$$
将[磁点不变式](drift.md#在整步上读取磁点)用于 $e^{-(1-e^{-2t})Q_*}$。该处的证明对任意非负乘数都适用，故由 $S_t\gamma=e^{dt}\gamma$，
$$
  \langle\gamma,e^{-tK_*}\eta\rangle
       =\langle\gamma,U_t\eta\rangle
       =e^{-dt}\langle\gamma,Z_t\eta\rangle\qquad(\eta=P\eta).
$$
按上节的低谱酉性，取 $P$ 子空间内的范数得到
$$
                      \|e^{-tK_*}P\gamma\|=e^{-dt}\|P\gamma\| .
$$
平方后是有界谱段上的 Laplace 变换恒等式，给 $P\gamma$ 的谱测度只支在 $d$。令 $\lambda\uparrow h$ 即证 (1)。全程只用 $Z_t$ 在此低谱上的作用，无需知道它对磁点本身的作用。
