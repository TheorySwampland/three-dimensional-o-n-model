# 按真二荷纪录的荷比倍增计数

**研究推导，待复核。** 在[任意阶强倾斜估计 (1)](cost.md)中可调整 $\Lambda$，使相邻计数跳点之间的全部真二荷纪录具有可比的 $\Theta$。这对计入同一档中过多的标记有用。

沿用[延拓单段](chain.md)的临界自由 XY，$3-\alpha<\rho<3$，真二荷纪录集 $\mathcal K$，$k(t)=\max\{k\in\mathcal K:k\le t\}$。在 $\mathcal K$ 中选子表 $\mathcal T$。先取一，以后每次取第一个 $\Theta$ 不小于上次所选值两倍的 $\mathcal K$ 半径。以下全部采用
$$
       \Lambda_t=2^{\gamma\,\#\{k\in\mathcal T:k\le t\}},
                      \qquad 0<\gamma<1/8 .
$$
则[任意阶强倾斜估计 (1)](cost.md)及其中的外层与平衡壳计算仍成立。这次 $H$ 可仍取[原来的对数损失](signal.md#实际两个方向的版本)，不在选取 $\mathcal T$ 时作截断。

## 正下密度

有固定 $\delta>0$，对全部 $1\le s\le t$，
$$
       \Lambda_t\gtrsim t^\delta,\qquad
       \Lambda_t/\Lambda_s\lesssim(t/s)^\gamma,\qquad
       \Theta_t/\Theta_s\gtrsim(\Lambda_t/\Lambda_s)^{1/\gamma}.
                                                                    \tag{1}
$$
后两式由二进计数和逐次倍增。对第一式取[非高斯纪录 (1)](slope.md)的 $\mathcal E$。在 $s=2^j,\ j\in\mathcal E$，取固定 $3-\alpha<\rho'<\rho$。
由[普通纪录向二荷传递 (1)](../winding/record.md#两方向的纪录传递)，
$$
          b_s\le(k(s)/s)^\rho b_{k(s)}
                       \lesssim(k(s)/s)^{\rho-\rho'} b_s .
$$
所以 $k(s)\gtrsim s$，$\Theta_{k(s)}\asymp\Theta_s$。若 $s<t$ 同为上述纪录半径，且 $t/s$ 超过固定足够大常数，按 $\mathcal E$ 的全部过去界，$\Theta_{k(t)}\ge4\Theta_s$，故 $(s,t]$ 至少有一枚新选半径。将 $\mathcal E$ 每隔足够多枚取一枚，仍为正下密度，给出第一式。

## 任意远腿所见的全部纪录

在 $k\in\mathcal K$ 有 $g_k\asymp a_k\asymp A_k$，见[一访和普通壳比较 (3)](../../embedding/association/residence-power.md#结论)。所以按[所有更远方向的有效半径 (1)](../axis/radius.md#对任意远端的推论)，当 $r(x,y)\ge c t$，$t\ge1$ 时，
$$
 \begin{aligned}
     \frac{P(x-y)+\sqrt{K(x-y)}}{G_{xy}}
              &\lesssim_c 1/T_t,\qquad
               T_t=\max(\widetilde\Theta_t,\Theta_{k(t)}),\\
     G_{xy'} &\asymp_c G_{xy}
              \qquad(|y'-y|\le c'\max(l_t,k(t))) .
 \end{aligned}                                                       \tag{2}
$$
上界中 $\widetilde\Theta_t$ 的部分及位移 $l_t$ 的部分用[原有效半径](effective.md)。$c'$ 足够小。这里 $P$ 为普通单臂一访。

若 $\Lambda_t/\Lambda_r$ 足够大，令 $j$ 为不小于 $r$ 的首个 $\mathcal T$ 半径。由 (1)，
$$
           j/k(t)\lesssim (\Lambda_r/\Lambda_t)^{1/\gamma},
                   \qquad \Theta_j/T_t\lesssim
                                       (\Lambda_r/\Lambda_t)^{1/\gamma}.
$$
因此仍可在 $j$ 用[裂腿单段 (4)](../pole/split.md#二荷纪录处的一段)。依次对同号两侧用[相对四腿 (2)](effective.md)的原证明，这次 $\Psi(1,t)$ 可换成 $1/T_t$，$d>1$ 的 $\Psi(d,t)$ 用新的 $\Lambda$。对两侧都须合并的情形，每个原端只移动 足够小固定倍的 $k(t)$ 即可，所有点都用原先 $t$ 的 (2)。

在[单段延拓 (3)](chain.md#用距离链保留真实分母)中，如果要沿距离链取 $\Theta_j$ 的费用，则该步仍按原先的 $l_t,\widetilde\Theta_t$ 选 $j\in\mathcal K$。另一侧使用上面刚得的相对四腿，链上可继续用原 $t$ 的 (2)，因为所有异号距离仍至少为 $c t$。于是该文 (3) 在 $\Psi$ 的非重合项中可按新的 $\Lambda$ 计数。重复内端所需的
$$
        \frac1{T_l}\lesssim
          \frac1{\widetilde\Theta_h}
               \min(1,U_h/\widetilde\Theta_l)^\lambda
                    (\Lambda_h/\Lambda_l)^{1-\lambda}
                                      \qquad(h\le l)
$$
也成立。
事实上 $\Lambda_l/\Lambda_h$ 足够大时 $\Theta_{k(l)}\gtrsim\Theta_h(\Lambda_l/\Lambda_h)^{1/\gamma}$，否则用 $\widetilde\Theta_l\gtrsim\widetilde\Theta_h$。再与 $T_l\ge\widetilde\Theta_l$ 插值。若最短异号距离 $t$ 仅为两对最小半径较大者 $l$ 的固定小比例，对 (2) 用 $l$ 即可。若比例也趋零，在距离 $t$ 先用上式并把非间隙端点的计数比取 $\min(1,\Lambda_h/\Lambda_t)$。再由 (1) 和 $\widetilde\Theta$ 的固定幂比较改到 $l$，如[空表邻近费用](price.md#同步归纳中的改动)，由 $\kappa=24$ 支付。这里未要求 $T_t$ 本身倍增。

## 背景的其余输入

[局部密度比较](price.md)与[加强的穿层估计](strong.md)还需要以下两点。

* 两对的大、小半径有足够大的 $\Lambda$ 比时，异号方向的 $G$ 可比于从原点到大端的 $G$。直接用 (2)，因为小半径是 $k(t)$ 的充分小倍数，大半径为 $t$。双侧试点取 $\mathcal T$ 的半径即可。
* [经过一层的真空比 (5)](price.md#选短偶极)中，若 $R_i$ 的计数远大于两端，改用两端之后的第一枚 $\mathcal T$ 半径作中间比较。若 $R_i$ 计数远小于两端，只用 $\Lambda_t/\Lambda_s\lesssim(t/s)^\gamma$，证明不变。

最后[强倾斜共同源](cost.md#强倾斜的共同源)的人工探针改取首个不小于 $8R$ 的 $\mathcal T$ 半径。仍有 $g_{R_*}\asymp A_{R_*}$ 与 $\Lambda_{R_*}\asymp\Lambda_R$。探针是与所有原端分离的普通负腿，其 $Z$ 可直接取一，因为近距费用、活动端消去都未对这种标签使用 $H$。至此[任意阶估计 (1)](cost.md)的各输入都可采用新的 $\Lambda$。

该计数有一个额外性质。对任何 $s\le t$ 且 $\Lambda_t/\Lambda_s\le C$，
$$
           \log_2\frac{\Theta_t}{\Theta_s}
               \le C'+\sum_{\substack{j\in\mathcal T\\s<j\le t}}
                      \log_2\frac{\Theta_j}{\Theta_{j^-}}
                       +(\rho-1)\log_2\frac{t}{k(t)}
$$
其中 $j^-$ 是前一所选半径。事实上，去掉所列的有限次跳动后，最后一个二荷纪录的 $\Theta$ 还不足最后所选值的两倍，再用[真实荷比 (1)](ratio.md)。因所选纪录可能有大幅跳动，这里并没有把任意固定 $\Lambda$ 倍区内的所有 $\Theta$ 都看作可比。对两个没有任何所选半径夹在中间的二荷纪录，才有固定倍率比较。
