# 三分量大圈的指数尾和三分之二阶以下的中偏差

**研究推导，待复核。** 取[三分量负轴比较](rate.md#结论)的假设和记号，包括三维最近邻零场球面、偶周期磁化率端点同温周期热力学极限、W、$3/2<\rho<2$ 的宽二荷纪录、向外幂、有效尺度及合格初表。使用[全混色分离矩](../fock/palette.md#结论)。联合聚点在每个固定的壳数 $n$ 先取，$\mathbf P$ 为以真实终点权 $\chi(B)/m$ 加权的概率，$m$ 有统一正底。

## 结论

沿用[正态涨落](normal.md#结论)的 $x_{\gamma i}$ 和 $x_\gamma=\sum_i x_{\gamma i}$，它们分别是弱桥后抽取的圈 $\gamma$ 在第 $i$ 壳及全部所取壳上的归一时间。存在 $c,C>0$，使
$$
       \boxed{\qquad
             \mathbf P\{\sup_\gamma x_\gamma\ge r\}
                           \le C n e^{-c r}\qquad(r\ge1).
              \qquad}                                              \tag{1}
$$
设 $\epsilon=\pm1$，$n\to\infty$，$n^{-1/2}\ll t\ll n^{-1/3}$，这里 $\ll$ 表比值趋零。则实际弱桥的锥壳时间 $\ell$ 满足
$$
       \boxed{\qquad
          \log\mathbf E e^{\epsilon t(\ell-n)}
                         =\tfrac12 V_n t^2+o(n t^2).
              \qquad}                                              \tag{2}
$$
特别在 $V_n\gtrsim n$ 时，任取 $\sqrt n\ll d_n\ll n^{2/3}$，
$$
            \log\mathbf P\{\epsilon(\ell-n)\ge d_n\}
                         =-(1+o(1))\frac{d_n^2}{2V_n}.             \tag{3}
$$
$V_n$ 为[参考方差](variance.md#结论)，例如共同方向夹角至多 $\pi/3$ 时满足该下界。

## 一枚圈的总时间

令 $w(u)=\sum_{j\ge0}u^{3j}/(3j)!$。任取壳号的非空子集 $I$，写 $x_\gamma(I)=\sum_{i\in I}x_{\gamma i}$。由[单区开盘 (2)](../fock/unity.md#wick-真空下的开盘)取小正数 $z_0$，
$$
              \mathbf E \prod_\gamma w(z_0 x_\gamma(I))
                                      \le C e^{C |I|}.
$$
确实弱桥指数至少为一，壳核及开链估计在选定子集上照用。因 $\log w(u)\gtrsim\min(u^3,u)$ 于 $u\ge0$，有
$$
        \mathbf P\{\sup_\gamma x_\gamma(I)\ge r/2\}
                                 \le C e^{-c_0 r+C_0 |I|}.
$$
只须考虑充分大的 $r$。取 $a=\lfloor\delta r\rfloor$，$\delta$ 固定充分小。对每个壳号为心、左右各延伸 $a$ 个壳号的区间应用上式。除去概率 $C n e^{-c r}$ 的事件，各圈在每个这样的区间的时间都小于 $r/2$。

若此时仍有 $x_\gamma\ge r$，则从该圈每个壳向距离大于 $a$ 的壳至少还看见 $r/2$ 的时间。故
$$
       \sum_{\beta}\sum_{|i-j|>a}x_{\beta i}x_{\beta j}
                                               \ge r^2/2 .
$$
由[异壳二访 (2)](normal.md#末图上的圈不能同时在许多远隔的壳上花时间)，左边期望至多 $C n 2^{-a}$。得 (1)。

## 在更小剂量下除去圈权

写 $X=\ell-n$，$W(z)=\prod_\gamma w(z x_\gamma)$。由[单区公式](../fock/unity.md#wick-真空下的开盘)和[参考方差 (1)](variance.md#结论)，对小实 $z$ 有
$$
         \log\mathbf E[e^{z X} W(z)]
                   =\tfrac12 V_n z^2+O(|z|+n |z|^3).               \tag{4}
$$
取对数的是期望，负实轴上的被积函数可变号。开链的对数由参考方差公式选实支，三次及以上真空指数由壳算子支付。由[两侧偏差 (2)](bell.md#结论)和 (4) 正轴，对 $0<s\le c$，
$$
   \mathbf E W(s)\le C e^{C n s^2},\qquad
   \mathbf E \big(|e^{\pm s X}|^2+|e^{\pm s X} W(\pm s)|^2\big)
                                     \le C e^{C n s^2}.             \tag{5}
$$
事实上 $\log w(u)\asymp\min(u^3,u)$ 于非负轴，故存在固定 $A$ 使 $w(u)^4\le w(Au)$。以 $W(s)\le[e^{AsX}W(As)]^{1/4}e^{-AsX/4}$ 作 Hölder 即得首式。第二式再用 $|W(\pm s)|\le W(s)$ 及 Cauchy。

选一个比 $t$ 大的剂量 $s$ 使
$$
        s/t\to\infty,\qquad
         s(n t^2+\log n)\to0 .
$$
这是因为 $n t^3+t\log n\to0$。由 (1) 和 (5)，除去一份概率至多
$$
        C n e^{-c/s}+C e^{-n s^2}
$$
的事件，有 $\max_\gamma x_\gamma\le1/s$，且 $\log W(s)\le C' n s^2$。因此在所余事件上
$$
 \begin{aligned}
       \sum_\gamma x_\gamma^3&\le C n/s,\\
       W(\pm t)&>0,\qquad
                 |\log W(\pm t)|\le C n t^3/s=o(n t^2).
 \end{aligned}
$$
首行用 $s x_\gamma\le1$，次行用 $t x_\gamma\le t/s\to0$。对两种读数 $e^{\pm t X}$ 和 $e^{\pm t X}W(\pm t)$，被去掉部分的绝对积分由 Cauchy 和 (5) 均为 $\exp(-\omega_n n t^2)$，其中 $\omega_n\to\infty$。由 (4) 与 $V_n\ge0$，这小于任一读数的主项。故在期望中除去 $W(\pm t)$ 只带来 $o(n t^2)$ 的对数误差，给出 (2)。最后按[四分量的倾斜证明](moderate.md#倾斜到目标时间附近)在 $t\asymp d_n/V_n$ 使用 (2)，即得 (3)。

这里 $n t^3\to0$ 用于使单个过大圈的上界小于待算的尾概率。对于更远的中偏差，负轴上仍有[三阵比较](rate.md#结论)的双侧界。

## 有限壳数的余项

上面的取法也给出显式余项。设 $n\ge2$，$R=n t^2+\log n$。对任意固定 $p\ge1$，若 $0<t$ 且 $tR\le c_p$，则
$$
       \left|\log\mathbf E e^{\pm t X}-\tfrac12 V_n t^2\right|
                   \le C_p\big(t+n t^3 R+n^{-p}\big).             \tag{6}
$$
的确取 $1/s=A_p R$，先取 $A_p$ 充分大，使 (1) 的大圈概率项 $C n e^{-c/s}$ 至多为 $e^{-B_p R}$，其中 $B_p$ 足以抵消 (5) 在 Cauchy 中的损失并保留 $n^{-p}$。再令 $c_p$ 充分小。因
$$
        R^3\le4\{n (n t^3)^2+(\log n)^3\}
              \le4\{n c_p^2+(\log n)^3\},
$$
有 $n s^2\ge B_p R$ 于所有足够大的 $n$。因此在两读数中删去坏事件的绝对积分至多 $O(n^{-p})$。两份期望同有正底，带圈者由 (4) 及 $nt^3\le c_p$，不带圈者由 Jensen 及 $\mathbf E X=O(1)$，后者由 (4) 的一次项得出。故所删部分的对数代价也是 $O(n^{-p})$，所余部分对数之差至多 $C n t^3/s$。有界的 $n$ 用 (5) 放大常数即得 (6)。
