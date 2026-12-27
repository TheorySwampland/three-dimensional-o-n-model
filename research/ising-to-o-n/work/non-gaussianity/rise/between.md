# 在间段内加一刀以去掉带腿配分的二阶导数

**研究推导，待复核。** 用[积掉中段](buffer.md#用两份各带一刀的表作比较)的三维最近邻、三四分量、周期端点同温周期热力学极限、W、宽二荷纪录及严格向外幂。取有效图 $q$，任意非负弱端 $W$ 到普通窗 $f$，$V_q(W,f)=1$，弱桥概率为 $\nu$。沿用 $K,\sigma,D,p,m,b,g,d$，不要求 $d$ 有正底。

令 $t<h<u$，位置为 $x,z,y$；在 $t$ 以前和 $u$ 以后的原始时间表分别是 $U,V$，置 $Q=q-U-V$。仅在两头和三个位置读
$$
     J_3=\mathscr D_q(U,V)\,
          \frac{V_Q(x,z)}{V_{q-U}(x,z)}
          \frac{V_Q(y,z)}{V_{q-V}(y,z)},\qquad
     \mathscr D_q(U,V)=\frac{H(q)H(Q)}{H(q-U)H(q-V)} .
$$
在五刀测度
$$
       d\Sigma=\mathbf1_{\{\sigma<t<h<u<v<w,\ I_w\in D\}}\,
                                      d\nu\,dt\,dh\,du\,dv\,dw
$$
下，如果 $\int d\nu\sum_{j\in D}B_j^p(f,f)=o(m)$，则
$$
               \boxed{\quad J_3/d^2\longrightarrow\infty
                                \quad\text{依测度} .\quad}          \tag{1}
$$
五刀都限在 $sK$。中间的 $h$ 不是停法，它连同两端的切口一起积分。

## 两侧各留一份实际桥

只保留前四刀，$j=I_v$，以上标 $\star$ 限 $x,z,y,j$ 的第一坐标彼此至少相隔 $\delta s$。以 $c_j$ 为按第一头及 $x,z,y$ 给出的非负数组，$\sum_{sK}c_j\le s^3$。则
$$
          \int d\nu\int_{t<h<u<v}^\star
                 \frac{c_j}{J_3}\,dt\,dh\,du\,dv
                          \le C_{\delta,K}/d .                       \tag{2}
$$
确实，先积掉两段 $x\to z,z\to y$，费用 $B_z^Q(x,y)$ 满足
$$
             B_z^Q(x,y)\le V_Q(x,z)V_Q(y,z)
$$
由[一侧荷源](../traceaxis/exchange.md#全部负腿取真实终点窗)，或第一段单独给一块后用格条件。除掉 $J_3$ 后，两头的剩余预算限制可放开，得到两份相互独立的表，上界为
$$
       d\mu^q_{W,x}(R)V_{q-U}(x,z)\;
                         d\mu^q_{y,f}(P)V_{q-V}(y,z) .
$$
这里已经略去 $m^{-3}$。第一份是 $W\to z$ 的真实桥在 $x$ 取一枚原始时间，质量 $B_x^q(W,z)\lesssim_{\delta,K}\sqrt g\,B_x^q(W,f)$。第二份在第二头再取一枚 $j$，费用为 $z\to f$ 在 $y,j$ 的两枚有序原始时间，至多 $C_{\delta,K} b^2\sqrt g$。这两处估计同[前后二刀的逐点费用](buffer.md#用两份各带一刀的表作比较)。
按 $x$ 求和用 $\sum B_x^q(W,f)\lesssim m$，其余三处付 $O(s^9)$，连同四刀的单位即 $O(s^9 m b^2 g /m^4)=O(1/d)$。

以 $\ell_t(j)$ 表第一刀给出的真实终点概率，在 (2) 取 $c_j=s^3\ell_t(j)$。于是 $d\,s^3\ell_t(I_v)/J_3$ 紧，乘最后一枚时间后仍紧，按弱桥总时间高矩及无等高撤去间隙。另一方面在 $\Sigma$ 下，[真实预报 (1)](../axispair/peak.md#预报在以后每一枚位置的密度)给 $s^3\ell_t(I_v)/d\to\infty$。这两条即为 (1)。

## 三笔费用

对固定 $a,z$ 及正连通的表 $F$，记
$$
      h_i(F;a,z)=
            \frac{B_i^F(a,z)}{F_i^2 V_F(a,z)} .
$$
这是在 $F$ 上 $a\to z$ 的普通桥于 $i$ 的原始时间均值除以 $F_i^2$。对 $r<t,\ l>u$ 令 $i=I_r,\ j=I_l$，取
$$
  F_{rl}=q-T(r,t)-T(u,l),\quad
  F_l^+=q-U-T(u,l),\quad
  F_r^-=q-V-T(r,t) .
$$
后两式是两边分别固定整份另一头时用的表。各积分点都不要求留盒。则
$$
 \boxed{\begin{aligned}
     \log J_3 \ \lesssim\ &
       m^2\int_{r<t,\ l>u}
          \mathbf1_{\{i\ne j\}}
           \frac{\langle z_i^2\bar z_j^2\rangle_{F_{rl}}}
                       {F_{rl}(i)^2F_{rl}(j)^2}\,dr\,dl\\
      &+ m\int_{l>u}h_j(F_l^+;x,z)\,dl
          + m\int_{r<t} h_i(F_r^-;y,z)\,dr .
 \end{aligned}}                                                     \tag{3}
$$
上行将[真空配分比的混合导数](../axispair/heat.md#混合导数只付不同点的二荷)从两个切口向外逐步积分。下行对两个磁比各用一次[双向半径导数 (1)](../traceaxis/slope.md#普通两点和一枚标记)。两端本身都带实际长度，故显式端点变化已经计入。这里只需要扣量时的正增长。

当 $d$ 有正底时，(3) 右侧的紧性就足以排除奇异末段。各项都留着时间间隔，允许先限 $t,h,u$ 两段各在 $sK$ 中有至少 $a$ 的定标时间，再送 $a\downarrow0$。确实在紧盒累计时间轴上，删掉部分的联合质量至多是 $O(a)$ 乘总时间四次矩。这里每一处额外相互作用都跨过这样的间段，但不能保证两次读取的格点在空间上也互离。
