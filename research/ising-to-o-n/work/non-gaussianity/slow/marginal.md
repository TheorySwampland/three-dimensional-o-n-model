# 整条桥上局部振幅边缘的总变差

**研究推导，待复核。** 先取[磁窗总变差](variation.md)的有限图，$N=3,4$。把真实自旋分为 $A,B$ 两块，维数分别为 $d=N-2,2$。$z$ 用 $B$ 的两根坐标。$q$ 是当前平方半径表，$0<q_i\le1$。置
$$
          a_i=|s_i^A|^2,\qquad r_i=a_i/q_i,\qquad
          K^q_{iy}=\langle z_i^2\bar z_y^2\rangle_q .
$$
$\nu_S^q$ 表任意顶点集 $S$ 上 $(a_y)_{y\in S}$ 的边缘律，$\|\cdot\|_{\rm TV}$ 取有号测度的总变差范数。本页允许取整份边缘律随桥变化的变差，在各时刻也可各取不同的有界测试。

## 一点的径向导数

若 $i\notin S$，对任意固定 $0<\epsilon<1$ 有
$$
      \boxed{\qquad
       \|\partial_{q_i}\nu_S^q\|_{\rm TV}
           \lesssim_\epsilon
            \sum_{y\in S}
                  \left(\frac{K^q_{iy}}{q_i^2 q_y}\right)^{1-\epsilon}.
            \qquad}                                                \tag{1}
$$
耦合和度数只需统一上界。证明先比较有序的外部振幅资料，再用逐点条件均值的绝对增量，最后才对任意有号测试取上确界。

### 有序资料

记 $u=(r_j)_{j\ne i}$。给定 $u$，$t=r_i$ 的密度相对于 $\mathrm{Beta}(d/2,1)$ 正比于
$$
      Z_A(q_i t;u)\,Z_B(q_i(1-t);u).
$$
这里 $Z_A(x;u)$ 是 $A$ 块的角度配分，在 $i$ 取平方振幅 $x$，其余点为 $q_j u_j$。$Z_B(x;u)$ 用相应的 $q_j(1-u_j)$。记 $D_C=\partial_x\log Z_C$，$C=A,B$。这些函数及任意固定阶的 $x$ 导数在 $[0,1]$ 上有一致常数界。确实删去 $i$ 得角图，$Z_C(x;u)/Z_C(0;u)$ 是该图下将单点外场 $\sqrt x\, H$ 作球面平均的期望，$|H|$ 有一致上界。其 Taylor 展开在复紧集一致有界，在实区间上至少为一。尤其所有单点 $t$ 条件密度相对于上述 Beta 密度都有一致正的下界和有限上界，给定部分外部资料也一样。

用 $p_u(t)$ 表对 Lebesgue 的密度。它在 $[0,1]$ 有统一正下界，因 $d\le2$。定义
$$
 \begin{aligned}
     m(u)&=\int q_i t\,p_u(t)\,dt,\\
     F(u)&=\int [tD_A(q_it;u)+(1-t)D_B(q_i(1-t);u)]p_u(t)\,dt .
 \end{aligned}
$$
$F-\mathbb E F$ 是 $u$ 的边缘密度关于 $q_i$ 的对数导数。事实上从归一振幅 $r$ 及无关 $q$ 的两块方向出发，依赖 $q$ 的部分只有两块角度配分。

