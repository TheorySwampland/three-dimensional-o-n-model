# 终点单面读数的两部分

**研究推导，待复核。** 沿用[可变停止层](surface.md)。$X=DB/g$，$g=g_k$，$\ell=\ell_k$。令
$$
                         R_*=\lceil g^{-17/18}\rceil .
$$
取[终点盒的余量](surface.md#终点测度) $w_k\ge 100a_k R_*$。则对 $Q$ 内任一面 $p$ 和任意固定 $\delta>0$，
$$
    \boxed{\quad
        \limsup_{n\to\infty}
          c_k\int_{G_k(C)}
               \mathbf1_{\{|X_p|>\delta\ell^2\}}\,d\mathsf b_k
                                       \le C' e^{-c_\delta\ell^4} .
    \quad}                                                         \tag{1}
$$
这是相对于**原带荷配分**的估计，常数与 $N,k$、荷位置和所读面无关。$k$ 取充分大。一个部分用带权历史的归一化，另一部分只用[细管粗上界](strip.md#结论)。

## 有限支撑的 Maxwell 变分

存在中心在 $p$、半径 $2R_*$ 内的一份实键角方向 $w$ 及面表 $v$ 使
$$
   \begin{aligned}
       &\|w\|_1\le C R_*,\qquad
         \|Dw\|_2+\|w\|_\infty\le C,\qquad
              \|v\|_2\le C R_*^{-3/2},\\
       & X_p=(B/g,H_k w)+(v,X).
   \end{aligned}                                                    \tag{2}
$$
第二行的 $B$ 取从 $Q^+$ 上的曲率作确定的线性延拓后所得实势，$v$ 只读 $Q^+$。$H_k$ 为[纯角核 (4)](pole.md#自由-maxwell-提升与线性项)。

先在全环面取 $w_\infty$ 满足 $H_k w_\infty=D^*\delta_p$。在非零频率上可逆的是 $H_k+\nabla\nabla^*$，其中 $\nabla$ 为站到键的差分，$D$ 为键到面的外差分。对 $D^*\delta_p$ 作用这个逆，取零频为零即得。确实 $H_k$ 消去梯度和常量，对横向空间有
$$
          c D^*D\le H_k\le C D^*D .
$$
这是[纯角能量的频率比较](../current/heavy.md#纯角能量的长波归一)，下界也直接由[细面平均的收缩](../diagonal/projection.md#有限环面)给出。由此有一致的点态界
$$
       |w_\infty(x)|\le C(1+d(x,p))^{-2},\qquad
           |\nabla_{\rm lat} w_\infty(x)|
                              \le C(1+d(x,p))^{-3}.                 \tag{3}
$$
这里 $\nabla_{\rm lat}$ 对所有键分量取普通一步差。

给出 (3) 的频率证明以保留有限环面的一致性。以面起点为原点取离散 Fourier 变换，频率步长为 $\rho$。$H_k$ 平移不变且有一致指数行尾，故符号任意固定阶的差分除以相应 $\rho$ 的幂后有界。符号在零点为零，在格频上有 $O(|\theta|^2)$ 上界，故归一一次差分为 $O(|\theta|+\rho)$。例如用最短位移代表延拓符号，其二次导数有界，对零点与相邻频率用 Taylor 即得。在 $|\theta|\asymp b\ge C_0\rho$ 的二进壳，逆的第 $l$ 阶归一差分至多 $C_l b^{-2-l}$，用两逆之差的恒等式归纳。乘 $D^*\delta_p$ 后为 $C_l b^{-1-l}$。用光滑壳分割并沿位移最大分量离散分部求和四次，得到第 $m=0,1$ 阶空间差分的贡献至多 $C b^{2+m}(1+b d)^{-4}$。最内壳直接取 $C\rho^{2+m}$，因只有固定个格频。求和得 (3)。

取在半径 $R_*$ 内为一、$2R_*$ 外为零、梯度至多 $C/R_*$ 的截断乘 $w_\infty$ 得 $w$。由 (3) 有 (2) 的前两项，且
$$
                    \|D(w_\infty-w)\|_2\le C R_*^{-3/2}.
$$
如[管平移的能量估计](strip.md#与无荷密度比较)，用双倍盒反射及物理截断作实势延拓，$\|DB/g\|_2\le C\|X\|_{2,Q^+}$。因此 $(B/g,H_k(w_\infty-w))$ 在闭曲率上是范数至多 $C R_*^{-3/2}$ 的线性形式，可正交延拓到全部面表。得到 (2)。$w$ 的支撑及 $v$ 的支撑都在 $Q^+$，只有 $w$ 要局限在半径 $2R_*$ 内。

## 剩余方差

在 (2) 末项上，按[细管上界 (1)](strip.md#结论)对 $\pm t v$ 用指数 Markov 不等式，再用[停止层常数 (2)](surface.md#终点测度)，
$$
 \begin{aligned}
    &\limsup_n c_k \int_{G_k(C)}
               \mathbf1_{\{|(v,X)|>\delta\ell^2/2\}}\,d\mathsf b_k\\
    &\qquad\le 2\exp\{C(1+k)+C\ell^C g^{-8/3}
                      -t\delta\ell^2/2+C t^2 R_*^{-3}\}.
 \end{aligned}
$$
取 $t=c'\delta\ell^2 R_*^3$，$c'$ 为足够小常数。$R_*^3\ge g^{-17/6}$，而 $17/6>8/3$，故右边至多 $C e^{-c_\delta\ell^4}$。这里允许 $v$ 依赖格子与环面，真空上界在有限体积统一。

## 局部平移

记 $J_w=(B/g,H_k w)$，使用 (2) 中的延拓代表。取 $|t|\le\ell^2$，在[真实终点角变分 (6)](surface.md#终点角平移)置 $B'=B-tg w$，标量不变。比较时对 $X'=X-tDw$ 可用此代表，换别的实延拓只差指数尾。位移支在 $Q^+$ 内，距边界有 $c R_*$ 以上余地。$|D w|\le C$ 保证新表在 $G_k(C')$，且原条件仍有余量。将 (6) 与 $\mathsf b_k$ 的定义合用，真空标量行消去，得到
$$
       \log\frac{d\mathsf b_k(Z,B')}{d\mathsf b_k(Z,B)}
           \ge t J_w-C t^2-C|t|-o(1).                             \tag{4}
$$
这里 $(w,H_k w)\le C$ 给二次项，$\widehat L_k$ 的改动至多 $C |t|$，由其确定面系数界。余下 $\widehat S_k^A$ 对每枚实际键角的导数绝对值至多 $C\ell^C$。这对正常行已在[管平移](strip.md#与无荷密度比较)中使用，对内核由[真空路径输运](patching.md#局部读数)直接得到。故这部分的总改动至多
$$
                  C\ell^C |t| g\|w\|_1
                              \le C'\ell^{C'} g^{1/18}=o(1).
$$
若 $p$ 靠近 $Q$ 边界，以上平移支撑仍远离实际标记盒壁。终点比较只需该支撑距 $Q^+$ 边界大于所需的 $C_0 r_k$，故[终点角平移](surface.md#终点角平移)的证明不变。

对 $J_w>\delta\ell^2/2$ 用 $t=\min(1,c''\delta)\ell^2$，$c''$ 足够小。在此事件上 (4) 至少为 $c_\delta\ell^4$。由于是固定 Haar 平移，像集的 $c_k\mathsf b_k$ 质量按[停止层比较 (2)](surface.md#终点测度)至多为常数。负尾相同。结合剩余方差的估计就得到 (1)。两处互补的要求是 $R_*^3\gg \ell^C g^{-8/3}$ 和 $\ell^C g R_*\ll1$，选择 $17/18$ 给二者都留出固定幂余量。
