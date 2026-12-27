# 奇异时间以前的整段末图响应消失

**研究推导，待复核。** 采用[真实三臂接点](graft.md#一处真正的三臂接点)的三维最近邻零场球面模型，$N=3,4$，偶周期磁化率端点的同温周期热力学极限、W、$3/2<\rho<2$ 的宽二荷纪录和向外条件，取合格的 $q$ 与任意非负弱端 $W$。仍用 $V_q(W,f)=1$，单根真实桥 $\nu$，其末图 $p$，$m=s^3 b_s,\ e=b_s/\sqrt{g_s},\ d=b_s/g_s$。每枚时间已经除以 $m$，都限在 $f$ 正集内的固定内紧盒 $K$。$\sigma$ 为真实停法，按此时资料选 $D\subset sK$，在未停或已结束时取空，设
$$
                         \eta_s=\mathbb E_\nu\frac1m
                                  \sum_{j\in D} B_j^p(f,f)\to0 .
$$

## 单桥上的消失

先设 $\liminf_s d>0$。在有限测度
$$
      \mathbf1_{\{\sigma<t<v,\ I_v\in D\}}\,d\nu\,dt\,dv
$$
下有
$$
           \boxed{\qquad r_t:=\frac{V_p(I_t,f)}{e}
                              \longrightarrow 0
                                  \quad\text{依测度} .\qquad}       \tag{1}
$$
这里没有第三枚时间，不需要在原路触发 $\sigma$ 时就预知 $I_t$ 的位置。若 $\eta_s=o(d^{4+\epsilon})$ 对某个固定 $\epsilon>0$ 成立，则也不要求 $d$ 有正底。

取 $t<u<v$，令 $x=I_t,\ y=I_u$ 落在两座预定的第一坐标相隔 $\delta s$ 的盒 $sX,sY$ 中，$v$ 仍落在 $D$。记 $R_p(x,y)$ 为末图同时从 $x,y$ 各接一臂到 $f$ 的共表质量。用[两刀接弦 (2)](prong.md#在两路之间接弦)卸下 $t,u$ 之间的整段。前段从 $W$ 接第一条臂至 $f$，后段从第二条臂的 $f$ 倒读至 $y$ 再沿原路到 $f$。后一条 $f\to f$ 仍有 $v$ 这一标记在 $D$，前一条 $W\to f$ 仍能在 $t$ 以前读取 $\sigma,D$。把 $v$ 改读成第二路的时间，移去原顺序的限制，得到
$$
 \begin{aligned}
  &\int d\nu\int_{\sigma<t<u<v}
        \mathbf1_{\{x\in sX,y\in sY,\ I_v\in D\}}
                         \frac{R_p(x,y)}{e^2}\,dt\,du\,dv\\
  &\qquad\le \int S_{XY}L'(D)\,d\Pi
        \ \lesssim_{\delta,\epsilon'}\ d^{-4}\eta_s^{1-\epsilon'}
                          \qquad(0<\epsilon'<1) .                    \tag{2}
 \end{aligned}
$$
$\Pi$ 是一根弱桥和一根普通桥的真实共表，$L'$ 是普通桥的定标时间。因为先读新主桥时 $\int L'(D)d\Pi=\eta_s$，普通桥总时间在 $K$ 有[所有固定阶矩](../frame/restart.md#多添普通桥)，所以 (2) 末步由[弦权的高矩 (1)](bottleneck.md#位置和价格)与 Hölder 得到。取 $\epsilon'$ 充分小即得右端趋零。

由[末图两臂 (5)](prong.md#末图上两条非弱续臂)，$r_t,r_u\ge c>0$ 的部分，除去趋零的质量，$R_p(x,y)/e^2\ge c^2/2$。该式原本只用两刀，乘第三刀只须先截断紧盒总时间再用高矩。故在 (2) 左侧三刀测度下 $r_t,r_u$ 同时超过 $c$ 的质量趋零。按[有序二访](../frame/restart.md#结论)，两处时间位置在极限中没有同高质量，仍可用总时间高矩撤去间隔。令
$$
               A(v)=\int_{\sigma<t<v,\ I_t\in sK}
                                         \mathbf1_{\{r_t\ge c\}}\,dt.
$$
于是 $\int d\nu\int_{I_v\in D} A(v)^2\,dv\to0$，取一次幂就得到 (1)。

## 与途中读数的反差

在 (1) 同一测度上，用 $q_t$ 表扣到 $t$ 的图，$h_t=V_{q_t}(I_t,f)$。由[途中响应的负一次矩 (4)](../axispair/chord.md#旧路后的一根弱桥)，$e/h_t$ 紧。因而
$$
                V_p(I_t,f)/h_t\longrightarrow0 .                   \tag{3}
$$
这里在 $t$ 时刻读和读完全路以后用的是同一个点、同一个终窗。与[同一张报告图的二点上冲](../rise/common.md#结论)相比，(1) 使末图读数本身在自身的尺度上消失。因初始 $V_q(I_t,f)\asymp\sqrt{g_s}$，也有 $V_p(I_t,f)/V_q(I_t,f)\to0$。

在任意候选的正量奇异余段中，只须在其前半段找到一批有正定标时间的 $r_t$ 有正底的点，便可由 (1) 得到矛盾。本文未得该正底。两臂都从**整桥末图**接出，这个限制不能改成从 $q_t$ 接出。
