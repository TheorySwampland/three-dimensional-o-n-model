# 大祖先盒的似然比只能跳到极端

**研究推导，待复核。** 取[固定参照的势分解](lift.md)及[稀有事件的两类改动](guard.md)。用该页的 $H$、两律 $p,q$、$\Gamma$、$\pi$ 及 $g_U$。置
$$
   R=H^2,\quad n=\lfloor H^{1/4}\rfloor,\quad
   \Lambda=B_{8R},\quad C=B_{2R},\quad \Omega=B_{4R},
            \qquad L_U=\log(p_U/q_U).
$$
$\Gamma$ 由 $\Lambda$ 内的细字母经共同私有通道产生，所有常数可依赖固定的不动参照。则存在 $c>0$ 使
$$
 \boxed{\begin{aligned}
    \mu\{d^{1/4}< |L_\Lambda|\le c n\mid\Gamma\}
                                       &\le C_1 d^{1/3},\\
    \mu\{\epsilon L_\Lambda> c n\mid\Gamma\}
                                       &\ge \tfrac12\lambda .
 \end{aligned}}                                                     \tag{1}
$$
$\epsilon,\lambda$ 是[事件 (2)](peak.md#只留下很小的事件)中的符号和幅度。因而即使 $\Gamma$ 只见到很小的相对差，也会在远比其分辨率精细的整表上见到至少 $\exp(c H^{1/4})$ 的单向概率比。

## 在重叠处把全部误差分为内盒和外沿

令 $V^{[n]}$ 为[势差](lift.md)的原始分层截至 $n$ 的和。由 $\sharp$ 的定义，它在 $q$ 的指数尾与原来相同。将 $Z,W$ 各按 $\Pi_l^q-\Pi_{l-1}^q$ 分层，常数计在 $l=0$。取 $C_1,c_i>0$ 固定，允许逐行缩小 $c_i$。在 $q$ 下
$$
      \sum_{x\in\Omega}\tau_x V^{[n]}
                 =\sum_{x\in\Omega}\tau_x\Pi_n^q W
                        +Z^\partial+O_{L^1(q)}(e^{-c_1 n}),         \tag{2}
$$
其中 $Z^\partial$ 只读 $\Lambda\setminus C$。为证此式，先将 $V^{[n]}$ 换成 $\Pi_n^q V$，费用由绝对层尾支付。对 $Z$ 把所有支撑碰 $C$ 的平移层相加，因 $\partial Z=0$，结果只读 $C$ 的外部。这是有限位置逐个改写的直接推论，参见[零梯度项](../equator/reverse.md#势在取梯度以前的估计)。删去高于 $n$ 的层只付 $C R^C d^{-C_2}e^{-c_2 n}$，仍可取右边的指数。

其余 $x\in\Omega$ 的低层本来只读外部。至此所得外部函数可含任意远资料。用[内部对数式 (1)](../equator/columnpair.md#先还原整盒的对数)的最后一次条件平均，把它换成只读 $\Lambda\setminus C$ 的版本。具体地令 $X=\sum_{x\in\Omega}\tau_x\Pi_n^q Z$，则 $X$ 在 $\Lambda$ 中可读，$\|X\|_{s,q}\le C R^3$ 因 $Z=V-W$，且 $X-E_q[X\mid C^c]$ 在一阶指数小。再将 $X$ 截幅于 $e^{c_3 R}$ 后用完整中环，取 $c_3$ 充分小，去尾用 $s>1$，即得 $Z^\partial=E_q[X\mid\Lambda\setminus C]$ 满足 (2)。

令 $T$ 表一切 $x\in\Omega$、$l\le n$ 上好事件
$1/2\le p_{x+B_l}/q_{x+B_l}\le2$ 的交。在 $T$ 上 $V^{[n]}$ 是两份实际截断势的差。所有坏事件均局部。用[双律祖先盒 (1)](../equator/ancestor.md#同时在两律上可用的截幅)及 (2)，有仅读 $\Lambda\setminus C$ 的 $D$ 使
$$
 \begin{gathered}
    S=\sum_{x\in\Omega}\tau_x\Pi_n^q W+D,\qquad
    G=\{|L_\Lambda|\le cn\},\\
      E_\mu[1_{G\cap T}|L_\Lambda-S|]\le C_4 e^{-c_4 n}.           \tag{3}
 \end{gathered}
$$
$D$ 即 $Z^\partial$ 加两份外沿项的差。只在 $G$ 上把 (2) 的误差从 $q$ 换给 $p$，至多付 $e^{cn}$，故取 $c$ 充分小。在 $G$ 外没有作此步。下文所有 $d$ 的固定幂均可用 (3) 的指数支付。

## 三类小概率

在任一半宽至多 $10R$ 的细盒中，$p,q$ 总变差至多 $C R^a d$，由[对数步 (1)](peak.md#同一参照下的任意对数长度)。有 $R^a\le C d^{-1/500}$。对下列各项分别作估计。

* $T^c$ 的每个单项在任一律下至多 $C R^a d$，单项数至多 $C R^3(n+1)$。
* 对每个 $x\in\Omega$，$|\tau_x\Pi_n^q W|>d^{1/2}$ 的 $q$ 概率至多 $C d^{\gamma_0-1/2}$。$p$ 概率只多上述总变差。这些事件仍各在单只小盒内。
* $|D|>4d^{1/3}$ 在两律下的概率均至多 $C d^{2/5}$。确实前两项的并集在两律下至多 $C d^{2/5}$，在补集上内盒之和的模至多 $C R^3d^{1/2}=o(d^{1/3})$。又 $|L_\Lambda|>d^{1/3}$ 的混合概率至多 $C R^a d^{2/3}$，因为 $g_\Lambda=\tanh(L_\Lambda/2)$。结合 (3) 即得，且 $D$ 只读远外沿。

用[近小盒和远外沿的乘积上盖 (1)](guard.md#两种可丢弃的坏事件)，在 $\Gamma$ 上前两类逐项估、第三类整体估，条件概率合计仍至多 $C d^{2/5}$。额外误差只付固定倍 $R^3(n+1)d^{10}/\pi$。在好集上 $|S|\le5d^{1/3}$。由 (3) 对 $\Gamma$ 直接除以 $\pi$，得到 (1) 首行。

最后，
$$
          E_\mu[\epsilon g_\Lambda\mid\Gamma]
             =E_\mu[\epsilon g_{0,B_N}\mid\Gamma]\ge\lambda ,
$$
使用的是共同通道下的联合抽样。$|L_\Lambda|\le d^{1/4}$ 的贡献至多 $d^{1/4}$，中间区由第一行控制，极端的反号部分不正，故得 (1) 第二行。由 $p/q$ 在正尾大于 $e^{cn}$、负尾反向同理，在 $\epsilon$ 指定的那一侧仍至少有 $\tfrac12\lambda\pi$ 的未归一概率同时看到 $\Gamma$ 和该尾。这里并没有排除极端比值事件在这一侧出现。
