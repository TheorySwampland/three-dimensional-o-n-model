# 整表定标费用对一般荷测度的连续性

**研究推导，待复核。** 延拓[允许碰撞的费用 (1)](collision.md#结论)。允许点、曲线、面、体和抵消同时出现。这里先作纯变分论证，定标中的 Coulomb 能和自由标量行列式必须都保留。

## 费用

$\rho$ 为 $\mathbb R^3$ 上紧支实 Radon 测度，$\rho(\mathbb R^3)=0$。本页统一在支持包含于固定球、总变差有固定上界的一类上工作。记
$$
 \begin{aligned}
    V_\rho(x)&=\int\frac{x-y}{4\pi|x-y|^3}\,d\rho(y),\\
    C&=e^2/(4\pi^2),\quad
    J_t(B)=A(t,B)-|B|^2/(2C),\quad \lambda=\eta(3/2)/\sqrt{4\pi}.
 \end{aligned}
$$
$V_\rho$ 在几乎处处有定义，散度为 $\rho$。对 $v=V_\rho+w$，$w\in L^2$ 且无散，取
$$
       \mathcal E^\#_{\rho,t}(v)=
          \frac{\|w\|_2^2}{2C}
            +\int_{\mathbb R^3}
                    [J_t(V_\rho+w)-\lambda |V_\rho|^{3/2}] .
                                                                    \tag{1}
$$
在其它强缓增分布上取 $+\infty$。$t$ 取原 GG 处方下任意实质量平方增量。若 $V_\rho\in L^2$，则
$$
       \mathcal E^\#_{\rho,t}(v)
             =\int A(t,v)-\int
                        [|V_\rho|^2/(2C)+\lambda |V_\rho|^{3/2}]
$$
对 $v$ 有限费用成立。此时 $V_\rho$ 是 $L^2$ 梯度，故与无散 $w$ 正交，两个被减积分都有限。一般按 (1) 中的差取积分。

## 结论

(1) 的积分在有界域绝对收敛，在全空间负部可积。费用凸、下半连续、下有界，有紧下水平集。对任意实 Schwartz 一形式 $F$，令
$$
    \mathcal L^\#_{\rho,t}(F)=
       \max_v\{v(F)-\mathcal E^\#_{\rho,t}(v)\}.
$$
最大值存在且有限。对两张荷表记
$$
      d=\sup_{\operatorname{Lip}(\phi)\le1}\int\phi\,d(\rho-\rho').
$$
在所定类上该距离给出测度的弱收敛。对于 $0<d\le1/2$，固定紧质量段和有界 Schwartz 窗族有
$$
   \boxed{\qquad
      |\mathcal L^\#_{\rho,t}(F)-\mathcal L^\#_{\rho',t}(F)|
               \le K d^{1/4}(1+|\log d|)^m .
      \qquad}                                                      \tag{2}
$$
还有 $\rho_n\rightharpoonup\rho$ 时同一 $t$ 下 $\mathcal E^\#_{\rho_n,t}$ 在强缓增分布拓扑 $\Gamma$ 收敛到 $\mathcal E^\#_{\rho,t}$，并有共同紧性。以上不要求总变差测度收敛。任一有限费用场可在无散修正的 $L^2$ 范数和费用上由下面的 $G_\rho+u$ 逼近，$u$ 光滑紧支无散。

## Coulomb 场和紧支化

对可测集 $D$ 和充分大 $|x|$ 分别有
$$
      \int_D |V_\rho|\le K|D|^{1/3},\qquad |V_\rho(x)|\le K(1+|x|)^{-3}.
                                                                    \tag{3}
$$
第一式把每个源点的平方反比核按球重排，第二式用中性。故 $|\{|V_\rho|>s\}|\le K s^{-3/2}$。取光滑径向切口 $\chi$ 在支撑球的两倍上为一，三倍外为零。用[中性截断](collapse.md#截断-coulomb-场)将 $V_\rho$ 在该带中作球面修正后置零，得 $G_\rho$。记
$$
          H_\rho=G_\rho-V_\rho,\qquad v=G_\rho+u,\qquad
                         w=H_\rho+u .
$$
$H_\rho$ 光滑无散，支撑球内为零，远端为 $-V_\rho$。有统一 $L^2$ 上界。对两表的差有
$$
     \|H_\rho-H_{\rho'}\|_2\le Kd,\qquad
     \|G_\rho-G_{\rho'}\|_1
                +\|V_\rho-V_{\rho'}\|_{L^1(B_*)}
                           \le Kd(1+|\log d|),                     \tag{4}
$$
$B_*$ 取固定大球，包含所有 $G_\rho$ 的支持。第一式对远端核按 $y$ 的 Lipschitz 常数 $O(|x|^{-3})$ 估计，带内对所有所需导数同理。第二式在固定球先将平方反比核的中心半径 $d$ 平滑截掉，付 $O(d)$。截后梯度在所需差集上的一次积分至多 $K(1+|\log d|)$。对任意模不超过一的有界向量测试先作卷积，所得 Lipschitz 常数有该界，再以 $d$ 控制测度的配对，得到 (4)。同一距离给出弱收敛，是因为中心化的单位 Lipschitz 函数在支撑球上预紧，并且 Lipschitz 测试对连续函数一致稠密。

以下关于单张表的定义域、紧性和逼近，也可对任意 $G_\rho$ 使用，只要 $G_\rho$ 紧支且 $H_\rho$ 无散、光滑、支撑球内为零。比较不同荷表时始终取上述同一个线性截断。

## 定义域和凸性

记 $E_t(B)=J_t(B)-\lambda|B|^{3/2}$。按[格距联动后的幂次界](mesh.md#结论)和[斜率界](growth.md#结论)，
$$
 \begin{aligned}
   |E_t(B)|&\le K\big(|B|+|B|^{4/3}\log^m(2+|B|)\big),\\
   |J_t(B+u)-J_t(B)|&\le K |u|(1+\sqrt{|B|}+\sqrt{|u|}).
 \end{aligned}                                                     \tag{5}
$$
在有界域中，第一式取 $B=V_\rho$ 后由 (3) 可积，第二式用 Cauchy–Schwarz 即可。球外 $J_t(v)\ge0$，而 $|V_\rho|^{3/2}$ 可积。取 $B_*$ 内为局部区，则
$$
 \begin{aligned}
 \mathcal E^\#_{\rho,t}(G_\rho+u)={}&
 \int A(t,u)+\frac{(u,H_\rho)}C+\frac{\|H_\rho\|_2^2}{2C}\\
    &+\int_{\mathbb R^3}[J_t(G_\rho+u)-J_t(u)
                           -\lambda |V_\rho|^{3/2}] .               \tag{6}
 \end{aligned}
$$
上式最后的积分按整个括号计算，绝对值至多 $K(1+\|u\|_2+\|u\|_2^{3/2})$。因此费用有限恰要求无散 $u\in L^2$ 及 $\int A(t,u)<\infty$。取 $u=0$ 给有界试值，费用下界为 $c\|u\|_2^2-K$。

对固定 $V_\rho$ 在几乎每一点，$|w|^2/(2C)+J_t(V_\rho+w)$ 等于凸函数 $A(t,V_\rho+w)$ 减去关于 $w$ 的仿射函数。在有界域内，(5) 保证 (1) 的积分对 $w$ 强 $L^2$ 连续。球外的有限性和下半连续性按 (6) 及非负凸函数 $A$ 的积分直接得到。故费用弱下半连续。在弱 $L^2$ 有界球上嵌入强缓增分布连续，因 Schwartz 有界集在 $L^2$ 中预紧。又 $V_\rho$ 关于测度弱极限在强缓增分布上连续，由 (4) 和尾界得到。故有共同紧性、固定表的下半连续性及实倾斜最大值。以全体紧支光滑测试作弱拓扑时上述下水平集仍紧，凸分离给
$$
         \mathcal E^\#_{\rho,t}(v)
             =\sup_{F\in C_c^\infty}\{v(F)-\mathcal L^\#_{\rho,t}(F)\}.
$$
有限费用时，对 $u$ 按[无穷远的无散截断和光滑化](../match/part.md#试场逼近)取紧支光滑无散表，$L^2$ 和 $\int A(t,u)$ 同时收敛，(5) 即给所需费用逼近。

## 两份荷表的共同无散坐标

在 (6) 中取同一 $u$，$\|u\|_2\le M$，先只考虑 $\int A(t,u)<\infty$。球外 $\int |V_\rho|^{3/2}$ 的变化至多 $K d$，由远处核差的三次反比界。二次交叉同样由 (4) 控制。球内加减 $\lambda |G_\rho|^{3/2}$，它与 $\lambda|V_\rho|^{3/2}$ 之差只在 $V_\rho$ 一致有界处计算，积分的变动至多 $K d$。余下只需比较
$$
   \int_{B_*}
          [E_t(G_\rho)+J_t(G_\rho+u)-J_t(G_\rho)] .
$$
令 $T=d^{-3/2}$，在 $|G_\rho|$ 或 $|G_{\rho'}|$ 超过 $T$ 的集合 $D$ 上，由 (3) 有 $|D|\le K T^{-3/2}$。对任一份场，
$$
      \int_D |E_t(G_\rho)|\le K T^{-1/6}\log^m(2+T).
$$
这是将 (5) 的第一式按弱三半次的分布函数积分，分界取 $T$。对第二式用 $\int_D|G_\rho|\le K T^{-1/2}$，得积分至多 $K_M T^{-1/4}$。这两项分别为 $O(d^{1/4}(1+|\log d|)^m)$ 和 $O_M(d^{3/8})$。

在余下部分令 $\Delta=G_\rho-G_{\rho'}$。用 (5) 与三半次函数的增量，误差至多
$$
        K(1+\sqrt T)\|\Delta\|_1
                   +K\|\Delta\|_{4/3}\|u\|_2^{1/2}.
$$
其中 $\|\Delta\|_{4/3}\le K\|\Delta\|_1^{1/4}$，由其弱三半次界和一次界按层积分，或在阈值 $\|\Delta\|_1^{-2}$ 分开两部分。结合 (4) 得
$$
 \left|\mathcal E^\#_{\rho,t}(G_\rho+u)
           -\mathcal E^\#_{\rho',t}(G_{\rho'}+u)\right|
                  \le K_M d^{1/4}(1+|\log d|)^{m+1}.               \tag{7}
$$
改变 $m$ 的命名即可。由共同强制性，取上确界得到 (2)。$\Gamma$ 下界在有界费用列上抽 $u$ 的弱极限，用 (7) 和固定表的下半连续性。恢复时用同一 $u$ 即可。这种延拓没有把任意荷测度的库仑场当作平方可积场。
