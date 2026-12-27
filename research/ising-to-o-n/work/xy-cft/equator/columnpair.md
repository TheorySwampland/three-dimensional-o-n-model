# 在共同参照律下恢复一份实际概率差

**研究推导，待复核。** 取[有限盒换律](overlap.md)的两份实际细报告律 $p,q$，粗律 $p',q'$，用共同通道 $K$。细表写 $A$，粗表 $Y$。各律有匹配分隔。设细表各有一份共同 $u$ 阶指数尾势 $F_p,F_q$ 给出真实根对数比。令 $V=F_p^\sharp-F_q$，换律用 $q$ 作参照。此页不需这两份势已经按[熵势方程](balance.md)传递。后文的余差仍用[条件 (1)–(2)](overlap.md#实际假设和距离)中的 $d,\rho,s,\gamma$。

## 先还原整盒的对数

取 $B_N$ 粗盒所用的全部细位置 $\Lambda$，$C,\Omega$ 为 $B_{\lfloor N/4\rfloor},B_{\lfloor N/2\rfloor}$ 分别所用的细位置。取 $R=\lfloor bN/10\rfloor$。在各自的律上有
$$
    \boxed{\quad
        \log p(A_\Lambda)
            = \sum_{x\in\Omega} \tau_x(F_p)_{\le R}
                   +B_p(A_{\Lambda\setminus C})+O_{u_1}(e^{-cN}).
       \quad}                                                       \tag{1}
$$
$1<u_1<u$ 任取，$\log p(A_\Lambda)$ 指给定串的概率的对数，$(F_p)_{\le R}$ 表截取半径不超过 $R$ 的层。$B_p$ 在 $u$ 阶下为 $O((1+N)^3)$。另有 $q$ 版。

确实，先给出 $C$ 外的全体细字母。用[有限次改写的恒等式](../analytic/entropy.md#给同一份外部再放开)，$\log p(A_C\mid A_{C^c})$ 等于所有碰到 $C$ 的平移层之和加上一个只读 $C^c$ 的函数。$\Omega$ 内半径不超过 $R$ 的层中若有不碰 $C$ 的项，也可一同记入并改外部函数。未留的层在 $u$ 阶至多 $Ce^{-cN}$，因其半径至少 $c_b N$，每层所用平移数是半径的多项式。再把条件对数换为 $\log p(A_C\mid A_{\Lambda\setminus C})$。两种条件概率在实际 $A_C$ 上的对数差在任意固定有限阶指数小，理由为[完整报告环分隔 (1)](../relative/matched.md#结果)，以及[条件对数与全变差](../analytic/entropy.md#先看补读的局部对数密度)。单点正底只给整盒对数 $C(1+N)^3$ 的界，已经足够。

令 $X=\log p(A_\Lambda)-\sum_{x\in\Omega}\tau_x(F_p)_{\le R}$。由上一步，$X-E_p[X\mid A_{C^c}]$ 在 $u_1$ 阶指数小，且 $X$ 只读 $\Lambda$、$u$ 阶至多 $C(1+N)^3$。比较 $E_p[X\mid A_{C^c}]$ 与 $B_p=E_p[X\mid A_{\Lambda\setminus C}]$ 时，$X$ 所用的环字母都已给出，只有 $A_C$ 的条件律变化。将 $X$ 截到 $e^{\eta N}$，取 $\eta$ 充分小；截幅以内用同一完整环的平均条件全变差，截幅以外用 $u$ 阶矩。得 (1)。不需要在两份外部不同时沿改写路径比较中间记录。

## 取一份连续的局部泛函

记 $\Pi_l^q$ 为给出 $B_l$ 全部细字母后的投影，$\Pi_{-1}^q=0$。在 $q$ 的层测试上定义
$$
       \mathcal W_{p,q}(f)
          =\sum_{l\ge0} E_q\left[2g_{B_l}
                           (\Pi_l^q-\Pi_{l-1}^q)(f-E_q f)\right] .
$$
粗位上定义 $\mathcal W_{p',q'}$。这是一个有号线性泛函，在常数上为零。对共轭指数 $\rho'=\rho/(\rho-1)$，
$$
 \begin{aligned}
   |\mathcal W_{p,q}(f)|
       &\le C d\sum_l(1+l)^a
                       \|(\Pi_l^q-\Pi_{l-1}^q)f\|_{\rho'},\\
   |\mathcal W_{p,q}(f)-(p-q)f|
       &\le C d^{\min(2,\rho)}(1+r)^C\|f\|_\infty
                             \qquad(f\text{ 只读 } B_r).
 \end{aligned}                                                      \tag{2}
$$
确实 $p_B-q_B-2g_B q_B=2g_B^2\mu_B$，对各层逐一相加即可。这样在 $q$ 上定义的整表测试无须有 $p$ 上的版本。

令 $\mathcal L f=E_q[f\mid Y]$，定义
$$
           \mathcal B_q(f,V)=\sum_{x\in\mathbb Z^3}
                         E_q[(f-\mathcal L f)\,\tau_x V] .          \tag{3}
$$
$\tau_x V$ 是细字母的平移。对局部有界 $f$，(3) 对有任一 $s>1$ 的足够高多项式层权的 $V$ 绝对可和，由[完整后验的条件协方差](../relative/variation.md#势的条件协方差)。具体地，对 $f$ 和 $V$ 半径 $r,l$ 的层，在 $|x|\le C_b(1+r+l)$ 用 Hölder；之外有完整粗环，中间的指数分隔在各自稍高矩下仍成立，用[两次截幅](overlap.md#换律和局部后验)。因而对任一 $s>1$ 及 $p_0>s/(s-1)$，有固定 $M$ 使
$$
                   |\mathcal B_q(f,V)|\le
                        C\|f\|_{p_0,M;q}\|V\|_{s,M;q}.             \tag{4}
$$
常数和普通平移差的 $\mathcal B_q$ 都为零。

## 结论

对半宽 $r$ 的有界细柱测试，有
$$
 \boxed{\quad
   \mathcal W_{p,q}(f)=
       \mathcal W_{p',q'}(\mathcal L f)+
         \mathcal B_q(f,V)+O((1+r)^C d^\gamma\|f\|_\infty).
       \quad}                                                       \tag{5}
$$
$\mathcal L$ 只取 $q$ 的后验。这里 $V$ 是[超一次中心估计](secant.md)中相同的势，或在真格上按 (1) 使用的原势。不把两份真实历史的全局对数比作线性化。

取 $N=\lceil C_1(r+\log(e/d))\rceil$，$C_1$ 充分大。可设 $\|f\|_\infty\le1$，记 $f_N=E_q[f\mid Y_{B_N}]$。按[局部后验 (8)](overlap.md#换律和局部后验)，在 $\mathcal W_{p',q'}$ 中可用 $f_N$ 代替 $\mathcal L f$，误差 $O(d^3)$。确实各个超过 $N$ 的投影层在 $\rho'$ 阶仍有指数。用 (2) 还原概率差，两项之差正是
$$
                           (p-q)(f-f_N)
$$
至所记余项。这里只需 $\Lambda$ 上的细律和一个相同的粗通道。因此它又等于
$$
           E_q[(f-f_N)(\log p(A_\Lambda)-\log q(A_\Lambda))]
                        +O((1+N)^C d^{\min(2,\rho)}) .             \tag{6}
$$
在 $|g_\Lambda|\le1/3$ 用 $p_\Lambda/q_\Lambda-1=\log(p_\Lambda/q_\Lambda)+O(g_\Lambda^2)$；其外先在两份原律分别用 $|f-f_N|\le2$，再在 $q$ 用对数 $C(1+N)^3$ 的上盖，坏事件概率给 $O((1+N)^C d^\rho)$。

在 (6) 的 $p$ 对数前可补共同盒好事件。按 (1) 及[换律的同一盒 (5)](overlap.md#将一份实际变量读在另一份律上)将括号换成
$$
        \sum_{x\in\Omega}\tau_x V
             +B_p^\sharp(A_{\Lambda\setminus C})
             -B_q(A_{\Lambda\setminus C}) .
$$
误差与 (5) 相容。此处 $B_p^\sharp$ 只用 $\Lambda\setminus C$ 上的好事件，和整盒好事件不同的部分在 (2) 型 Hölder 费用内。若 $r$ 超过 $\log(e/d)$，上述截断比较中的 $D$ 一律可换为 $N$，每项额外费用仍为 $1+r$ 及 $\log(e/d)$ 的固定幂，后一个因子由严格指数余量吸收。两份外部项在 $q$ 下乘 $f-f_N$ 后由中间完整粗环指数小，应用[匹配分隔 (1)](../relative/matched.md#结果)时保留外面的全部细字母，给定的粗字母在两端可一并加入。其余项按 (4) 的逐层证明可把 $f_N$ 换成 $\mathcal L f$，把 $\Omega$ 放大到全格，误差 $O(e^{-cN})$。得 (5)。
