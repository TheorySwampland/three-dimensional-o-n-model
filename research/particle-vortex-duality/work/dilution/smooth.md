# 单点偶极的距离费用没有折点

**分析定理，研究推导待复核。** 原 GG 的物理质量平方增量 $t$ 任意固定。取 $C=e^2/(4\pi^2)$，
$$
            A(z)=A(t,z),\qquad J(z)=A(z)-|z|^2/(2C).
$$
使用[单点有限部分](../match/part.md#单点减除)。两枚实荷 $b,-b$ 相距 $D$ 的最小费用记为 $M_{A,b}(D)$，$M(D)=M_{A,1}(D)$。

## 结论

在 $(0,\infty)$，对任意 $\alpha<1/10$、$\alpha>0$ 有
$$
       M\in C^{1,\alpha}_{\rm loc},\qquad
       M'(D)\ \text{非增},\qquad
         \lim_{D\downarrow0} M'(D)=\infty,\qquad
         \lim_{D\to\infty}M'(D)=h_*(t).
                                                                    \tag{1}
$$
特别地，每个大于恒磁源平台半宽的数都是某个距离处的实际斜率。证明只需要[折叠凹性](axis.md#对穿过点间的平面折叠)和大磁密度的幂次余项。$A$ 在非零密度有折点或仿射段都可，亦未要求最优场唯一。

## 端内的改进估计

记 $\lambda=\eta(3/2)/\sqrt{4\pi}$，其中 $\eta$ 是 Dirichlet eta 函数。对 $|z|\ge1$ 及 $H\in\partial A(z)$，任意 $\nu>4/9$，
$$
            |H-z/C-\tfrac32\lambda |z|^{-1/2}z|\le C_\nu |z|^\nu .
                                                                    \tag{2}
$$
这是将[高密度余项 (2)](../localcost/mesh.md#结论)代入[支撑恒源估计](../localcost/magnet.md#支撑恒源与大源压强)。具体取单位向量 $u$ 和二次幂 $P\asymp |z|^{8/9}$，对大 $|z|$，
$$
     (H-z/C)\cdot u
         \le (2C)^{-1}+P^{-1}(J(z+Pu)-J(z))+O(\sqrt P).
$$
最后项来自[双副本二差的二分](../localcost/growth.md#余项的斜率)。把 $J$ 换成 $\lambda|\cdot|^{3/2}$ 付 $C P^{-1}|z|^{4/3}\log^m(2+|z|)$，再线性化付 $O(P/\sqrt{|z|})$。这些均受右侧控制，有界段用紧集上的斜率界即可。

给 $r\le1$，在球 $B_r$ 写 $g=b x/(4\pi|x|^3)$，$w\in L^2(B_r)$ 无散。写 $\mathcal B_r(g+w)$ 为该球费用相对纯端 $g$ 的超额，按同心截断取限。则对 $1<\gamma<11/9$，任意 $\delta>0$，
$$
         \left|2C\mathcal B_r(g+w)-\int_{B_r}|w|^2\right|
              \le \delta\int_{B_r}|w|^2+C_{\gamma,\delta}r^\gamma .
                                                                    \tag{3}
$$
常数对有界荷模一致。确实 Maxwell 交叉项在球壳上积分为零。三半次项的一阶项亦由同一径向通量约束消失，它的非线性余项至多 $C|w|^{3/2}$，因为 $|z|^{-1/2}z$ 按零处延拓后为半阶 Hölder。选 $4/9<\nu<1/2$ 且 $3-4\nu>\gamma$，沿直段把 (2) 积分，剩余差值至多 $C_\nu |w|(1+|g|^\nu+|w|^\nu)$。积分后用 Young 和 $\int_{B_r}|g|^{2\nu}\le C r^{3-4\nu}$ 即得 (3)。

## 调和替换

设 $v$ 是有限中性点表的任一极小场。在某端平移至原点，写 $v=g+w$。取 $r$ 使球内无其它端。记 $E(r)=\int_{B_r}|w|^2$。则
$$
                         E(r)\le C_\gamma r^\gamma
                          \qquad(1<\gamma<11/9).                   \tag{4}
$$
常数可对固定点数、点距及荷模各在正紧段上共同选取。事实上先选固定充分小的 $r_0$，用[球壳增量](../match/part.md#非负的球壳增量)与一份固定几何尺度上的试场，即得 $E(r_0)$ 一致有界。可用[光滑径向端](../current/end.md#端部的空间)的构造，先在固定半径截断各端，剩余有界散度在一大盒上沿坐标积分修正。修正场只须一致有界，由 (3) 估计内球。

在 $B_r$ 中取 $w$ 在 $H^1(B_r)$ 梯度空间上的正交投影 $u$。梯度空间由 Poincaré 闭。$u$ 是调和函数的梯度，因为 $w$ 无散。且 $w-u$ 在球外延零仍无散，所以可在 $B_r$ 中以 $u$ 替代 $w$。由极小性和 (3) 得
$$
        \int_{B_r}|w-u|^2=E(r)-\|u\|_2^2
                    \le 2\delta E(r)+2C_{\gamma,\delta}r^\gamma .
$$
对 $0<\theta<1$，调和函数各分量平方的球平均随半径非降，故
$$
    E(\theta r)\le
          (2\theta^3+4\delta)E(r)+4 C_{\gamma,\delta} r^\gamma .
$$
先选 $\theta$ 再选 $\delta$ 使括号小于 $\theta^\gamma$，沿几何半径迭代，得到 (4)。

## 荷变量的下二差

在固定位置，令 $m(\mathbf b)$ 为中性实荷表的最小费用。对表中各荷作增量 $\pm\mathbf h$，$\sum h_i=0$，有
$$
       m(\mathbf b+\mathbf h)+m(\mathbf b-\mathbf h)-2m(\mathbf b)
                            \ge - C_\alpha|\mathbf h|^{1+\alpha}
                       \qquad (0<\alpha<1/10) .                    \tag{5}
$$
局部常数的约定同 (4)。

用两份极小场的算术平均作中间表试场。各半径 $r$ 的内球上，由 (4) 两份余场及其平均的平方积分均为 $O(r^\gamma)$，故中间场的超额也只有 $O(r^\gamma)$，原两份的超额非负。外部积分由凸性不增。还需比较每份减除的
$$
         W_b(r,1)=4\pi\int_r^1 s^2 A(|b|e_1/(4\pi s^2))\,ds
                 = |b|^{3/2} W_1(r/\sqrt{|b|},1/\sqrt{|b|}).
$$
这份函数在 $b$ 的不含零紧段上有 Lipschitz 导数，常数至多 $C/r$。确实 $W_1$ 的径向被积函数及其几乎处处导数在零附近分别为 $O(s^{-2})$ 及 $O(s^{-3})$，由[大密度斜率](../localcost/growth.md#结论)即得。对变限积分求导并再估计 Lipschitz 常数即可。合并给 (5) 左端的下界 $-C(r^\gamma+|\mathbf h|^2/r)$。取 $r=|\mathbf h|^{2/(1+\gamma)}$，$(\gamma-1)/(\gamma+1)$ 可任意接近 $1/10$。

## 回到距离

对 $b>0$，由 $y=\sqrt b\,x$ 有
$$
           M_{A,b}(D)=b^{3/2}\left[M(D/\sqrt b)
                                   +2 W_1(1/\sqrt b,1)\right].
                                                                    \tag{6}
$$
此处 $W_1$ 按带方向积分，第二项由单端扣到 $1/\sqrt b$ 而来。由[两点凹性](axis.md#对穿过点间的平面折叠)，$M$ 在正半轴内局部 Lipschitz。将 (5) 用在 $b=1$ 的单位对，取增量 $2s/D$。在任意正紧区间，$D/\sqrt{1\pm2s/D}=D\mp s+O(s^2)$，(6) 的权及光滑端项在中点平均时只多 $O(s^2)$。于是
$$
         0\le 2M(D)-M(D+s)-M(D-s)\le C_\alpha s^{1+\alpha}.
$$
除以 $s$ 后，左右弦斜率之差趋零，故 $M$ 可微。两相邻区间 $[D-s,D]$、$[D+s,D+2s]$ 的弦斜率之差至多 $2 C_\alpha s^\alpha$，由凹性夹住 $M'(D)-M'(D+s)$，证得局部 Hölder。

最后由[中性点簇的小间隔公式](../localcost/collapse.md#结论)有 $M(D)\sim-1/(4\pi C D)$ 于 $D\downarrow0$，故凹性给 $M'(D)\sim1/(4\pi C D^2)$。无穷远处用[距离差及其导数](axis.md#结论)即得 (1)。
