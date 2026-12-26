# 磁高斯上的二次误差与一个短时刻的伸缩

**条件定理，研究推导待复核。** 取三维自由 XY 在 $\beta_\chi$ 的 [W](../normalization.md)。在质量重数空间采用[正振子谱底](../copy/oscillator.md)和[参照质量](../copy/equivalent.md)的记号，
$$
   d=\Delta-1/2\in(0,1/4),\qquad H=\mathsf M^2/4,\qquad
   Q=R^2,\qquad K=H+Q,\qquad E=\operatorname{Dom}\sqrt H .
$$
$R$ 是外楔交半径，$V=E\cap\operatorname{Dom}R$。物理伸缩为 $S_s$，角向酉群为 $Z_s$，$U_s=S_s Z_s$。要求与[参照质量的群条件](../copy/equivalent.md)相同，即 $b=B/2$ 有在形式域上表示它的自伴实现，$Z_s$ 在正半径为 $e^{-isb}$、在零半径为 $S_{-s}^0$，双向保持 $E$ 并在紧时间段图范数一致有界。这些条件可由[有限相对弱交换子界](../weakform/energy.md)获得。

## 结论

存在只依赖 $d$ 的 $\epsilon_d>0$，使下述输入足以推出全阶磁共形。给出 $E$ 上的非负闭形式 $A$，使
$$
   \boxed{\qquad
      |A-H|\le\epsilon_d H,\qquad
      A[U_s v]\le e^{-2ds} A[v]
                         \quad(v\in E,\ s\ge0).
   \qquad}                                                         \tag{1}
$$
差形式 $D=A-H$ 另须满足
$$
        D(e^{-itQ}v,e^{-itQ}w)=D(v,w)\qquad(t\in\mathbb R)           \tag{2}
$$
对有界半径支撑的 $E$ 输入成立。未假定 $A$ 由 $Z_s$ 保持。没有压强、真实能量的逐时收缩或相反方向的曲率符号要求。

一个应用是有限相对界给出
$$
              e^{-K_0|s|}H\le H[Z_s\,\cdot\,]\le e^{K_0|s|}H .
$$
若在**一个** $l>0$ 上满足
$$
       \boxed{\qquad
          e^{K_0 l}-1\le\epsilon_d,\qquad
          H[Z_l v]\le e^{2(1-d)l}H[v]\quad (v\in E),
       \qquad}                                                     \tag{3}
$$
便得共形。在所检时刻允许大于一的能量倍率；这与[一个任意时刻倍率至多一](../copy/periodic.md)的条件适用范围不同。不从 (3) 推断真实曲率有逐点下界。实际的角群估计仍待证。

