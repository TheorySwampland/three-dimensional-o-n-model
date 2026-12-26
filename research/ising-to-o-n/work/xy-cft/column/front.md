# 同一首入点前的单侧孔与未动半盒

**原格推导，待复核。** 在[无界纪录的假设](merge.md#任意逐壳选择)下，即 W 及单侧齐次磁化输入，令 $T=\mathcal T_R$，$J=T^{1/3}$，$s=\lfloor c_*\lfloor R/J\rfloor\rfloor$，$c_*>0$ 固定充分小。这里假定 H 失效。与[给定 H 后 U 失效](../screening/face.md)得到的半盒情形比较，二者都能产生一列接近完整的体窗及异常小的根响应。本页没有取得该文对所有实际支撑的覆盖数界，但可在同一个孔上检查两个距离的接触权。

## 首入以后

横截面为 $[-4r,4r]^2$，$r\ge R$，端面在第一坐标 $\pm(R+1)$，记场为 $u,v$，$h=u+v$。按 $\mu_{uv,h}/K_h(u,v)$ 抽真实横向路，从负端读到首次进入中面，记入点为 $y$。此时不读在 $y$ 的停留，记当前余振幅为 $p$，已读支撑加 $y$ 为 $S$。$S\setminus\{y\}$ 在严格负半空间内。取
$$
      n=\lfloor R/32\rfloor,\qquad
      M=K_{p,h}(y,h)>0 .
$$
在 $y+Q_n$ 及邻边完整的事件上作下面选择。缺边例外在固定 $R$、先送 $r\to\infty$ 时消失，见[中面首点的侧壁计数](merge.md#对局部稀疏支撑的排除)。对 $1\le t\le s$，写 $D_t=y+Q_{8t}$，$f_t$ 为其均匀概率。$G_p^0$ 表切图以前余振幅下的**撤场点积**。有
$$
 \begin{aligned}
  \mathbb E\frac{G_p^0(y,f_t)}{M a_t}
       &\le C_\epsilon\left[
              J^{-1}(s/t)^{2-\Delta+\epsilon}
                       +(t/s)^{\Delta-\epsilon}\right],\\
  \mathbb E\frac{G_\infty(f_t,f_t)-G_p^0(f_t,f_t)}{a_t^2}
       &\le C_\epsilon\left[
              J^{-1}(s/t)^{2-D_2+\epsilon}
                        +(t/s)^{2\Delta-\epsilon}\right],\\
  \mathbb E\frac{|S\cap D_t|}{\Gamma_t}
       &\le C_\epsilon J^{-1}(s/t)^{2-D_2+\epsilon}
                          +1/\Gamma_t .
 \end{aligned}                                                       \tag{1}
$$
这里及以下期望只对完整事件积分，不除以它的概率。

第一行用[横路的首入重拼](../wire/front.md#任一小窗)。每一枚预定窗 $f$ 都有
$$
       \int \frac{K_{p,h}(y,f)}{M}\,d\mu_{uv,h}
               \le K_h(u,f)\le m_f .
$$
因为此次前缀权后的真实终点因子 $K_{p,h}(y,v)\le M$，换成 $f$ 后可放开限制。中面上的 $y$ 依步长 $t$ 的横网分片。每片中的 $f_t$ 可由一座确定的放大窗乘常数上盖。候选数 $O((r/t)^2)$，各窗磁化至多 $C a_s$，$\mu_{uv,h}(1)\gtrsim (r/R)^2 J^3$。而[带场夹逼](../arm/vacuum.md#记号与抽路)给
$$
           G_p^0(y,f_t)\le 2K_{p,h}(y,f_t)+M\,m_{f_t}.
$$
便得第一行。这里加入的 $M$ 是已读图的实际全场磁化，最后的 $m_{f_t}$ 可放大到未读图。

第二行如[多级方差](blemish.md#余图的多级方差)的 (6)，未读原图与全格在窗内的零场核差至多 $C a_R^2$，同号矩至多 $C_\alpha a_s^2(t/s)^\alpha$，$0<\alpha<D_2-2\Delta$。带场点积的逐点损失非负，可由整路末振幅的损失上盖，对每个确定窗用[显式腿的费用](excess.md#两种实际配偶) (3)，只有此项须乘候选数。故左边至多
$$
      C_\alpha (a_s/a_t)^2
          \left[1+J^{-1}(s/t)^2(t/s)^\alpha\right],
$$
取 $\alpha$ 接近上端即可。第三行计全部中面厚 $16t$ 板的访问数，由[硬端时间 (1)](clock.md#硬端之间的时间上界)至多付 $C r^2 t b_s$，再除以总量及 $\Gamma_t$。由[访问条件密度](../arm/path.md#一个独立探针的命中与范围)可用时间上盖访问数，另给尚未读取的 $y$ 一点。

若把图切成 $D_t$ 上的自由盒，$G_p^0(y,f_t)$ 只会降低。把 $y+\partial Q_t$ 硬钉到第一轴正向所得中心磁化 $M_t(p)$ 至少是 $M$，只须在原来的带场图上加这一层硬场。因而对任意
$$
                 0<\alpha_0<\beta_0<1/(2-\Delta)
$$
在 $sJ^{-\beta_0}\le t\le sJ^{-\alpha_0}$ 的全部二进尺度上，同一前段在各自由半盒中的
$$
       \frac{G_{p,D_t}^0(y,f_t)}{a_t M_t(p)}
              +\frac{|S\cap D_t|}{\Gamma_t}
$$
之和依概率趋零。第二行的方差亏损也有同一结论，但在那里保留切图前的全图。可另取同一固定切口 $y+Q_n$，比较全图和此切口只丢出盒路。这些路即使已受前段振幅削弱，命中外壳的质量仍至多 $C W_{\lfloor n/2\rfloor}^2\lesssim a_s^2$，由[实际触及的同号上盖](../winding/replace.md#实际触及)和 Ginibre。这只再付第二行的末项。二进求和只需 $O(1+\log J)$ 档，所有 $t$ 趋于无穷。

## 在同一孔上测两个正向窗

把 $y+Q_n$ 中的 $S$ 挖去，孔和外边界全钉第一轴。内孔场记作 $u'$，其余符号用[硬孔比较 (3)](contact.md#硬孔)。对 $1\le t\le s$，取
$$
          F_t=\operatorname{unif}
                \big(y+\{3t,\ldots,4t-1\}\times\{0,\ldots,t-1\}^2\big).
$$
这是完整格盒，距孔至少 $3t$，没有任何点的缺失。记 $q_t=E_\circ\sum_C F_{t,C}U_C$，$P_t=E_\circ\sum_C F_{t,C}\mathbf1_{\{U_C>0\}}$。这里 $U_C$ 是内孔场的簇权，$E_\circ$ 是在这份确定孔图的期望。则
$$
      q_t\ge c a_t,\qquad
 \boxed{\quad
   \mathbb E\frac{P_t P_l}{a_t a_l}
       \le C_{\alpha,\delta}
          \left[
          (t/l)^\delta+
          J^{-1}(s/t)^{2-\delta}(l/s)^{\delta+\alpha}
          \right]
       \quad(1\le t\le l/2,\quad l\le s),
 \quad}                                                             \tag{2}
$$
其中 $0<\delta<\Delta,\ 0<\alpha<D_2-2\Delta$。

$q_t$ 的下界仍由[确定线场](../channel/filament.md#内端有线段时的-ward-下界)，从 $y$ 倒走已读段即可取得连续 $t$ 层的投影。$P_t$ 按[硬孔接回](contact.md#硬孔)至多为[前段辅助图](excess.md#给定已读两端)中 $F_t$ 根簇平均的常数倍。此时 $p$ 在 $S$ 以外为一。已有的 $y$ 作为活动端也已接入，另一活动端可以一开始就给出，在 $Q_n$ 外，不影响这里的局部比较。由[前段比较 (4)](excess.md#给定已读两端)及[整路合并 (1)](merge.md#余簇和原簇之差)，给定此前缀时两个辅助平均的乘积至多为
$$
       C a_l^2+\mathbb E[D_{F_t F_l}\mid\text{前缀}].
$$
首项因为两窗相距至少 $l$，逐图用全格零场二点。第二项按 $y$ 的 $t$ 级横网分片，两个窗都可放宽到相应确定的固定倍数窗。共 $O((r/t)^2)$ 对，按[合并积分 (2)](excess.md#两种实际配偶)每对至多付 $C_\alpha a_s^2(l/s)^\alpha$，$l$ 接近 $s$ 时直接付磁化积。除以总量及 $a_t a_l$ 即得 (2)。测的是同一已读前段的两处，没有让原条件表重新独立取样。

取 $l=s,\ t=\lfloor s/\sqrt J\rfloor$，(2) 给上界 $C_\epsilon J^{-\Delta/2+\epsilon}$。对每个 $0<\nu<\Delta/4$，以趋一的概率，两枚窗中至少一枚满足
$$
     \frac{E_\circ\sum_C F_{t',C}U_C\mathbf1_{\{U_C\le J^\nu\}}}
                  {q_{t'}}=o(1),\qquad t'\in\{t,l\}.                \tag{3}
$$
确实左侧至多 $C J^\nu P_{t'}/a_{t'}$，较小的一项依概率趋零。这再次要求接触权集中到很大的值，此次只在同一单侧孔、完整的正半盒中测。尚无证明能排除 (1) 与 (3) 同时发生。
