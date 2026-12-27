# 用末图亏损的四次方根比较任意两个子窗

**研究推导，待复核。** 同[两个辅助角](../returnpath/phase.md#有限图结论)的有限零场铁磁球面图，固定整数 $N\ge2$，实色二点 $V$，$z=(X+\mathrm i Y)/\sqrt2$。读从非负窗 $i$ 到非负窗 $f$ 的一条普通桥，只要求 $V(i,f)>0$。末图加星号，期望按桥质量归一。写
$$
 \begin{gathered}
      L(g)=V(i,g)/V(i,f),\quad M(g,k)=\mathbb E_{if}V_*(g,k),
      \quad \Delta(g,k)=V(g,k)-M(g,k),\\
      A=\Delta(f,f),\qquad
      e=\mathbb E_{if}\left[V_*(f,f)^2-\langle X_f^4\rangle_*/3\right],
         \qquad \eta=e^{1/4},\qquad
      \beta_g=\sqrt A\,L(g).
 \end{gathered}
$$
这里 $A\ge0$，可把 $A$ 换成当前图同窗配分的第一倒根 $\lambda=\gamma(f,f)$，两者之差至多 $\eta^2$。

## 结论

对所有 $0\le g,k\le f$，
$$
 \boxed{\begin{aligned}
    |\Delta(g,k)-\beta_g\beta_k|
            &\le C\eta(\beta_g+\beta_k+\eta),\\
             \beta_g\beta_k
            &\le(16+\delta)M(g,k)
                         +C_\delta\eta(\beta_g+\beta_k+\eta)
                         \qquad(\delta>0).
 \end{aligned}}                                                     \tag{1}
$$
若 $\min(\beta_g,\beta_k)>C'_\delta\eta$，则有不带加性误差的
$$
                      \beta_g\beta_k\le(16+\delta)M(g,k).           \tag{2}
$$
所有常数与窗、起端响应、分量数及图无关。按 $V(f,f)\le K$ 读，(1) 第二行把[有限图的五分之一次幂](../returnpath/phase.md#有限图结论)提高到四分之一次幂，且在两个子窗响应都小时保留了额外因子。它仍不足以处理任意小的单格点相对量。

## 首根与条件均值

沿用[两类场源](pencil.md)的 $\gamma_j$。先证对全部 $0\le g,k\le f$，
$$
           \boxed{\quad
           |\gamma(g,k)-\Delta(g,k)|\le C\sqrt e,\qquad
               \sum_{j\ge2}\gamma_j(f,f)^2\le e .
                  \quad}                                          \tag{3}
$$
用[一次变终窗 (2)–(3)](../returnpath/phase.md#一次变终窗及一侧荷源)。在正负源分别为 $g,f$ 时，得 $0\le\gamma(g,f)-\Delta(g,f)\le\sqrt e$。两源同为 $f$ 时还得到第二式。将负源换为 $f+k$ 时，换桥的密度至多为二，变窗后的末图亏损期望至多 $C e$，新旧 $V_*(g,f+k)$ 均值之差由所引方差界至多为 $C\sqrt e$。故
$$
             |\gamma(g,f+k)-\Delta(g,f+k)|\lesssim\sqrt e .
$$
由[两项和 (5)](spike.md#由同轴恢复两轴)在第二个方向拆开首根，费用至多为 $\gamma_2(g,f+k)\le 2\gamma_2(f,f)\le2\sqrt e$，相减即得 (3) 首式。这里从未按 $i\to k$ 的小质量作除法。

已知的[方向判别式 (5)](../returnpath/phase.md#方向的误差)在第一枚窗取 $f$ 后给
$$
       |\Delta(g,f)-A L(g)|\le C(\sqrt e+\sqrt A\,e^{1/4}).
$$
确实该式中的 $w_0=g-L(g)f$ 受 $f$ 支配，带终点因子的两份协方差均由末图方差支付 $C\sqrt e$。若 $\lambda>\eta^2$，除以 $\sqrt\lambda$，用 $|\lambda-A|\le\eta^2$ 及 (3) 即得
$$
                |u(g)-\beta_g|\le C\eta,\qquad
                   u(g)=\gamma(g,f)/\sqrt\lambda .
                                                                    \tag{4}
$$
若 $0<\lambda\le\eta^2$，两项本身均至多为 $\eta$。$\lambda=0$ 时所有子窗的首根都为零，(3) 直接给结论。

## 代入首根比较

由 $\sqrt{\gamma_2(f,f)}\le\eta$，[分裂界 (1)](pencil.md#结论)给
$$
          |\gamma(g,k)-u(g)u(k)|
                       \le C\eta(u(g)+u(k)+\eta).
$$
合用 (3)、(4) 得 (1) 首行。再由[去掉首根后的背景 (1)](tail.md#结论)，
$$
       u(g)u(k)\le (16+\delta)\{V(g,k)-\gamma(g,k)\}
                                +C_\delta\eta(u(g)+u(k)).
$$
第二次用 (3)、(4) 得 (1) 第二行。先将 $\delta$ 换小，再把误差吸收入左边即为 (2)。若以 $\lambda$ 替 $A$，仍由 (4) 的同一估计得到两式。