对 $u'\ge u$，由[两块角度比较及格条件](../../os/vector/cluster.md#振幅单调差与正链权)，
$$
     G(t)= [D_A(q_i t;u')-D_A(q_i t;u)]
              +[D_B(q_i(1-t);u)-D_B(q_i(1-t);u')]\ge0 ,
$$
两个括号分别非负。$\varrho=p_{u'}/p_u$ 满足 $\varrho'=q_i G\varrho$，且 $\varrho$ 有一致正下界。因此
$$
  m(u')-m(u)
      =q_i\operatorname{Cov}_{p_u}(t,\varrho(t))
      \gtrsim q_i^2\int_0^1 G(v)v(1-v)\,dv .
$$
确实对 $\varrho$ 用一次积分，阈值协方差由
$\int_{s<v<t}(t-s)p_u(s)p_u(t)\,ds\,dt\gtrsim v(1-v)$ 下控。

由于 $G$ 的所有固定阶导数有界，有
$$
        \|G\|_\infty\lesssim_\epsilon
                       \left(\int_0^1 G(v)v(1-v)\,dv\right)^{1-\epsilon}.
$$
为证，取固定大整数 $h$。在最大点旁取长 $l\le1/4$ 的单侧区间，选 $h$ 段长度和两两间距都为 $c_h l$ 量级的子区间，离两端点也至少 $c_h l$。各选一点使函数值不超过右侧积分乘 $C_h l^{-2}$。用这 $h$ 点在最大点作 Lagrange 插值，余项至多 $C_h l^h$。取 $l$ 为积分的 $1/(h+2)$ 次幂与 $1/4$ 的较小者，最后用 $h/(h+2)\ge1-\epsilon$。积分为零直接成立。

在 $F$ 的被积式中先换 $u$，费用至多 $\|G\|_\infty$。再换 $t$ 的律，费用至多 $C[m(u')-m(u)]/q_i$，由随机序及一致 Lipschitz 界即得。故
$$
                 |F(u')-F(u)|
                     \lesssim_\epsilon
                    \left(\frac{m(u')-m(u)}{q_i^2}\right)^{1-\epsilon}.
                                                                    \tag{2}
$$

### 每次多知一个坐标

任意排序 $S$，每次多读一个 $r_y$，记为 $t$，以 $\mathcal G$ 表此前已读资料。给定 $\mathcal G,t$ 的 $F,m$ 条件均值记为 $F_y(t),m_y(t)$。对 $t'\ge t$，格条件使未读的其它坐标在两份条件律下可按偏序耦合。将 (2) 在耦合下积分，再用凹性，得到
$$
        |F_y(t')-F_y(t)|
             \lesssim_\epsilon
               \left(\frac{m_y(t')-m_y(t)}{q_i^2}\right)^{1-\epsilon}.
$$
下面暂以 $t,t'$ 表给定 $\mathcal G$ 后的两份独立同律值。对任意递增函数 $b$，
$$
        \mathbb E[|b(t)-b(t')|\mid\mathcal G]
               \lesssim \operatorname{Cov}(b(t),t\mid\mathcal G).
$$
只须检验单个阈值。条件于阈值两侧的两个均值之差有统一正下界，由 $t$ 密度的一致正下界即得。故此次 $F$ 条件均值的绝对增量的条件期望至多
$$
       C_\epsilon
       \left(\frac{\operatorname{Cov}(a_i,r_y\mid\mathcal G)}
                      {q_i^2}\right)^{1-\epsilon}.
$$
再取平均时，条件协方差的平均至多为无条件值，因为两个条件均值同为递增，已读边缘有 FKG。由[无场振幅的二荷式](../twoplane/amplitude.md#单个共同纪录)，
$$
        \operatorname{Cov}(a_i,r_y)=\frac{d(N-d)}{4N q_y}\,K^q_{iy}
$$
在不同半径上仍成立，逐点乘入半径即可。所有增量之和上控 $\mathbb E|\mathbb E[F\mid r_S]-\mathbb E F|$，即 (1) 左边。有限图的微分及边缘化可交换，由首节的一致有界性即知。

## 实际桥前缀

采用[变差 (1)](variation.md#有限图)的普通桥 $\mu_{wv}$，初始半径均为一，读至首次到达 $S$ 的入步，或在此以前结束。设 $D$ 与 $S$ 分离。记 $\mathcal V_D$ 为在此时间段仅计 $I_t\in D$ 时 $\nu_S^{q_t}$ 的总变差，即相应的 $(1)$ 左边按 $dt$ 的积分。取 $V(v,v)+V(w,v)\lesssim1$。则
$$
 \boxed{\quad
      \int \mathcal V_D\,d\mu_{wv}
      \lesssim_\epsilon \sum_{\substack{i\in D\\ y\in S}}
       \langle z_i^3\bar z_y^2\bar z_w\rangle^{1-\epsilon}
                   \big(V(i,w)+V(i,v)\big)^\epsilon .
          \quad}                                                   \tag{3}
$$
右侧所有量在原图上取值。

在真实时间切开，余段质量为 $V_q(i,v)$。因尚未扣到 $S$，$q_y=1$。代入 (1)，撤掉此前的限制，再用 Hölder，单项至多为常数乘
$$
   \left(\int q_i^{-2} K^q_{iy}\,d\mu_{wi}\right)^{1-\epsilon}
          \left(\int V_q(i,v)^{1/\epsilon}\,d\mu_{wi}\right)^\epsilon .
$$
第一括号的积分若无逆幂，正好是 $\langle z_i^3\bar z_y^2\bar z_w\rangle/3$。接上到 $y$ 的两条同根桥，按[逆余量](variation.md#逆余量)有另两枚接合留在 $i$，故有逆二次幂时也只多付常数。第二括号内的积分至多 $C_\epsilon(V(i,w)+V(i,v))$。确实用 $V_q(i,i)\le1$ 和 Jensen 将被积式放大到 $1+\langle Y_v^{2h}\rangle_q$，$Y$ 为与 $z$ 平面正交的实际实轴乘 $\sqrt2$，$h$ 固定充分大。拼回原图得 $V(i,w)+\langle z_i\bar z_w Y_v^{2h}\rangle$。把实配对颜色全改为同轴，再展开平面颜色并[逐对抽取](../reconnect/exchange.md#结论)，$i$ 只接到 $w$ 或 $v$，其余配对有界。这证明了 (3)。

## 在三维端点求和

取[磁窗变差 (5)](variation.md#三维端点的应用)的 $R,w,v$ 及时间上指数 $p<2$，在 $\beta_*$ 的平移不变态上使用。令 $S$ 为固定倍数 $R$ 盒内任意格点集。记 $\mathcal V$ 为上述首次到达以前的全部变差，固定几何时可先限在有限空间盒内，再取热力学极限并放开该盒。则对任意足够小的固定 $\delta>0$，
$$
    \boxed{\qquad
           \mathbb E_{wv}\mathcal V
               \lesssim_\delta |S| R^{-1/2+(2p-3)_++\delta}.
             \qquad}                                               \tag{4}
$$
空间截断的概率余项仍用[普通桥的六面上界](../twoplane/cut.md#总代价)。在充分大周期图上，
$$
          \Pr_{wv}\{\text{到达 } S\}\lesssim |S| b_R .
$$
确实首次到达时余量仍为一，停留的条件均值有固定正下界，见[首越停留](../twoplane/cut.md#总代价)。再用 $\int T_y\,d\mu_{wv}=H_y(w,v)/2\lesssim b_R$。因此 $p<7/4$ 时，对 $|S|\le R^\eta$、$\eta>0$ 充分小，整条桥上这些局部振幅边缘的总变差趋零于概率，且有负幂费用。无须 $S$ 与桥的前缀分居某一张镜面的两侧。

为证 (4)，在 $|i|_\infty\le C_1R$ 内，用同号源 Rayleigh 比较
$$
     \langle z_i^3\bar z_y^2\bar z_w\rangle
      \le 3K_{iy}V(i,w)\lesssim b_{|i-y|_\infty}^2\sqrt{g_R}.
$$
另外 $V(i,w)+V(i,v)\lesssim\sqrt{g_R}$。由二荷轴值不增及上指数，对任意小的 $\delta'>0$ 有 $b_l\lesssim_{\delta'} l^{p-3+\delta'}$。按二进壳求和，每枚 $y$ 在 (3) 付出
$$
      C_\epsilon \sqrt{g_R}\sum_{l\le C'R,\ l\ {\rm 二进}}
                     l^3 b_l^{2(1-\epsilon)}
               \lesssim_\delta R^{-1/2+(2p-3)_++\delta} ,
$$
其中取 $\delta',\epsilon$ 充分小，且已用红外上界。

在 $|i|_\infty\asymp D\ge C_1 R$ 的外壳，取 $l$ 为小固定倍数 $D$ 的偶数取整。由[同根三荷的远反射](variation.md#盒外)，
$$
     \langle z_i^3\bar z_y^2\bar z_w\rangle
                     \lesssim b_l^2 g_l/\sqrt{g_R},
       \qquad
             V(i,w)+V(i,v)\lesssim g_l/\sqrt{g_R}.
$$
这里只对一枚普通窗求和，因两枚 $y$ 都是真点。故每枚 $y$ 在外部付出
$$
      C_\epsilon\sum_{D\ge C_1 R,\ D\ {\rm 二进}}
         D^3 b_l^{2(1-\epsilon)} g_l/\sqrt{g_R}
      \lesssim_\delta R^{1/2}\sum_{D\ge C_1 R,\ D\ {\rm 二进}}
         D^{2p-4+\delta}\lesssim_\delta R^{2p-7/2+\delta}.
$$
这里 $l\ge R$，故 $g_l/g_R\lesssim R/l$。内外合并即得 (4)。

若 $D\cup S$ 的直径至多 $R^\gamma$，$0<\gamma<1$，则对 $\mathcal V_D$ 相同计算可把 (4) 中的正部改成 $\gamma(2p-3)_+$。这一步没有处理其余远处移动。全程结论不保证在已经按稀薄历史筛选后仍有相同的概率费用。
