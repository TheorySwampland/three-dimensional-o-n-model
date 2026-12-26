# 高斯缝只增加少量方向时的预测增量

**研究推导，待复核。** 取[真实无限高斯缝](gaussian.md)的全格自由 XY。$X,Y$ 为相邻整层，$B_t$ 为独立标准布朗运动表，
$$
         V_t=tX+\beta Y+B_t,\qquad V_0=\beta Y .
$$
对 $|R(X)|\le1$，记
$$
    M_t=E[R\mid V_t],\qquad
    c_t=\operatorname{Cov}(R,X\mid V_t),\qquad
    e_0=E|R-E[R\mid Y]|^2 .
$$
向量 $c_t$ 按自旋各实坐标取。由[整缝耗散 (2)](gaussian.md#随切口参数的耗散)，$\int_0^\infty E\|c_t\|_2^2\,dt\le e_0$。以下固定任意确定的、有限支撑、行正交归一的实矩阵 $A$，行数为 $d$，给 $h>0$，令
$$
    I_t(A,h)=E\left|E[R\mid V_t,A V_{t+h}]-M_t\right|^2.
$$
已有 $V_t$ 时，再给 $A V_{t+h}$ 等于再给 $\sqrt h A X+N_d$，其中 $N_d$ 为独立标准高斯。由 $M_t$ 的鞅性，对任意可测 $g$，
$$
  I_t(A,h)\le E|M_{t+h}-M_t|^2
         \le I_t(A,h)+E|M_{t+h}-g(A V_{t+h})|^2 .                   \tag{1}
$$

## 增量估计

给定 $D>0$、$L\ge2$，令 $J=d+\log(2L)$。若 $hJ\le c_D$，有
$$
     \boxed{\quad
        I_t(A,h)\le h E\|A c_t\|^2+C_D h^2 J^2 e_0+C_D L^{-D},
          \qquad E\|A c_t\|^2\le C_D J e_0+C_D L^{-D}.
        \quad}                                                       \tag{2}
$$
常数可依赖 $\beta$，在 $t\ge0$ 一致。没有要求积分域中 $t$ 离零有正距。

写 $Z=A X-E[A X\mid V_t]$。任一确定单位方向 $u$ 满足
$$
                      \|u\cdot Z\|_p\le C\sqrt p\qquad(p\ge2).
$$
确实先在 $A X$ 中减去 $A V_t/(t+\beta)$，余下为
$\beta A(X-Y)/(t+\beta)-A B_t/(t+\beta)$。由[整层相邻差的高斯界](../virial/vertical.md#任意层外向量)和布朗边缘得所需量级，再减条件均值至多多一倍。以单位球的 $1/2$ 网逐向并界，有
$$
                       \Pr\{|Z|^2>s\}\le C e^{Cd-cs} .             \tag{3}
$$
网大小至多 $5^d$，用极大分离点的球体积比较即可。

记给定 $V_t$ 的条件均值为 $E_t$，$\widetilde R=R-M_t$、$v=E_t\widetilde R^2$。设 $a=E_t|Z|^2$、$b=E_t[|Z|^4e^{h|Z|^2}]$。除去概率 $O_D(L^{-D-3})$ 的条件资料，$a\le C_D J$、$b\le C_D J^2$。确实先在 $|Z|^2\le C_D' J$ 上直接控制，取 $C_D'$ 足够大再由 (3) 使截断尾的期望为任意小负幂次，最后用 Markov。此处 $h$ 还可取不超过 (3) 的 $c/4$。

在条件实验中使用观测 $\sqrt h Z+N_d$，相对于标准高斯 $\gamma$ 的密度为
$D(w)=E_t e^{\sqrt h w\cdot Z-h|Z|^2/2}\ge e^{-h a/2}$。故增量的条件平方均值为
$$
    \int\frac{|E_t[\widetilde R e^{\sqrt h w\cdot Z-h|Z|^2/2}]|^2}
                   {D(w)}\,d\gamma(w)
      \le e^{ha/2}\left(h\|A c_t\|^2+C h^2 v b\right).               \tag{4}
$$
将分母以下界替换后，取两份独立条件样本并作高斯积分得到 $E_t[\widetilde R\widetilde R' e^{h Z\cdot Z'}]$。常数项消失，一阶项为所示，余项用 $|Z\cdot Z'|\le(|Z|^2+|Z'|^2)/2$ 和 Cauchy 上盖。对好资料，$e^{ha/2}\le1+C_D hJ$ 和 $\|A c_t\|^2\le va$，故 (4) 至多为 $h\|A c_t\|^2+C_D h^2 J^2 v$。坏资料上条件平方均值至多四，且 $E[a\,;\,\text{坏}]\le C_D L^{-D}$，最后一项可用 (3) 在 $C'_D J$ 处分开且先增大坏资料尾指数得到。取期望用 $E v\le e_0$ 即证 (2)。

