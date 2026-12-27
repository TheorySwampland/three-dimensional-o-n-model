# 两端都有磁亏损时的宽纪录间比较

**研究推导，待复核。** 三维零场最近邻单位球面，固定整数 $N\ge3$。在[偶周期磁化率端点](../../continuity/endpoint.md)先取原温度的周期热力学极限 $\pi$。W 表示每条按自身方差归一的磁场极限均满足四点 Wick 式。本页把[两端亏损的趋零判据](../frame/product.md#内外两尺度)推广到全部固定有限分量。

## 结论

沿用[大窗单位](../frame/span.md#结论)的记号，
$$
    g_t=G(0,t e_1),\qquad b_t^2=\pi[z_0^2\bar z_{t e_1}^2],
                           \qquad d_t=b_t/g_t .
$$
二进 $r\le s$ 均为宽二荷纪录，即 $b_l\le C(t/l)^\rho b_t$ 在 $1\le l\le t$ 上成立，$t=r,s$，$3/2<\rho<2$。$\Delta_s$ 取该文大窗 $U$ 的自身方差归一磁亏损，$\Delta_r$ 取 $Q_r$ 上均匀窗的同类亏损。定义
$$
               E_{r,s}=\Delta_s\sqrt{\Delta_r}\,g_r/g_s .
$$
则
$$
  \boxed{\qquad
    \mathrm W,\quad r,s\to\infty,\quad E_{r,s}\to0
                  \qquad\Longrightarrow\qquad d_s/d_r\to1 .
       \qquad}                                                      \tag{1}
$$
尤其包含 $\Delta_s g_r/g_s=O(1)$ 的整段，因为 W 蕴含 $\Delta_r\to0$。后者可按[两窗比较末段](../frame/product.md#内外两尺度)用正光滑窗包住指示窗。若 $r/s\to0$，还可代入[内侧传递 (1)](../blocktilt/inside.md#结论)，得每个固定 $p$ 有 $m_p(s)\gtrsim_p m_p(r)$，这里 $m_p$ 为轴盒上最低的微观纯荷响应。

## 不用 W 的平均界

在 $x\in Q_{s/4}$ 取任意非负概率窗 $f_x$，支于 $x+Q_{r/8}$ 且高度不超过 $C/r^3$。在 $2s e_1$ 附近边长 $s/8$ 的侧盒中取 $0\le w\le C U$，$G(w,w)=1$。记 $L_x=G(f_x,w)$，$\omega_x$ 为 $u\mapsto\pi[\exp(u z_{f_x}/L_x+\bar z_w)]$ 的最大零点模倒数。对整数 $j\ge2$，
$$
 \boxed{\qquad
  0\le\operatorname{av}_x
       \left(1-\frac{\pi[z_{f_x}^j\bar z_w^j]}{j!\,L_x^j}\right)
    \le \binom j2\operatorname{av}_x\omega_x
    \le \frac{C j^2}{\log(2+1/E_{r,s})}.
 \qquad}                                                            \tag{2}
$$
确实，[平移平均 (3)](../frame/span.md#空间平均只损失一次大窗亏损)给 $L_x^2\asymp g_s$ 和 $\operatorname{av}_x d_{f_x|w}\lesssim\Delta_s$，其证明只需 $\operatorname{av}_x f_x\lesssim s^{-3}$ 及两点比较。$D_{f_x}\lesssim g_r^2\Delta_r$ 由[同窗单调性](../spur/mixed.md#受控子窗)、平移和[普通磁盒比较](../twoplane/regular.md#结论)给出。因此[两窗第一零点 (1)](angle.md#结论)的参数满足 $\operatorname{av}_x E_x\lesssim E_{r,s}$。函数 $h(t)=1/\log(2+1/t)$ 在正轴递增且凹，确实 $h''(t)$ 的符号与 $2-(1+4t)\log(2+1/t)$ 相同，后者由 $\log q\ge2(q-1)/(q+1)$ 在 $q>1$ 上成立知为负。取 $h(0)=0$ 后用 Jensen 即得。

## 接入两枚远腿

在 W 下，若 $r/s$ 有正底，由[紧倍率 (2)](../frame/rigid.md#分离词)立即有 (1)。若 $r/s\to0$ 且内端磁核有[向外正则半径](../blocktilt/horizon.md#结论)，在 (2) 中取固定光滑窗形，按[远腿相对系数 (5)](../frame/span.md#与双弱腿的相对系数相接)，在任何 $d_s/d_r$ 收敛的进一步子列上，
$$
            \frac{\pi[z_{f_x}^2\bar z_w^2]}{2 L_x^2}
                     =d_s/d_r+o(1)
$$
在 $x$ 上一致。因此 $0\le (1-d_s/d_r)_+\le C h(E_{r,s})+o(1)$，另有 $d_s/d_r\le1+o(1)$。

若内端无该正则性，按[内侧再取一份纪录](../blocktilt/inside.md#内侧再取一份纪录)在任一子列上进一步取 $l\ll r$，使 $d_l/d_r\to1$ 而 $l$ 具有上述正则性。可同时令 $E_{l,s}\to0$。事实上 $g_l\sqrt{\Delta_l}$ 可比于均匀概率窗的 $\sqrt{D}$，当 $l=2^{-k}r$ 时它至多是 $C 2^{6k}g_r\sqrt{\Delta_r}$，因为未作质量归一的指示窗亏损随窗增大不减。内缩引理允许候选的最大 $k$ 任意慢地发散。于是先得 $d_s/d_l\to1$，再得 (1)。若 $E_{r,s}$ 不趋零，此论证未给出两端比值趋一。
