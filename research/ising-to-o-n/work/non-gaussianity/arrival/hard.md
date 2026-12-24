# 从远处到内窗的布朗占用、真实命中和锥势

**研究推导，待复核。** 三维最近邻球面、任意固定 $3\le N<\infty$，取[周期磁化率端点](../../continuity/endpoint.md#定理) $\beta_*$、W 和[牛顿平台](../plateau/selector.md)。内尺度 $r$ 在可积二荷纪录上，$G(x)=1/|x|_2$，故 $\alpha=1/\sqrt2$、$K_0=0$。外尺度 $s/r\to\infty$ 在任一固定宽二荷纪录上。实色带 $\sqrt2$，$V$ 为其二点，内窗 $l\ge0$ 光滑紧支，格点单位 $1/(r^3\sqrt{g_r})$，$w$ 为固定环带 $as\le |w|_\infty\le As$ 中任意点，$0<a<A<\infty$。写
$$
     W_w=V(0,w)/\sqrt{g_r},\qquad
     A_d=d\,g_d,\qquad c_d=T_0(u_d,u_d)
$$
采用[一访比](../saturation/dust/metric.md)的 $u_d,T_0$。不要求 $b_r/g_r$ 有正下界。下文以 $W_w$ 而非 $V(w,l)$ 作分母，两者之比由 $V(w,l)/W_w\to\int l$ 确定。所有结论对外环带内任意非负权混合也成立，$W_w$ 按同一权混合。先取偶周期图热力学极限。

## 时间读数

沿共同子列设
$$
     \theta=\lim c_s/c_r,\qquad
     \ell=\lim T_0(u_r,u_s)/c_r,\qquad
                      (1+\theta)/2\le\ell\le1 .
$$
令 $L$ 为实际占用，空间除以 $r$，时间除以 $m_r=r^3 b_r$，$b$ 是真实内终点。记 $\mathcal L^x$ 为从 $x$ 出发、生成元 $\Delta/(4\pi\alpha)$ 的无限时长布朗运动的占用，势核为 $\alpha G$。记 $\mathcal B_{x,l}$ 为从 $x$ 出发、按 $\alpha^{-1} l(B_t)dt$ 权重在 $t$ 终止的布朗运动，质量 $p_l(x)=(G*l)(x)$。则按局部有限测度的模糊拓扑，
$$
   \boxed{\begin{aligned}
    W_w^{-1}d\mu_{wl}(b,L)
       &\ \longrightarrow\
          l(b)\,db\,\big[(1-\ell)\delta_0+\ell\,\operatorname{Law}(\mathcal L^b)\big],
       \\
    W_w^{-1}d\mu_{wl}\ \phi(I_t)\,dt
       &\ \longrightarrow\
        \alpha\ell\phi(x)\,dx\,
             \operatorname{Law}(\mathcal L^x)\otimes\mathcal B_{x,l} .
   \end{aligned}}                                                   \tag{1}
$$
第二行左边读切口位置、切口以前的整份空间占用、切口以后的整份空间占用和终点，右边的 $\mathcal B_{x,l}$ 也只读占用和终点。$\phi$ 为任意非负光滑紧支窗。连续紧支时间窗的固定阶矩同样收敛。特别若 $c_s/c_r\to1$，第一行没有零时间份额。两式都不需要比较 $A_s,A_r$。

说明各分量均可用的前提。[跨任意倍率比较 (2)](../saturation/dust/metric.md#结论)、[外点比较 (1)](../saturation/dust/point.md)和[比例段 (1)](../saturation/dust/plateau.md#条件独立于终点的份额)中，所用三、四分量的一访、两访及壳上界都已由[全部有限分量版](transfer.md#宽纪录上的结论)替代。具体地，内窗在一个内球平移后，弱桥一访上界 $\lambda\le\alpha h$ 给 $T_0(u_r,u_s)\le(1+o(1))c_r$；[半正定距离](../traceaxis/active.md#一访的矩阵)给 $2T_0(u_r,u_s)\ge c_r+c_s$。外点的反射范数只用[六点三角](../../large-charge/labelexchange.md#三角不等式)、二点比较和这个距离。再用[外点平滑](../saturation/dust/point.md#平滑外点)，得 $T_0(u_r,w)=(\ell+o(1))c_r$。沿外环带的平移对 $V(x,w)/V(0,w)\to1$ 一致，依[外端自己的分离二点](../tensor/apply.md)。故以本页的分母读[弱桥全程公式](clock.md#结论)，有
$$
                         h=dx,\qquad \lambda=\alpha\ell\,dx .
$$
所有位置和势可同时放入任一固定大窗的严格正区，因而可逐步穷竭全空间。全程 Laplace 变换的非零时间部分是
$$
      \ell\int l(x)\,[1-\alpha G_v v(x)]\,dx,
$$
正是从内终点反读的无限布朗占用。这里 $G_v v(x)$ 指 $(G_v v)(x)$。切口式则为
$$
               \alpha\ell\int\phi(x)[1-\alpha (G_u u)(x)]
                                                      (G_v l)(x)\,dx .
$$
这些恒等式可按首个指数标记或按势核的 Neumann 级数和正轴解析延拓验证，见[移动势](../saturation/weak/resolvent.md#与锥势的接口)。紧支窗的一阶界给局部紧性，按所有非负窗的 Laplace 变换和终端换窗得 (1)。

## 无零时间时的真实命中

另设
$$
                      \liminf A_s/A_r>0,\qquad c_s/c_r\to1 .
$$
对任意有内部的闭直角盒 $B$，零场下
$$
       \boxed{\quad
            \frac{\mu_{wl}\{\text{实际格步命中 }B_r\}}{W_w}
                        \ \longrightarrow\ \int l(x)e_B(x)\,dx ,
                  \quad e_B=H_B\chi .
              \quad}                                                \tag{2}
$$
记号及能量归一见[横向差分](flux.md#两个远端可分别取真实预测)。$e_B$ 是盒上取一、盒外调和并在无穷远趋零的势，也是布朗运动命中 $B$ 的概率。开盒内部给相同概率，因边界各点都有内锥。

上界用[真实整盒预测](../steep/capacity.md#盒内的全部真自旋)和[空轴预测](../../continuity/predict-ward.md#一任意共同的观测集)。
将 $P_r X_r(l)$ 以盒内部固定磁窗 $X_r(k_j)$ 作二阶逼近，$G*k_j\to H_B(G*l)$。远点因子 $P_r X_w/W_w$ 有一致二阶界，只用[远反射 (3)](flux.md#任意盒内读数的两个极限)。对每个固定 $k_j$，两者内积趋于
$$
      \int k_j=(G*k_j,e_B)_\nabla
                             \ \longrightarrow\ \int l e_B .
$$
故上界成立。取非负光滑 $v$，在盒内严格正，在盒外为零。(1) 中以 $1-e^{-tL(v)}$ 检验再送 $t\to\infty$，得同样的下界。相减还得到
$$
  \lim_{\epsilon\downarrow0}\limsup_r
      W_w^{-1}\mu_{wl}\{\text{命中 }B_r,\ L(v)\le\epsilon\}=0 .
$$
因此任意固定有限组直角盒的命中指示可与 (1) 的终点、全程占用联合读取，取极限后就是对应的正时间指示。乘紧支时间窗的固定次幂也可以，由一致高矩。这里没有对无穷时长路径声称全空间 Hausdorff 紧性。

## 锥势的指数上界

本节只用 (1)。给定 $0<\xi<1$，存在 $0<c<1$、$V<\infty$，使任一固定正整数 $k$ 满足以下上界。写
$$
      Y_{d,e}(x)=\{y:d<|y-x|_2<2d,\ e\cdot(y-x)>cd\},\qquad
      Z_k(x,M)=\sup_{|e|_2=1}\exp\!\left[
        -V\sum_{j=1}^k 2^{2j}M(Y_{2^{-j},e}(x))\right] .
$$
则
$$
 \begin{aligned}
     \limsup_r W_w^{-1}\int Z_k(b,L)\,d\mu_{wl}
               &\le \left(1-\ell+C_\xi 2^{-(1-\xi)k}\right)\int l ,\\
     \limsup_r W_w^{-1}\int d\mu_{wl}\int
               \phi(I_t) Z_k(I_t,L_{<t})\,dt
               &\le C_\xi 2^{-(1-\xi)k}\,\alpha\ell\int\phi p_l .
 \end{aligned}                                                       \tag{3}
$$
方向可读完整桥后再选。若将 $2^{2j}$ 换成磁化率盒和 $X_r/X_{\lfloor2^{-j}r\rfloor}$，同样成立，因为在牛顿平台的每个固定倍率上二者之比趋一。此处 $X$ 带尺度作下标且没有窗参数时沿用[磁化率盒和](../growth/cone.md)的记号。

只需对起于零点的布朗运动证明。先固定方向。取大二进倍率 $H=2^m$，在一组从 $d$ 到 $Hd$ 的连续 $m$ 档壳中，从半径不超过 $d$ 处启动，停于首次出半径 $Hd$ 的球。由缩放只须看 $d=1$。令 $c\downarrow0$，$V\uparrow\infty$，保留率的上极限至多为出球前从未到达 $e\cdot y=3$ 的概率。确实先到平面时，在出球前已进入正半空间内的开壳，几乎处处有严格正的壳占时。落在各分档球面上的可能性也不影响此结论，因布朗运动在有限个球面上的时间为零。这个上界对整个内球起点一致，可由同一增量耦合一列起点到任一聚点，先碰平面再出球的路径在严格早于出球的一段已进入开壳，附近起点也都如此。恰在球面和平面的交线上出球的概率为零。

所求避面概率至多 $C/H$。例如把球心移到 $3e$，改看半径 $H-3$ 的内切球，按平面奇反射，避面后出内球的概率等于在内球中以边界上下半球取 $\pm1$ 的调和函数绝对值。它在中心为零，内球中央梯度至多 $C/H$，起点距中心至多四。取 $H$ 充分大，继而取固定 $c,V$ 使一组的保留率至多 $H^{-(1-\xi)}$。在从内向外的每组整档首次出球处用强 Markov 性，每组只计这段时间的势，留下的额外时间都只会降低保留率。最外不足一组可舍去。

取上述 $c$ 的一半为最终锥阈值，选固定有限方向网，每个原锥都含一份网格方向的较窄锥。对每个方向按 (1) 取限再求和，得到 (3)。开壳占用对位置和测度联合下半连续，负指数可取上极限。上述上界还没有在一份带过去筛选的双弱端切口上证明。
