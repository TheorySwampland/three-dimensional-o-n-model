# 有限横截面的热响应与恒磁源平台

**研究推导，待复核。** 采用[静态质量变化](static.md#两种次序)及[大荷单位谱底](../current/width.md#结论)的共同 GG 参数。选定实质量平方增量 $t$ 的任一单侧真空。在该表示用 $H_b(u)$ 表横向质量平方再增 $u$ 后的生成元，已减去起点的热均值。记 $E_b(u)=\inf\sigma H_b(u)$，$M_{b,t}(u)=E_b(u)-E_0(u)$，$m_b(t)=M_{b,t}(0)$。$b$ 取正整数，物理单位 $J=*F/(2\pi)$。

## 大荷和横截面的次序

令 $D_W$ 为边长 $W$ 的中心正方形。对 $s>t$，
$$
 \boxed{\begin{aligned}
     \lim_{W\to\infty}\lim_{b\to\infty}
                     \frac{M_{b,t}((s-t)\mathbf1_{D_W})}{b}
                             &= h_*(t),\\
     \lim_{b\to\infty}\lim_{W\to\infty}
                     \frac{M_{b,t}((s-t)\mathbf1_{D_W})}{b}
                             &= h_*(s).
 \end{aligned}}                                                     \tag{1}
$$
每份 $M$ 都先在连续点词律上送传播时间，由[任一固定点荷的读法](point.md#结论)即可。第一行对任何 $W=W(b)=o(\sqrt b)$ 的同时极限成立，还可将变化换为任意一致有界、支撑面积 $o(b)$ 的实表 $u_b$。第二行内极限为 $m_b(s-)$，因此不需要在固定 $b$ 更换左右端点。

确实对任意 $u$，由[静态压强估计 (5)](static.md#压强给出的面积条件)，
$$
     0\le m_b(t)-M_{b,t}(u)
          \le \inf_{\lambda>1}\frac{m_b(t)+\int b_t(\lambda u)}{\lambda},
      \qquad b_t(z)=P(t+z)-P(t)-z P'_\sigma(t),
$$
$P$ 是[零磁源热压强](../diagonal/bulk.md)，$\sigma$ 是起点侧别。给定 $\lambda$，分子第二项对这样的 $u_b$ 为 $o(b)$。先除 $b$ 送大荷，再送 $\lambda\to\infty$。两行再用 $m_b(t)/b\to h_*(t)$ 及[静态耗尽](static.md#两个上界)即得。

当 $h_*(s)<h_*(t)$，(1) 区分了两个极限。在任意给定 $s>t$ 上有
$$
 \inf_{0\le u\le s-t}\inf_{b\ge1}\frac{M_{b,t}(u)}b=h_*(s),
$$
其中改变表取紧支，两个下确界可以交换。**固定表时**，大荷极限为 $h_*(t)$，未必是该表的下确界。若下确界低于 $h_*(t)$，就必在某个有限荷取得。

## 有限面积上的压力代价

仍取 $s>t$，$u_W=(s-t)\mathbf1_{D_W}$。有
$$
               \lim_{W\to\infty}\frac{E_0(u_W)}{W^2}
                                      =-b_t(s-t).                  \tag{2}
$$
一侧是原静态板的压强下界。对另一侧取传播时间 $W$，$Z(u_W,W)$ 为[静态真空矩](static.md#谱底的正读法)。按谱底 $E_0(u_W)\le-W^{-1}\log Z(u_W,W)$，而 $Z$ 就是边长 $W$ 的立方在原连续真空中的改权。根据[有限盒压强耗尽](limit.md#结论)，对数除以 $W^3$ 趋于 $b_t(s-t)$，因这里将热场改用起点真空中心。两式在 $s$ 的紧段一致，由一元凸性。

若 $W\to\infty$，$b/W^2\to B\in(0,\infty)$，则
$$
 \boxed{\begin{aligned}
  \liminf\frac{M_{b,t}(u_W)}b\ \ge\
   \sup_{0<\alpha\le1}\Big\{&
      (1-\alpha)h_*(t)+\alpha h_*(r_\alpha)
                      -\frac{\Delta_\alpha}{B}\Big\},\\
      r_\alpha&=t+(s-t)/\alpha,\\
      \Delta_\alpha&=(1-\alpha)P(t)+\alpha P(r_\alpha)-P(s).
 \end{aligned}}                                                     \tag{3}
$$
由[各扇区底的凹性](static.md#谱底的正读法)及[齐次下界 (4)](static.md#谱底的正读法)，
$$
 E_b(u_W)\ge(1-\alpha)m_b(t)+\alpha E_b(u_W/\alpha)
   \ge(1-\alpha)m_b(t)+\alpha E_0(u_W/\alpha)+\alpha m_b(r_\alpha-).
$$
用 (2) 后切线项抵消，即得 (3)。直接取 $\alpha=1$ 恢复 $h_*(s)$。若 $h_*(t)>0$，要使左边为零，必要条件为
$$
           B\le
     \frac{(s-t)P'_+(s)-P(s)+P(t)}{h_*(t)} .                       \tag{4}
$$
确实舍去非负的 $h_*(r_\alpha)$ 后除以 $1-\alpha$，令 $\alpha\uparrow1$。特别在 $h_*(t)>0=h_*(s)$ 时，趋零的大荷单位能量要求至少面积阶的横截面，且 (4) 给出面积除以荷量的具体下限。这个结论没有将变化表外部也换成 $s$。

## 从静态质量到单位荷

令 $Z(s)=\{b\in\mathbb Z:m_b(s-)=0\}$，是[谱加法的子群](../mass/addition.md#各荷的后果)。若 $h_*(t)>0=h_*(s)$ 且 $Z(s)=\{0\}$，在
$$
             \inf_{b\ge1}M_{b,t}(u_W)/b\ \downarrow\ 0
$$
中所有充分大 $W$ 都有有限最小化荷 $b_W$，每种选择都趋于无穷，且 $\limsup b_W/W^2$ 有 (4) 的上界。确实任何固定荷的 $M$ 都不小于 $m_b(s-)>0$，$b_W/W^2\to\infty$ 的子列由 (1) 的同时版本排除，其余用 (3)。若 $Z(s)=k\mathbb Z$ 且 $k\ge2$，则零单位能量也可能由固定的 $k$ 荷达到。单靠 $h_*(s)=0$ 尚未区分这两种可能和 $k=1$。

单位荷指数率有一个不使用单位荷本身的检验。对任意 $s>t$，
$$
     m_1(s-)=0
       \quad\Longleftrightarrow\quad
       \inf_{W>0,\,j\ge2}\big(M_{j,t}(u_W)+M_{j+1,t}(u_W)\big)=0.
$$
从左到右可固定任意 $j$ 再送 $W$。逆向每项之和至少为 $m_j(s-)+m_{j+1}(s-)\ge m_1(s-)$。因此需要的是两相邻荷的**总**能量同时趋零，不能将各自除以荷量。在 $h_*(t)>0$ 时，若上述检验使用 $j\to\infty$，仍须满足 (4) 的面积要求。
