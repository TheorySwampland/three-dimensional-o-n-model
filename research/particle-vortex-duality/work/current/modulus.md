# 零动量留数控制恒磁源的全部二阶差分

**研究定理，推导待复核。** 固定[齐次 GG](../diagonal/magnet.md#结论)的一层，格步单位，$c=g^2/(4\pi^2)$，$X=*(db+2\pi m)/(2\pi)$。固定质量平方平移 $t$。以 $p(h)$ 表闭面真空中三向恒源 $h$ 的每站压强增量，$I(B)$ 为指定磁密度的每站代价。两者互为凸共轭，$p(0)=I(0)=0$。记
$$
               \sigma=c\,U_{N,t+} ,
$$
$U_{N,t+}$ 为无偏右侧真空的[零动量系数](zone.md#结论)，用 $X$ 时须乘 $c$。在热折点同一 $p,I$ 适用于两份单侧律，所以这里可选较强的一侧。

## 结论

对所有实三向恒磁源 $h,v$，
$$
     \boxed{\qquad
        p(h+v)+p(h-v)-2p(h)\ \ge\ \sigma|v|^2 .
       \qquad}                                                     \tag{1}
$$
若 $\sigma>0$，则 $I$ 可微，$\nabla I$ 全局 Lipschitz，常数至多 $1/\sigma$，且
$$
      0\le I(B+w)+I(B-w)-2I(B)\le |w|^2/\sigma .                    \tag{2}
$$
这里不要求加偏后压强可微。特别
$$
       \tfrac12\sigma |h|^2\le p(h)\le\tfrac12 c|h|^2 ,
              \qquad |B|^2/(2c)\le I(B)\le |B|^2/(2\sigma)
                           \quad(\sigma>0).                         \tag{3}
$$

## 先在散度零的空间证明

对实光滑紧支 $F$，令 $F_L$ 为 $F(\cdot/L)$ 的边中点值。按[磁通场的长波压强](../insertion/induction.md#结论)，在无偏右侧真空 $\mathbb P$ 上
$$
   \Psi(F)=\lim_{L\to\infty}L^{-3}\log\mathbb E_{\mathbb P}e^{(F_L,X)}
         =\sup_{B\in\mathcal V}
                       \{ (F,B)-\mathscr I(B)\},
             \qquad \mathscr I(B)=\int_{\mathbb R^3} I(B(x))\,dx,
$$
其中 $\mathcal V$ 是 $L^2$ 中散度为零的闭子空间。$\Psi$ 是有限连续凸函数，因其非负且至多为 $c\|F\|_2^2/2$。限制在 $\mathcal V$ 上，两泛函互为共轭，因为 $\mathscr I$ 非负、凸且由 Fatou 下半连续。最初允许其值为无穷。

每个有限格上的[实倾斜方差下界 (4)](../gauge/duplicate.md#扇区与源)给
$$
     \log\mathbb E e^{(F_L+G_L,X)}
          +\log\mathbb E e^{(F_L-G_L,X)}
             -2\log\mathbb E e^{(F_L,X)}
                  \ge\operatorname{Var}(G_L,X).
$$
先固定 $L$ 传给所用无偏真空，再除以 $L^3$ 送 $L\to\infty$。右边由[固定层长波律 (3)](zone.md#结论)趋于 $\sigma\|P_TG\|_2^2$。故在 $\mathcal V$ 上，$\Psi(F)-\sigma\|F\|_2^2/2$ 凸。

$\sigma=0$ 时 (1) 已知。设 $\sigma>0$，则每个 $B\in\mathcal V$ 对应唯一的 $F_B$ 使得 $\mathscr I(B)=(F_B,B)-\Psi(F_B)$。确实对固定 $B$ 的极小化泛函 $\Psi(F)-(B,F)$ 强制且弱下半连续，严格凸。强凸性给
$$
        \Psi(F)\ge\Psi(F_B)+(B,F-F_B)
                                 +\sigma\|F-F_B\|_2^2/2 .
$$
代回共轭式并完成平方得到
$$
       0\le\mathscr I(B+D)-\mathscr I(B)-(F_B,D)
                                     \le\|D\|_2^2/(2\sigma).
$$
特别 (2) 在 $\mathcal V$ 中已对全部 $B,D$ 成立。

## 共同法向的两张表

固定任意两个向量 $B,w\in\mathbb R^3$，选择同时垂直于两者的单位向量 $n$。取实有界周期一的 $\zeta$，在前半周期为一，后半为负一。以 $Z$ 表其周期 Lipschitz 原函数。对 $v=B,w$ 各做同一个构造，
$$
        D_R(v)=\operatorname{curl}\big[
                 \chi_R(x)\, Z(n\cdot x)(v\times n)\big].
$$
$\chi_R$ 在边长 $R$ 的立方上为一，在外扩一以外为零，梯度有共同上界。$D_R(v)\in\mathcal V$，在内立方上是 $\zeta(n\cdot x)v$，在边带内模至多 $C|v|$。因为 $I$ 有限连续且偶，
$$
    R^{-3}\mathscr I(D_R(v))\longrightarrow I(v),\qquad
    R^{-3}\|D_R(v)\|_2^2\longrightarrow |v|^2 .
$$
同时用于 $B,w,B\pm w$，代入上一节的二阶差分并送 $R\to\infty$，便得 (2)。若只在源一侧用同样的折返，横向投影的变分中可能出现不同的最优梯度。在密度一侧是积分本身，故没有这个问题。

式 (2) 使 $I(B)-|B|^2/(2\sigma)$ 凹。由光滑卷积可见 $I$ 可微且梯度全局 $1/\sigma$-Lipschitz。具体地，卷积的 Hessian 在 $0$ 与 $\sigma^{-1}$ 倍恒等之间，梯度在紧集有界，取局部一致聚点即得原函数的梯度。对 $h$ 取 $B_h$ 使 $p(h)=h\cdot B_h-I(B_h)$，由 $I(B)\ge|B|^2/(2c)$ 可行。此时 $\nabla I(B_h)=h$。在 $h\pm v$ 分别代入 $B_h\pm\sigma v$，用 (2) 得 (1)。(3) 用原点对称性即得。

## 平台与阈值

在固定层，$\sigma>0$ 时 (1) 同时给出下列后果。

* $p$ 没有正宽度的平台。特别在固定质量上，某一单侧真空的零动量系数严格正，即有[大荷每单位质量](chemical.md#两个热端点和全部中间态)趋零，对中间周期态也成立。
* 在每个整数磁密度 $m\in\mathbb Z^3$ 附近，有逐方向二次控制
    $$
         0\le I(m+w)-|m+w|^2/(2c)
                  \le \tfrac12(\sigma^{-1}-c^{-1}) |w|^2 .
    $$
    由[整数周期性](../diagonal/quantum.md#结论)及 (3) 即得。若该页的余项下界用常数 $\gamma>0$，沿一轴除以 $|w|^2$ 并送零，得
    $$
                   U_{N,t+}\le(1+2\pi^2 c\gamma)^{-1}<1 .
    $$
    这一层的严格性不要求弱电荷。若 $\sigma=0$，这条上界自动成立。

合并[全频响应门槛](floor.md#结论)及[单位点平台门槛](ordered.md#结论)，在共同处方下有
$$
       t_{N,{\rm H}}\le t_{{\rm M},N}
             \le t_{{\rm C},N}\le t_{{\rm mon},N}\le t_0            \tag{4}
$$
对全部充分细的层成立。中间的新次序只用 $w_N(t)>0$ 即右侧真空 $U_{N,t+}>0$。确实在任一个周期聚点上每个有限实恰当测试都满足全频下界，右侧的方差较大，由[质量序](../gauge/order.md#有限环面)以层唯一点从上逼近即可。恒源平台宽度随 $t$ 不增。结合[原有两界](../diagonal/bias.md#两相的比较范围)得 (4)。

## 随格距的结论

令 $c=c_e^2\epsilon$，$c_e=e/(2\pi)$，取物理压强 $G_N(H)=\epsilon^{-3}p(\epsilon H)$ 和密度代价 $A_N(B)=\epsilon^{-3}I(\epsilon^2 B)$。在 $G_N$ 局部一致趋于 $G$ 的任一列上，可让 $t_N$ 在实紧段内变化。则
$$
         G(H)-\tfrac12 c_e^2 \bar U|H|^2\quad\text{凸},
                \qquad \bar U=\limsup_N U_{N,t_N+}.
$$
确实取该上极限列，在每层使用 (1)。若 $\bar U>0$，同列同时收敛的密度代价满足 (2)，常数换为 $(c_e^2\bar U)^{-1}$。由[定层与连续留数比较](floor.md#结论)，充分大的固定物理质量在此范围内，密度的二次上界也只需 $1+O(e^2/\sqrt t)$ 倍 Maxwell 代价。

即使仅知连续真空的留数 $w>0$，先去格距后对光滑窗送长波，在
$$
                  L^{-3}\log E e^{J(F(\cdot/L))}
$$
的任一共同极限上，减去 $c_e^2w\|P_T F\|_2^2/2$ 后仍为凸泛函。证明是[连续双副本不等式](../gauge/duplicate.md#扇区与源)与[连续长波二点](boost.md#结论)的直接合用。要把这个系数写到 $G$ 本身上，仍需比较两种极限次序。未得到 (4) 各边界相同，亦未证明固定层的恒源压强在零有 Hessian。