核心估计涉及常数 $C_d$。令 $J$ 是用[一次 Hankel 对合](../atlas/causal.md#标量的一次坐标)写出的一次嵌入，$R_1$ 为相应半径。按[正振子高斯试验](../copy/oscillator.md#高斯向量和半径误差)，取一次热高斯 $g_t$，使 $v_t=Jg_t$ 等于 $e^{-tH}\gamma$ 乘固定正常数，$\|v_t\|=t^{-d/2}$；$\gamma$ 是磁点标签。记
$$
      \delta=\|R_1g_1\|^2-\|R v_1\|^2\ \ge0 .
$$
对任意满足 (2) 且 $|D|\le kH$ 的 Hermitian 形式，有
$$
                 \boxed{\quad |D[v_1]|\le C_d k\,\delta.\quad}      \tag{4}
$$
右边是完整的半径平方亏损。在单槽估计中通常只有 $\sqrt\delta$，不足以直接比较正振子的能量。下文先证 (4)，这一估计本身不用角群。

## 半径误差的能量范数

用一次半径 $r$，则 $g_t=c_d t^{-d}e^{-r^2/t}$，标量积权为 $r^{2d-1}dr$。记
$$
 \begin{gathered}
      T_t=J R_1^2g_t-Q v_t,\qquad H v_t=-v_t',\\
      R_1^2g_t=t^2g_t'+dtg_t,\qquad
      \mathcal E_j[w]=\|R_1^j w\|^2-\|R^j Jw\|^2\quad(j=1,2).
 \end{gathered}
$$
$\mathcal E_1,\mathcal E_2\ge0$ 由[同阈值的下区间比较](../atlas/causal.md#三种半径)。在 $g=g_1$ 上有 $\mathcal E_1[g]=\delta$。以下用 $C_d$ 表只依赖 $d$ 的有限上盖，各行允许增大。

对任一固定多项式 $P$ 有
$$
               \mathcal E_j[P(r^2)g]\le C_{d,P}\delta
                                   \qquad(j=1,2).                  \tag{5}
$$
先看 $j=1$。[质量差的乘子](../atlas/causal.md#质量差与零半径)是 $b_o(s)=1-\|\mathfrak u(s+i)\|^2$，$\mathfrak u$ 为解析收缩向量。在 $x=\log r$ 的 $dx$ 坐标，额外乘 $r$ 后的高斯为 $c_d e^{(1+d)x-e^{2x}}$。乘 $P(r^2)$ 只将原 Fourier 变换乘一个固定多项式，由对 $x$ 微分递推可见。按[单温度高斯及 Schwarz–Pick](../copy/oscillator.md#对一枚温度导数的控制)，$b_o(0)e^{-|s|}\le b_o(s)\le b_o(0)e^{|s|}$，而原 Fourier 模平方经归一具有全部 $|a|<\pi/2$ 的指数矩。若 $b_o(0)=0$ 则 $b_o$ 恒零，否则以这两个界比较即得 (5) 的第一项。第二项用
$$
      0\le\mathcal E_2[w]\le 2\Re\mathcal E_1(R_1^2w,w),
$$
即展开 $\|J R_1^2w-QJw\|^2\ge0$，再用 $\mathcal E_1$ 的 Cauchy。

断言
$$
        \|T_t\|\le C_d\sqrt\delta\, t^{1-d/2},\qquad
        \sqrt{H[T_t]}\le C_d\sqrt\delta\, t^{(1-d)/2}.               \tag{6}
$$
由物理伸缩只须证明 $t=1$。范数用上面的平方恒等式和 (5)。记 $H_1$ 为一次坐标的质量平方除以四。对 $v=Jg$，由[径向切开式](../copy/harmonic.md#半径截断的基本式)，有
$$
         H[Qv]=\Re\langle H v,Q^2 v\rangle+Q[v] ,
$$
一次半径上也有相同等式。可先给 $r^2$ 作远端光滑截断，对截断之差再用切开式；$v$ 有全部 $R$ 矩，乘子的导数上盖 $C r$，故按 $E$ 收敛。于是
$$
 \begin{aligned}
     H[T_1]
        &=H[Qv]-H[J R_1^2g]+2\Re\langle HJ R_1^2g,T_1\rangle\\
        &=-\Re\mathcal E_2(H_1g,g)-\delta
                                  +2\Re\mathcal E_1(H_1R_1^2g,g).
 \end{aligned}                                                      \tag{7}
$$
$H_1g,H_1R_1^2g$ 均为 $r^2$ 的多项式乘高斯。由 (5) 得 (6)。物理伸缩还说明 $T_t$ 在 $E$ 中连续。

## 两个温度中只给小的那个加权

由 (2) 及[参照形式的乘子搬移](../copy/equivalent.md#参照能量的热算子)，对 $u\ge0$ 有
$$
             D(e^{-uQ}v,w)=D(v,e^{-uQ}w)\qquad(v,w\in E).
$$
具体地，先对有界半径用相位的 Fourier 积分，再按半径截断的图收敛撤去支撑。并且 $0\le u\le2$ 时
$$
             \sqrt{H[e^{-uQ}v]}\le\sqrt{H[v]}+C\|v\|
$$
由[径向相位估计](../modular/pencil.md#局部相位的精确系数)的 Fourier 积分得到。

写 $F_t=t^d e^{-(1-1/t)Q}v_t$，$t\ge1$。在 Hilbert 空间求导给
$$
         F_t'=t^{d-2} e^{-(1-1/t)Q} T_t .
$$
右边在有界时间段上是 $E$ 连续的，故积分恒等式也在 $E$ 中成立。由 $|D|\le kH$，有 $|D(v,w)|\le k\sqrt{H[v]H[w]}$。把指数权全移到第一槽，得到
$$
      |D(v_1,F_t)|\le C_d k\,t^{(d-1)/2},\qquad
      |D[F_t]|\le C_d k\,t^{d-1/2}.
$$
这里用了 $\sqrt{H[v_t]}=C_d' t^{-(1+d)/2}$、$\|v_t\|=t^{-d/2}$，两项都趋零。故
$$
        D[v_1]=\lim_{N\to\infty}D\left[
                    \int_1^N t^{d-2}e^{-(1-1/t)Q}T_t\,dt\right].
$$
在 $1\le s\le t$ 的两槽配对中，将两个高斯乘子都移到 $T_s$ 一侧，按 (6) 得
$$
        |D(e^{-(1-1/s)Q}T_s,e^{-(1-1/t)Q}T_t)|
                     \le C_d k\,\delta\, s^{1-d/2} t^{(1-d)/2}.
$$
积分上盖只多出
$$
       2\int_1^\infty t^{(d-3)/2}
                       \int_1^t s^{d/2-1}\,ds\,dt<\infty
                                     \qquad(d<1/2).
$$
这证明了 (4)。此处 $C_d$ 固定为上述证明给出的一个常数。

## 参照振子的低谱也是实际低谱的一部分

取 $A$ 满足 (1)–(2)，暂只要求 $0<\epsilon_d<1/2$。写 $K_A=A+Q$，$P=\mathbf1_{[0,d)}(K_A)$。对每个 $\lambda<d$ 和 $\eta=\mathbf1_{[0,\lambda]}(K_A)\eta$ 有
$$
      A[e^{sQ}\eta]\longrightarrow0\qquad(s\uparrow1).               \tag{8}
$$
说明[低谱局部零能定理](../copy/harmonic.md)应用于 $A$ 的理由。由 (2)，$A$ 与 $H$ 有相同的相位一次项 $L=i[Q,H]$ 和二次项，因而 $L=i[Q,A]$ 也按相同形式成立。导数平方的切开式及相对于 $R$ 的余弦速度仍成立，如[参照能量的热算子](../copy/equivalent.md#参照能量的热算子)中由指数共轭所证，那里对这些性质只用形式域等价及 (2)。由[径向弱导数](../copy/drift.md#径向一次项)和 (1)，
$$
               \Im L(Aw,w)\ge d A[w]
$$
在 $R$ 支撑有界的 $\operatorname{Dom} A^2$ 测试成立。确实比较 $A[U_t w]-A[w]$ 与 $2\Re\langle Aw,(U_t-1)w\rangle$，右导数按弱导数公式计算，$Aw$ 有同样支撑由有限传播成立。于是低谱定理的相位、传播、一阶曲率和域假设齐备，给 (8)。这里不要求 $Z_s$ 保持 $A$。

由 (8)，对任意 $\xi\in E$，
$$
    D(\xi,\eta)=D(e^{-sQ}\xi,e^{sQ}\eta)
                    \longrightarrow 0 ,
$$
因 $A,H$ 等价且第一槽的 $E$ 范数一致有界。因此 $K\eta=K_A\eta$，再让 $\lambda\uparrow d$，有 $KP=K_A P$。这给 $P$ 约化 $K$，但没有说 $P$ 收尽 $K$ 的低谱。

另有 $P\gamma=0$。由[磁迹插值](orbit.md#用磁迹看预解向量)和 $e^{-sQ}\gamma=\gamma$，
$$
        |\langle\gamma,\eta\rangle|
           \le C\|e^{sQ}\eta\|^{1-d} H[e^{sQ}\eta]^{d/2}
           \le C_\lambda (1-s)^{(d-\lambda)/2}\|\eta\| .
$$
这里第二式用了[低谱证明](../copy/harmonic.md)中的定量值，范数上盖为 $C_\lambda(1-s)^{-\lambda/2}\|\eta\|$，能量上盖为 $C_\lambda(1-s)^{1-\lambda}\|\eta\|^2$，后者由 (8) 的同一论证给出。取极限即得。

## 实际的高斯试验

将[正振子磁迹证明的最后一步](../copy/oscillator.md#沿低谱积分)用于本页的 $P$。其中的微分方程及初值只须 $P$ 约化 $K$、$0\le KP\le dP$ 和 $P\gamma=0$，不要求它是 $K$ 的整个低谱投影。具体把 $Pv_t$ 代入该文的 $F(t)$，所有高斯误差仍是实际 $T_t$，得
$$
                (1+d/2)\|Pv_1\|\le2.21\sqrt\delta .
$$
由谱定理有 $K_A\ge d(1-P)$。因此
$$
 \begin{aligned}
       \delta-D[v_1]
          &=d-\langle v_1,K_Av_1\rangle
                \le d\|Pv_1\|^2
                \le \alpha_d\delta,\qquad
         \alpha_d=\frac{d\,(2.21)^2}{(1+d/2)^2}<1 .
 \end{aligned}
$$
$K_A$ 的读数取形式意义。若 $\delta>0$，必有
$$
                      D[v_1]\ge(1-\alpha_d)\delta .                 \tag{9}
$$
因此即使不用相对小量，只要有 (1) 的第二项、(2)、$A$ 与 $H$ 一致可比，并在这一枚高斯上有 $D[v_1]<(1-\alpha_d)\delta$，也足够排除正亏损。由 (4) 取 $\epsilon_d<\min(1/2,(1-\alpha_d)/C_d)$ 即得原结论。若 $\delta=0$，由[一次谱序的严格角差](../copy/oscillator.md#高斯向量和半径误差)直接得到共形。

## 一个短时刻

在 (3) 下令
$$
     A[v]=
     \frac{\int_0^l e^{-2(1-d)r}H[Z_r v]\,dr}
                {\int_0^l e^{-2(1-d)r}\,dr}.
$$
它与 $H$ 一致可比且满足 (1) 第一项。$Z_r$ 保持 $Q$，与 $U_s$ 交换，故每份 $H[Z_r\,\cdot\,]$ 有相同的相位一次、二次系数，见[参照形式的构造](../copy/uniform.md#参照形式的构造)。所以 (2) 成立。固定 $v$ 时记 $F(r)=e^{-2(1-d)r}H[Z_r v]$，则 (3) 在输入 $Z_r v$ 上给 $F(r+l)\le F(r)$。于是 $\int_t^{t+l}F\le\int_0^lF$ 对每个 $t\ge0$ 成立，得到 $A[Z_t v]\le e^{2(1-d)t}A[v]$。又 $S_t$ 与 $Z_r$ 交换且在 $H$ 中按 $e^{-2t}$ 缩放，故有 (1) 的第二项，证明 (3) 的推论。
