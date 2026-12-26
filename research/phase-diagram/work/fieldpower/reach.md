# 由临界磁化定标的邻温两点与各阶横向荷

研究推导，待复核。三维最近邻，固定 $N\ge3$，取[邻温响应](thermal.md)的记号。下文均用体极限。设
$$
     |\beta-\beta_*|\le t\ll1,\qquad m_*(\beta)=0,\qquad
     0\le h\le t,\qquad A=M_{\beta_*}(t),\qquad
             d=A\log(2/t).
$$
场沿 $X$，取两根空轴组成 $\zeta$。令 $L_k(\beta,h;x)$ 为[改键式](bond.md)的两点窗 $0,x$ 的第 $k$ 阶横向荷，$L_k^*(x)=L_k(\beta_*,0;x)$，$g(x)=L_1^*(x)$。$x$ 任意，不随场预先截断。

## 两端都保留低阶荷

固定任意正整数 $k_0$。存在常数 $C=C(k_0)$ 使以下两式对 $1\le k\le k_0$ 成立。以下省去 $x$ 并把 $L_k(\beta,h;x)$ 简记为 $L_k$。
$$
 \boxed{\begin{aligned}
     \sqrt{L_k}
        &\le e^{Ckt}\sum_{j=0}^k\frac{(Cd)^j}{j!}\sqrt{L_{k-j}^*},\\
     \sqrt{L_k^*}
        &\le e^{Ckt}\sum_{j=0}^k\frac{(Cd)^j}{j!}\sqrt{L_{k-j}} .
 \end{aligned}}                                                    \tag{1}
$$
特别每个固定 $k$ 有
$$
 \left|\sqrt{L_k}-\sqrt{L_k^*}\right|
        \le C_k d\,(\sqrt{g(x)}+d)^{k-1}.                           \tag{2}
$$
对 $h=t$，只需去掉 $m_*(\beta)=0$，结论仍成立。若只在同一温度 $\beta_*$ 变场，(1) 的常数不依赖 $k_0$，指数因子可去掉，$Cd$ 可换成 $\int_0^h M_{\beta_*}(s)\,ds/s$。

沿三段走。由[场速度 (4)](speed.md#齐次场的用法)先在 $\beta_*$ 从零场到 $t$，最后在 $\beta$ 从 $t$ 到 $h$。中间一段保持场 $t$ 变温，先在有限偶周期上做。由[保留原阶的改键式 (3)](bond.md#局部项也保留原阶)和 Ward 行和，
$$
   |\partial_\beta\sqrt{L_k}|
            \le C\left[(M_{\beta,L}(t)/t)\sqrt{L_{k-1}}
                                          +k\sqrt{L_k}\right].
$$
位移固定后取充分大周期。由[真实磁化的对数比较 (4)](../disorder/thermal.md#第一项和可和处的邻域)，$M_{\beta,L}(t)\le C M_{\beta_*,L}(t)$。沿程长度为 $s$ 时乘 $e^{-Cks}$ 逐阶积分，得到 (1) 的卷积式，参数为 $C M_{\beta_*,L}(t)$，正逆方向都可以。固定 $t$ 后送体积极限，参数成为 $C A$。

在第一段与第三段有
$$
     \int_0^t M_\alpha(s)\frac{ds}{s}\le C A\log(2/t),
                         \qquad \alpha=\beta_*,\beta .
$$
事实上用[一致弱场幂](../sampling/sparse.md)至 $s=t^{20}$，以后用 $M_\alpha(t)\le C A$。初段 $O(t^{60/61})$ 由 $A\gtrsim t^{5/11}$ 吸收。末段长度为零时无须对 $\beta$ 作无磁化假设。三个卷积由二项式合并，所有指数因子用 $e^{Ckt}$ 即可。由 $L_j\le L_1^j/j!$ 及 $t\lesssim d$ 得 (2)，这里先对 $k=1$ 读出普通二点的平方根差。

## 不截断的温度比较

仍固定 $k_0$。同一推导允许在没有任何零场条件的两份真实温度 $\alpha,\gamma$ 之间用固定正场 $s\le1$。若 $\Delta=|\alpha-\gamma|\le s$，则 (1) 对 $L_k(\alpha,s;x),L_k(\gamma,s;x)$ 成立，指数中的 $t$ 换为 $\Delta$，$d$ 换为
$$
                          (\Delta/s) M_\alpha(s).
$$
这不需要任一实场幂次输入。也可对非负的两张有限窗使用，代价 $d$ 再乘两窗一范数乘积的平方根，因为 $S_f$ 与 $S_g$ 各由真实横向行和给出。

## 共同鬼点的格内读数

在真实 $\beta,h$ 插入[外腿](outer.md#两次使用同一枚外腿)的共同鬼点，令 $\widehat G(x),\widehat b(x)$ 分别为原格点间的普通复二点与二荷二点根号。$h=0$ 时就用真实零场值。有
$$
 \boxed{\quad
     |\sqrt{\widehat G(x)}-\sqrt{g(x)}|\le C d,\qquad
     |\widehat b(x)-2\sqrt{L_2^*(x)}|
                                    \le C d(\sqrt{g(x)}+d).
       \quad}                                                       \tag{3}
$$
确实，条件于鬼点方向 $n$，把两端标签写成 $p,\bar p$，$p=e_1+\mathrm i e_2$，有 $p\cdot p=0$。每条跨线贡献二，场腿分别贡献 $p\cdot n$ 和共轭。对两端同为 $k$ 阶的表，恰 $j$ 条跨线贡献 $2^j |p\cdot n|^{2(k-j)}D_{k,k}^{[j]}$，按[指定跨线 (1)](coefficient.md#结论)至多为 $C_k M_\beta(h)^{2(k-j)}L_j$，全跨项正是 $(k!)^2 L_k$。对 $n$ 平均后所有项仍非负。用 $M_\beta(h)\le C A$、(2) 和平方根的次可加性得到 (3)。全程的鬼点只用来计算读数，真正改键时没有让改键常数依赖鬼点的度。