## 平移许多次

假设 $R$ 为[有隙整层预测](label.md)，$F$ 支在 $X$ 一侧且远离 $Y$，$|F|\le1$，$\operatorname{Var}R\ge a_*>0$。这些假设下
$$
    e_0\le C/L,\qquad
     E|M_\beta-M_0|^2
          =\langle R,P(1-P)R\rangle\ge c_{a_*}/L .                    \tag{5}
$$
$P$ 为实际一步自旋转移，等式由平衡缝的[精确均方误差 (3)](gaussian.md#随切口参数的耗散)给出。由 $R=P^n f$，$n\ge cL/2$、$\|f\|_2\le1$，谱点 $p\le1/2$ 上的质量指数小。另由[有隙预测的远距比较](dimension.md#只用原预测作远距比较)，$m=\lceil C_{a_*}L\rceil$ 时 $\langle R,(1-P^m)R\rangle\ge a_*/2$，故在 $p>1/2$ 部分以 $1-p^m\le2m p(1-p)$ 即得下界。

固定 $d\le L^C$，对 $A$ 至多 $d$ 行，置
$$
          \Xi(A)=\left\|\fint_{j\in [-L,L]^2\cap\mathbb Z^2}
                              \tau_j^* A^\top A\tau_j\right\|.
$$
存在 $\lambda_*,c_*>0$ 仅依赖 $a_*$ 和几何等固定参数，使充分大的 $L$ 满足
$$
 \boxed{\qquad
       \sup_{0<s\le\beta}
         \inf_{\substack{\operatorname{rank}A\le d,\ \Xi(A)\le\lambda_*\\ g}}
                  E|M_s-g(A V_s)|^2\ge \frac{c_*}{L J^2}.
        \qquad}                                                       \tag{6}
$$
各矩阵只要求有限支撑、行正交归一。这里允许矩阵随 $s$ 改变。结论直接涉及真实高斯缝的**条件均值本身**，代价是要在参数上取一次上确界。

记 $G_t(U)$ 为整层读数 $U$ 代替 $R$ 后的 $E|M_{t+h}-M_t|^2$。它是向两时刻鞅差空间的正交投影平方，因而 $I_t(A,h;U)$ 是更小投影的平方。取 $\delta>0$ 固定且不超过一。从 $[-\delta L,\delta L]^2$ 取格点 $j$，由[平移谱锥](label.md#沿空间平移擦除重复的字母)，
$$
     \int_0^{\beta-h}G_t(R-\tau_j R)\,dt
       \le h\langle R-\tau_jR,(1-P^2)(R-\tau_j R)\rangle
       \le C h\delta^2/L.                                            \tag{7}
$$
第一步只用鞅平方均值的差分积分，第二步在 $R=P^n f$ 上用谱乘子
$(1-p^2)p^{2n}|j|^2(-\log p)^2$。

设 (6) 中上确界小于 $e$。每个 $s=t+h$ 可单独选 $A,g$ 使误差至多 $e$。对 (1) 同时平移所有空间输入，利用上面的投影包含，得到
$$
 \begin{aligned}
 G_t(R)&\le e+ I_t(A\tau_j,h;\tau_j R)\\
       &\le e+2 I_t(A\tau_j,h;R)+2G_t(R-\tau_j R).
 \end{aligned}
$$
平移取向按 $(\tau_j R)(X)=R(\tau_j X)$。在较小方块上平均，由 (2) 得第一项投影的平均至多
$$
       C h\delta^{-2}\lambda_* E\|c_t\|^2+
                            C_D h^2J^2/L+C_D L^{-D}.
$$
无需随参数可测选择矩阵，因为此上界不再含矩阵。由耗散界及 (7)，
$$
      \int_0^{\beta-h}G_t(R)\,dt
           \le C e+C_D L^{-D}
                    +C_D(h/L)(\delta^2+\delta^{-2}\lambda_*+hJ^2).
$$
取 $D>2C+5$。另一方面该积分至少为
$h(E|M_\beta-M_0|^2-G_0(R)-G_{\beta-h}(R))$，仍只用平方均值的单调性。两端的 $G$ 各自由 (1)、(2) 至多为 $e+C_D h J/L+C_D L^{-D}$。按 (5) 先固定 $\delta$ 小，再取 $\lambda_*$ 小，最后取 $h=c_0/J^2$，$c_0$ 足够小，即得 $e\ge c h/L$，证明 (6)。

由[平移平均的频率读法](aperture.md#两个读法)，(6) 排除一切只用足够小的固定面积比例，或行空间没有显著单频率的矩阵族。在某个固定参数如 $s=\beta$ 处，不能直接删去上确界。
