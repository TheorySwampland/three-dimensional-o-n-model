# 任意弱外端的真实首达前缀

**原格推导，待复核。** 在[逐点时间](visit.md)的 W、H 和同一张完整内盒图上，取 $A_0=G(w,0)>0$，仍写 $M=M_1(s)$。普通复桥从 $0$ 到任意弱外端 $w$，读到首次到达 $\partial Q_h$，不读该次停留。以 $P^h_w$ 记按 $A_0$ 归一的前缀律，包括步列和已使用的全部实际时间。$P^h_\infty$ 取[全格普通单臂](../amplitude/fresh.md#真实前缀)的同一前缀。下文用 $\|\cdot\|_{\rm TV}$ 记概率律在所有事件上的差的绝对值上确界。

## 结论

有固定 $\sigma>0$，对任意 $\epsilon>0$，
$$
  \boxed{\qquad
     \|P^h_w-P^h_\infty\|_{\rm TV}
          \le C_\epsilon M^\epsilon(h/s)^\sigma,\qquad 1\le h\le s.
       \qquad}                                                       \tag{1}
$$
$\sigma$ 与 $\epsilon$ 无关。只需本图、本根的[局部硬端费用](regular.md#消矩时只使用一次平均)时，可以在该定义中将 $y$ 的范围增至 $Q_{6s}$，仍然有 (1)。若比较两张不同图或两根不同的弱外腿，可分别使用 (1) 后相加。任一前缀可测停时、非负端权或独立随机化照样适用。

由此还可把[首达以前的下尾 (2)](cone.md#全程和首达前)改成
$$
  \boxed{\qquad
     \Pi_{0w}\{T^<_{B(l)}\le u\Gamma_s\}
        \le C_\epsilon M^\epsilon
                       [u^c+(l/s)^c]A_0,\qquad
         0<u\le1,\quad 1\le l\le s .
       \qquad}                                                       \tag{2}
$$
这里 $c>0$ 固定，与 $\epsilon$ 无关。$B(l)$ 由[单侧时间](cone.md)的预定格档组成，可以逐档选择方向。此式只计从 $0$ 到 $\partial Q_s$ 以前的实际时间，$l/s$ 是距端点的截止。时间换成不同访问点数仍成立。两式的 $M^\epsilon$ 可改成 $(\log(2+s))^\epsilon$，或在有固定剂量正场检验 U 时删去。

## 共用的辅助点

只需处理 $\eta=h/s$ 充分小的情形。取
$$
            t=\lfloor s\eta^{1/8}\rfloor,\qquad
            r=\lfloor s\eta^{1/4}\rfloor,\qquad y=t e_1 .
$$
于是 $h\ll r\ll t\ll s$，取整只改固定因子。存在 $u$ 满足 $|u|_\infty\asymp r$ 及
$$
       C(0+u-w-y)
                    \le C_\epsilon M^\epsilon
                               (r/t)^\alpha A_0 g_t,                \tag{3}
$$
这里 $0<\alpha<D_2-q$ 固定，点名为一枚磁标签。核对[混合裂腿 (1)](../arm/inherit.md#一个混合的裂腿估计)需要的条件。$G(0,y)\gtrsim g_t$，而 $|u|_\infty\asymp r$ 时 $G(u,y)\gtrsim g_t$，由[完整邻域的留盒](../arm/transfer.md#真实外端)。在 $Q_r$ 中可取 $\gtrsim r^3$ 枚 $u$ 同时满足
$$
                     C(2\cdot0-u-y)\gtrsim b_r g_t .
$$
可用[单点换位 (5)](../saddle/average.md#在远处标记一次)，把标记放在 $0$，普通近腿放在 $u$，该处的弱外端取 $y$。两处真实二点之比 $G(u,y)/G(0,y)$ 有统一上界。该换位只在 $0$ 与 $u$ 的固定倍邻域中取辅助腿，因 $t/r\to\infty$，所需几何成立。故混合裂腿的背景开迹给
$$
       \operatorname{Av}_{u} C(0+u-w-y)
                         \lesssim H_y(0)/d_r .
$$
由[保留到短距离 (3)](visit.md#保留到短距离)，$H_y(0)\lesssim_\epsilon M^\epsilon b_t A_0$。再用 $d_t/d_r\lesssim (r/t)^\alpha$，选一枚 $u$ 即得 (3)。这枚点在读路径之前固定。

## 在前缀上作一次换端

沿用[两根活动腿 (1)](../amplitude/shadow.md#两根活动腿)的传递权 $d\lambda$，$z$ 为首达点，$p$ 为余振幅。令 $G_p,C_p$ 为余图上的读数。除 $Q_h$ 外没有增加新的削弱。对每条记录，
$$
        G_p(z,w)G_p(u,y)
           \le G_p(z,y)G_p(u,w)+C_p(z+u-w-y).                     \tag{4}
$$
这是[差方向的换位 (4)](../amplitude/fresh.md#放一枚未改动的辅助腿)，包括共同的各标签振幅。

首先，逐记录都有
$$
  G_p(u,y)\ge
      g_t\left[1-C\left(\frac rt+\frac{h g_r}{r g_t}
                                  +\frac{g_s}{g_t}\right)\right].
                                                                    \tag{5}
$$
取全格普通桥，舍掉碰 $Q_h$ 及走出 $Q_s$ 的路径，留下部分在删去未用边时权不降。前者用[两端都在小盒外的命中 (1)](../../non-gaussianity/transport/box.md)，后者用[六面反射](../../embedding/association/probe-mirror.md#混合界)，初值 $G_\infty(u,y)$ 用轴向位置比较及对数凸性，亦见[辅助腿 (3)](../amplitude/fresh.md#放一枚未改动的辅助腿)。切口上的 $z$ 没有进入这一步。$g_r/g_t\lesssim(t/r)^2$，所以括号内误差为 $O(\eta^{1/8})$，这里也用了 $g_s/g_t\lesssim t/s$。另一方面由 Ginibre 及[完整盒的一阶格差](regular.md#单点和差分)，
$$
             G_p(u,w)\le A_u
                           \le (1+C_\epsilon M^\epsilon r/s) A_0 .  \tag{6}
$$

对前缀任一事件 $E$，将 (4) 按 $\mathbf1_E d\lambda$ 积分。左侧第一因子给 $A_0P^h_w(E)$，右侧第一项用 (6)，最后一项放开 $E$ 后由两根活动腿的恒等式恰给 (3) 的左端。两种负端均在 $Q_h$ 外，无需猜测起始标签去往哪一枚负端。因此存在 $\sigma_0>0$，有
$$
           P^h_w(E)\le
                 g_t^{-1}\int_E G_p(z,y)\,d\lambda
                     +C_\epsilon M^\epsilon\eta^{\sigma_0}.         \tag{7}
$$
这里使用了 $\int G_p(z,y)d\lambda=G(0,y)\le g_t$，没有估计 $\lambda$ 的裸质量。

## 把参考端送回全格

以星号表示把原有的外部削弱全部补回，再对同一前缀施加相同的 $p$。按 Ginibre，$G_p(z,y)\le G_p^*(z,y)$。传递权也有单向比较
$$
                  d\lambda\le e^{C\eta^\gamma}d\lambda^*,
                         \qquad \gamma>1/2.                         \tag{8}
$$
具体地，在包含原图的充分大自由盒中作比较，原图缺点按孤立点补齐。把振幅吸入边，$J,J^*$ 为两套边强，$J_p,J_p^*$ 是各自按前缀削弱后的边强。因前缀的所有已用键都在完整空间内，
$$
       V=J-J_p=J^*-J_p^*
$$
只支在 $Q_{h+1}$ 内的键。由[前缀的精确步权](../axis/erase.md#精确的步权)，所有显式因子相同，剩下的密度商是
$$
    \frac{Z(J_p)Z(J^*)}{Z(J)Z(J_p^*)}
      =\frac{E_{J_p^*}\exp(\sum_e V_e\,s_{e^-}\cdot s_{e^+})}
             {E_{J_p}\exp(\sum_e V_e\,s_{e^-}\cdot s_{e^+})}.
$$
在这两个**已经按前缀削弱**的图上，对 $Q_{h+1}$ 的角边缘用[增边密度比较 (9)](../../ising-ii/annulus/twist.md#任意记录与删边集合)，分隔面取 $\partial Q_s$。正交扭转费用由[相对角压强](../../lee/phase/angle.md#定理)及[小接线 (1)](../smoothing/pin.md#小接线到远壳的严格幂次)至多为 $C\eta^\gamma$。所以 (8) 成立。这一步没有把任意删边的反向密度比较当作已知。

有限自由盒送到全格时，可逐条有限前缀取配分比及余核的极限，再按 (8) 比较测度。全格前缀按[真实前缀](../amplitude/fresh.md#真实前缀)是概率律。故 (7) 的第一项至多为 $e^{C\eta^\gamma} P_y^{h,*}(E)$，其中 $P_y^{h,*}$ 是全格 $0\to y$ 的归一前缀。再由同文 (2) 换成 $P^h_\infty$，付 $C(h/t)^{\sigma_1}$，$\sigma_1>0$ 固定。对任意 $E$ 已得一个方向的概率差，取补事件即得 (1)。

## 首达前的固定指数

令 $\eta=\max(u,l/s)$，只计 $\eta$ 充分小。取 $h=\lfloor s\eta^{1/6}\rfloor$，则 $h\asymp s\eta^{1/6}$，$\Gamma_s/\Gamma_h\le(s/h)^3$。首达 $\partial Q_s$ 前的短时间事件蕴含首达 $\partial Q_h$ 前在半径小于 $h/L$ 的保留档中时间至多 $u\Gamma_s$。对此前缀事件用 (1)，换至全格的一条普通臂，费用 $C_\epsilon M^\epsilon\eta^{\sigma/6}$。

在全格上以不超过 $h$ 的第一枚原档半径为起始尺度。下一档起的半径仍与原序列一致，因为 $L$ 是整数。保留半径至少 $l$ 的各档，起始尺度与 $h$ 相差至多固定倍。若要保证档半径严格小于 $h/L$，可再舍一档。由[单端正锥的首达截断 (2)](../arm/cone.md#内半径和首达截断)，计至首次到达起始尺度以前的时间，概率至多
$$
          C\left[(u\Gamma_s/\Gamma_h)^{c_1}
                            +(l/h)^{c_1}\right]\lesssim\eta^{c_2}.
$$
这里先对任意充分远的全格有限端应用，再按[全格前缀 (2)](../amplitude/fresh.md#真实前缀)送到无穷远。得 (2)。

(2) 还可带远处的非负时间剂量和非负纵场，按[逐点时间末节](visit.md#在远处给过时间剂量)的两次保护送到每一份完整图，再送回真实总质量。对 (1) 若只要误差趋零，也可在更小的保留盒上使用同一论证，但须另付保护失败的相对误差。
