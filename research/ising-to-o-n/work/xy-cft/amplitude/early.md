# 第一次离开前的真实时间与返回代价

**研究推导，待复核。** 用[径向标记](order.md)的三维临界自由 XY 与非零全格距磁极限。这里 $g_r,b_r,d_r$ 直接以半径作下标，$g_r,b_r$ 的正规变化指数为 $-q,-D_2$，$1<q<D_2\le3/2$，$\Gamma_r=r^3 b_r$。取一份普通桥 $a\to b$，按 $G(a,b)$ 归一，步列带[实际时间](../../os/vector/suffix.md#时间密度)。令 $1\ll R\le |a-b|_\infty$，$\sigma_R$ 为首次到达距 $a$ 为 $R$ 的点。记 $T_z^{<},T_z^{>}$ 为此前、此后在 $z$ 的绝对时间。

## 两个估计

对 $1\le r\le R/100$ 及 $1/\Gamma_r\le u\le1$，有
$$
 \boxed{\begin{aligned}
     \mathbb E\sum_{z\in a+Q_r} T_z^{>}
           &\le C\Gamma_r\, b_R g_r/b_r^2,\\
     \Pr\left\{\sum_{z\in a+Q_r} T_z^{<}\le u\Gamma_r\right\}
           &\le C u^c+C u^{-1} b_R g_r/b_r^2 .
 \end{aligned}}                                                    \tag{1}
$$
特别地，对
$$
                 \xi<\frac{(3-D_2)D_2}{2D_2-q},
$$
有某个 $\epsilon>0$ 使实际第一次走到距离 $R$ 以前的时间、不同点数或步数小于 $R^\xi$ 的概率至多 $C R^{-\epsilon}$。上式的阈值严格大于一，因为 $q>D_2(D_2-1)$。同一上界也能用在任意非负纵场下的实色横向路，只须将左侧改用未归一质量，右侧乘上 $G(a,b)$。

## 一处晚到时间切口

取 $z\in a+Q_r$，记 $l=1\vee |a-z|_\infty$。在 $\sigma_R$ 以后的 $z$ 处标记一次时间。按[两处切口的同一权重](../drift/triangle.md#两处时间切口)，把这处停留分给前后两段，得到两条指定配对的普通桥 $a\to z,\ z\to b$，第一条已到过距 $a$ 为 $R$ 的点。先读第一条，余图的第二条总质量至多 $G(z,b)$。故
$$
            \mathbb E T_z^>
             \le\frac{G(z,b)}{G(a,b)}
                   \mu_{az}\{\gamma\not\subset a+Q_{R-1}\}.
$$
$\mu_{az}$ 为未归一普通桥。比值由位置比较及正规变化有界。取 $a+Q_{\lfloor R/2\rfloor}$ 的六面，对每面以 $a',z'$ 记反射像。[触面混合界 (1)](../../embedding/association/probe-mirror.md#混合界)与[两端裂腿 (3)](../pole/history.md#结论)给
$$
       \mu_{az}\{\gamma\text{ 触及该面}\}
        \le C(a+z-a'-z')^{1/2}
                          \le C g_R d_R/d_l .
$$
$z=a$ 也可直接用二荷二点。由 $d_r/d_l\le C$ 逐点求和得 (1) 首式。第二式对总时间用[指定两端的幂次下尾](../arm/fixed.md#指定两端的真实单色路有幂次占据下尾)，对晚到时间用 Markov。取 $r=\lfloor R^\theta\rfloor$，则
$$
                b_R g_r/b_r^2=R^{-D_2+\theta(2D_2-q)+o(1)} .
$$
选 $\xi/(3-D_2)<\theta<D_2/(2D_2-q)$，再取 $u$ 为充分小的固定逆幂即得结论。加非负纵场时，[实色抽路](../arm/vacuum.md#记号与抽路)在同一步列和时间上的权只降。

## 两次标记的反序

还有不损失 $d_r$ 绝对尺度的一项。若 $z,w$ 距 $a$ 分别为 $r,s$，$100r\le s\le |a-b|_\infty/100$，则
$$
   \mathbb E\int_{t<t'}\mathbf1_{\{\gamma(t)=w,\ \gamma(t')=z\}}dt\,dt'
                  \le C b_r b_s\, g_s/g_r.                         \tag{2}
$$
在两次实际时间处切开，反转中段。三段的端头表为 $a+2z-2w-b$，保留标号可复原，故未归一质量至多 $C(a+2z-2w-b)$。在[带号匹配 (1)](network.md)中，内侧 $a,z$ 共三枚同号腿，全要跨到外侧，故至多 $C d_r d_s g_s^2 G(a,b)$。即得 (2)。

这个反序界只看到在远处具有正时间的游程。要把 (1) 的首次离开阈值提高到 $3-D_2$，仍须控制只用极少时间跑到远处又返回的段。
