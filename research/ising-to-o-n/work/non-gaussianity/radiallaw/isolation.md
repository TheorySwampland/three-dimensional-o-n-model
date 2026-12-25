# 偏离时一个近正端只能对应一个额外远负端

**研究推导，待复核。** 取[偏离检验](deviation.md#结论)和[混合三荷](mixedthird.md#结论)的全部假设，$N=3$。特别要求二进 $r\ll t\ll s$ 的普通磁振幅相合、可积二荷牛顿纪录及内端的三荷内向界。先有
$$
          c_s/c_r\to0,\qquad x_{rt}=c_t/c_r\to x\in(0,1),
$$
在此后才令 $x\downarrow0$。以下是这两步的迭代极限。外点为 $w=s e_1$，设
$$
        U=z_0,\qquad P=z_{p_r},\qquad S=\bar z_w/V(0,w),
                     \qquad m_t=c_s^2/c_t .
$$
$p_r$ 为[混合三荷](mixedthird.md#结论)的普通概率窗。任意固定平移、改动尺度的平面约定在此不需要。该窗可取质量一，内母窗的支撑只须在固定有界区域；使用前页时仍取 $(2,3)^3$ 的紧子集。[偏离检验](deviation.md)若需 $p$ 支在 $Q_1$，将其辅助壳 $R$ 的半径相应放大即可。

令 $V_j=z_{[f_j]_t}\sqrt{g_t}$ 为 $t$ 级的正概率窗，$T_j=\bar z_{[g_j]_t}/\sqrt{g_t}$ 为反窗，$[a]_t(i)=a(i/t)/(t^3\sqrt{g_t})$。所有母窗均非负光滑，紧支在正卦限内，$(G*g_j)(0)=1$。写 $\mathcal J=\sum v_j V_j+\sum b_jT_j$，源变量可独立改变。

## 结论

在任意共同系数聚点上，有一个与各磁源无关的 $d\ge0$ 使
$$
 \boxed{\quad
    \lim\frac{\langle U^2 S (1+z S/m_t)e^{uP/x_{rt}+\mathcal J}\rangle}
                        {c_t}
            = L(\mathcal J)(1+d u z)+z K(\mathcal J) .
        \quad}                                                      \tag{1}
$$
左侧的 $z$ 是一枚标量参数。$L,K$ 是 $u=0$ 时的同一极限的两项。此处按每个有限表和源的复紧集取限，可加入任意固定有限个相同母窗。特别在两枚 $S$ 的测试里，$P/x_{rt}$ 的二次及以上系数都消失。取单窗 $T=T_1$ 有
$$
       d=3\lim\frac{e_t(T)}{x_{rt}},\qquad
       e_t(T)=\frac{\langle U^2 P T S^2\rangle}
                            {3\langle U^2 S^2\rangle}\ .
$$
若 $b=2/k\ne1$，则 $d$ 必有正下界，由[各中间档的下界 (2)](deviation.md#结论)。本页未从 (1) 排除 $d>0$。

## 一枚极远腿的消失

先证
$$
             \lim\frac{\langle U^2 P T^2 S\rangle}{c_r x_{rt}^2}=0 ,
                                                                    \tag{2}
$$
这里 $T$ 也可取有限个上述窗的和。记
$$
                  Z=\frac{U^2 P T^2}{c_r\sqrt{g_t}},
$$
这是净一荷的局部词，在离原点 $C t$ 的六张坐标面反射范数有界，$C$ 只须足够大。
具体地，反射平方中用另一根坐标将两个正卦限窗及其镜像与两座 $r$ 盒分开，再作反射 Cauchy。普通腿一边的反射范数至多 $C' g_t^{-2}$。两座小盒一边反射平方只含四座相离小盒，各盒净荷绝对值三，用[多盒上界 (3)](side.md#有限多个相离内盒)，每盒至多
$C' b_r\sqrt{g_r}(g_t/g_r)^{3/2}=O(c_r g_t^{3/2})$。合并这两份界正好抵消 $Z$ 及镜像的分母。

因此[一根远磁腿的传递](contract.md#一根腿放到更远壳)适用。确实任一聚点的外部核
$\langle Z\bar z_{\lfloor t\xi\rfloor}\rangle/\sqrt{g_t}$
在 $|\xi|>C'$ 调和、非负、无穷远为零，按[单极比较](../replica/stoplaw.md#从近壳的平均到外部单极)，与 $S$ 收缩所得的
$\langle U^2 P T^2 S\rangle/c_r$
的极限是它的单极系数。在该外域取一枚固定光滑径向母窗 $g_*$，中心势一，作 $T_*$。与 $T_*$ 收缩给同一单极系数。由正性，
$$
         \langle U^2 P T^2 T_*\rangle
                 \le\langle U^2 P (T+T_*)^3\rangle .
$$
[混合三荷上界 (1)](mixedthird.md#结论)对右边给出 $O_\epsilon(c_r x^{3-\epsilon})$ 的格距上极限单位，选 $\epsilon<1$ 即得 (2)。

## 同号源给出的紧性

记 (1) 左侧格点函数为 $F(z,u,\mathbf v,\mathbf b)$。在各参数的开右半平面乘积上无零点，且 Taylor 系数非负。事实上在[独立荷源](../../continuity/cone-source.md#两个独立荷源及定向作用)中先冻结 $U^2 S$，将另一个 $S$ 方向截至一次。一次截断的稳定性见[反射词的同号源](../reconnect/tower.md#给反射词加一根中间尺度的磁腿)。固定所有反源参数 $z,\mathbf b$ 为非负实数，对正源 $u,\mathbf v$ 得到实稳定逼近，即开上半平面中无零。具体将正源乘 $-\mathrm i$、反源乘 $\mathrm i$，每项的剩余总荷固定，故只多同一常相位。反源用右半平面边界特化，或先用对应的齐次稳定多项式。

所以在正实参数处
$$
        \partial_u\log F(z,u,\mathbf v,\mathbf b)
                        \le \partial_u\log F(z,0,\mathbf0,\mathbf b).
                                                                    \tag{3}
$$
这是[同号 Rayleigh 比较](../reconnect/pin.md#钉点后的同号源)，也可把各正源都用很多个同号等系数的一次变量再取极限。

固定实 $\mathbf b>0$，记 $T=\sum b_j T_j$。令 $z\ge0$ 固定。$F(z,0,\mathbf0,\mathbf b)$ 有固定正下界，因为 $S$ 那一项由单弱通量趋于 $2\sum b_j$。其 $u$ 导数等于
$$
      \frac{\langle U^2 P T^2 S\rangle}{2 c_t x_{rt}}
       + z\frac{\langle U^2 P T S^2\rangle}{c_t x_{rt} m_t}.
$$
第一项在迭代极限中由 (2) 趋零。第二项有界，因为
$\langle U^2 S^2\rangle\sim 2c_s^2$，而[偏离检验 (1)](deviation.md#结论)给 $\limsup_r e_t(T)\le C x\sum b_j$。

再说明给定 $z,\mathbf b$ 和 $u=0$，在 $\mathbf v$ 取任意固定非负实数时 $F$ 也有界。单 $S$ 和双 $S$ 的各固定阶磁矩在所列单位下都有界，前者由[同号远腿上界](../arrival/remote.md#任意固定数目的同号远腿)，后者由[共同单位](joint.md#结论)和[接入上界](bound.md#结论)在 $t,s$ 两尺度给出。在平面两号配平的各项，只须数 $V_j$ 的个数与 $T_j$ 的个数之差，分别给出本式所用的 $c_t$ 和 $c_t m_t$。特别地，在 $\mathbf v=\mathbf0$ 处的一阶导数都已控制，故相同的正源对数导数比较给任意固定正源上界。

由此及 (3)，$F$ 在正实方向有共同上界，系数非负则有复紧集上的共同上界。可按每个系数取迭代极限，反复用对角子列即可。特别地，(2)、(3) 在 $z=0$ 处说明极限与 $u$ 无关，记为 $L(\mathcal J)$。这里所有上界均可在有限周期做比较后按热力学上极限读取。

## 极限形状

记极限为 $L+z B(u,\mathcal J)$。$L$ 在所有磁源的开右半平面乘积上非零，由 Hurwitz 和上述正下界即可。固定这些源参数，任取 $\operatorname{Re}u>0$，有
$$
                      \operatorname{Re}\frac{B(u,\mathcal J)}
                                                {L(\mathcal J)}\ge0 .
$$
否则 $z$ 在开右半平面内可使极限为零。先把磁源参数都取正实数。$B$ 关于 $u$ 整、Taylor 系数非负，而右半平面正实部函数沿正实轴至多线性增长，见[有限磁阶中的 Schwarz 比较](../tensor/flag.md#按固定标签逐次加一条腿)。故 $B$ 至多为一次，对全部复源亦然。再取其余磁源在开右半平面中，仿射函数 $B/L$ 对所有 $u$ 有非负实部，其一次系数只能是非负实数。解析性迫使这一系数为常数 $d$。这就证明 (1)。取 $\mathcal J=b T_1$ 时 $L=2b$，读出 $d$ 的归一即得结论中的值。
