# 整层有隙预测达到一步精度需要正幂个带噪方向

**条件定理，研究推导待复核。** 三维零场最近邻自由 XY 在 $\beta=\beta_\chi$，假设[标准柱曲率](../../os/vector/twist.md)一致有界。$X$ 为任一坐标的零层。实读数 $|F|\le1$ 支在直径 $C L$、与零层有 $c L$ 间隙且位于该层一侧的盒内，$R=E[F\mid X]$。若 $\operatorname{Var}R\ge a>0$，则存在 $\eta>0$，对支在同一直径 $C L$ 面片的任意实行正交矩阵 $A$，有
$$
    \boxed{\qquad
          \operatorname{rank}A\le L^\eta
         \quad\Longrightarrow\quad
       \inf_g E|R-g(A(\sqrt\beta X+N))|^2\ge c_a L^{-1+\eta}.
               \qquad}                                             \tag{1}
$$
$N$ 是独立标准高斯表，$g$ 任意可测，允许两个内部颜色及任意系数变化。噪声在**单层**上，较大的独立高斯噪声也适用。[双层信号的结论](compression.md)允许真实高斯接缝，但目前该页的秩范围较小。

## 去掉高频峰

固定[高频替换](replacement.md)中的 $\rho$，并取 $\eta$ 充分小，满足该页的秩条件及[冻结参数](coherent.md#在整段中冻结低频参数)的所有严格幂次约束。另取 $\eta<\theta=1/50$。令 $T=\sqrt\beta A X$，$V=I+\operatorname{Cov}T$，$d=\operatorname{rank} A$。以 $e$ 为 (1) 中一份估计的误差，截断到 $|g|\le1$。按[平移后的小梯度 (3)](coherent.md#分出切向低频)取微小平滑 $g_*$，$h(t)=E_\gamma g_*(t+\gamma)$，$\gamma$ 为独立标准 $d$ 维高斯。于是 $H=L^{\rho/64}$，$e_*=e+L^{-5}$ 时
$$
       E|h(T)-R|^2\le C e_* ,\qquad
      \sup_{|V^{-1/2}z|\le H^{-2}}
              E\operatorname{Var}_\gamma g_*(T+z+\gamma)
                                             \le C e_* .            \tag{2}
$$

用[高频峰替换 (1)–(3)](replacement.md)分解 $T=S+B$，$S=\sqrt\beta A_o X$，记 $G$ 为与 $B$ 同协方差且独立的高斯。定义
$$
             g_o(t)=E_G g_*(t+G),\qquad
                 h_o(t)=E_\gamma g_o(t+\gamma).
$$
则
$$
 \begin{aligned}
     \sup_{|V^{-1/2}z|\le H^{-2}}
              E\operatorname{Var}_\gamma g_o(S+z+\gamma)&\le C e_* ,\\
                E|h_o(S)-R|^2&\le C L^{\rho\alpha} e_*+
                                               C L^{-\kappa/3}.      \tag{3}
 \end{aligned}
$$
确实，对固定 $z$，以 $\operatorname{Var}_\gamma g_*(s+b+z+\gamma)$ 作非负平滑测试，相对误差版本将 (2) 中第二式传给 $S+G$ 代替 $T$。再对 $G$ 用 Jensen 给出 (3) 第一式。对 $|h(s+b)-h_o(s)|^2$ 用绝对误差版本，各阶导数界来自标准高斯卷积。换成 $G$ 后其均值为 $E\operatorname{Var}_G h(S+G)$，由高斯 Poincaré 及一次混沌投影至多为
$$
       \|\operatorname{Cov} B\| E|\nabla h(S+G)|^2
       \le C L^{\rho\alpha}
            E\operatorname{Var}_\gamma g_*(S+G+\gamma)\le C L^{\rho\alpha}e_* .
$$
此处同样只用上段的平移界，取 $z=0$。三角不等式给 (3) 第二式。

## 对余下系数作冻结和平移

重复[高频平移平均 (4)–(8)](coherent.md#只平均高频部分的噪声)，用 $A_o,g_o,h_o$ 代替 $A,g_*,h$，**保留原椭球** $V$。列出所需条件。

* $A_o$ 为压缩矩阵。低频部分 $A_{o,l}$ 仍满足
$\|V^{-1/2} A_{o,l}\|\le C L^{-\rho/4}$，在频率上只多乘一个绝对值不超过一的因子。
* 由 (3) 第一式及高斯一次混沌投影，平移后的噪声方差与 $|\nabla h_o|^2$ 两项均满足原界。冻结 $S$ 的低频参数只用这些界。
* $A_o$ 的剩余高频部分满足 $\Xi_\rho(A_o)\le L^{-\theta}$，故固定 $0<\delta<1$、以 $\delta L$ 为平移半径时，(4) 可取 $\Lambda\le C_\delta L^{-\eta}$。截断频率造成不紧支的行不妨碍 (4) 的 Parseval 估计和[带权整段](weighted.md)。这些系数可按[方形截断](replacement.md#使系数有有限支撑)在二阶中取极限，阶数较高的时间差分由[平行差分 (1)](../screen/jump.md)直接按系数 $\ell^2$ 范数取极限。整层独立噪声的线性组合也按 $\ell^2$ 解释。

所以有 $m=\lceil L^{3\eta}\rceil$ 个平移 $\tau_j$，取
$Q(X)=m^{-1}\sum_j h_o(\sqrt\beta A_o\tau_j X)$、$b=\lfloor L^{\rho/8}\rfloor$，则
$$
     E|Q(X_b)-Q(X_0)|^2\le C L^{-4}+C_\delta b L^{-\eta} e_* .
$$
对有隙预测的[切向平移](label.md#沿空间平移擦除重复的字母)用 (3) 第二式还给
$$
               \|Q-R\|_2^2
                   \le C(\delta^2+L^{\rho\alpha} e_*+L^{-\kappa/3}).
$$

## 只用原预测作远距比较

$\operatorname{Cov}(R(X_0),R(X_n))$ 由整层 Markov 性与反射等于 $F$ 和其镜像向外移 $n$ 格的协方差。由[任意块最大相关](../../continuity/maximal.md#结论)，$n=\lceil C_a L/b\rceil b$，取 $C_a$ 充分大后，得 $E|R(X_0)-R(X_n)|^2\ge a$。这里没有对 $Q$ 的非紧支系数使用空间混合。对 $Q$ 仅用 $1-p^n\le(n/b)(1-p^b)$ 的正谱界，再比较两端即得
$$
        a\le C(\delta^2+L^{\rho\alpha}e_*+L^{-\kappa/3})
                        +C_{a,\delta} (L^{-3}+L^{1-\eta}e_*).
$$
按 $a$ 先固定 $\delta$ 小，取 $L$ 大，得到 (1)。结论未限制所有方向上的有界慢函数，仅处理能在所给精度近似有隙整层预测的观测。
