# 单个标量方圈与自由块内的磁通

**研究推导，待复核。** 本页给[连续改变裸质量](slope.md)用的局部估计。与[改变接触面积](notch.md)不同，此处保留所有界面。块内少量指定的四边形标量回路，在不改变 Maxwell 项的条件下，会改变单位穿流的活动度。下文先在一块上的理想模型里计算。

## 单个四边形

取普通三维格点的单位电荷标量，顶点半径势为 $r^4+t r^2$，每条跳跃均含 $\exp(-(r^2+r'^2)/2)$。保留孤立正方形的四条 $\exp(rr'\cos b)$，删去它通往外部的各条 $rr'\cos b$。令 $u=t+3$。对 $j\in\mathbb Z$，置
$$
 \begin{aligned}
   w_j(t)&=\int_{\mathbb R_+^4}
        \prod_{i=1}^4\big(r_i e^{-r_i^4-u r_i^2}\,dr_i\big)
        \prod_{i=1}^4 I_{|j|}(r_i r_{i+1}),\qquad r_5=r_1,\\
   W_t(x)&=\sum_j w_j(t)e^{2\pi i jx},\qquad
   f_t(x)=\log\big(W_t(x)/W_t(0)\big).
 \end{aligned}                                                       \tag{1}
$$
在孤圈的各顶点对角规范变换取平均，留下的整数箭头数在四条边上必须相同。故该圈的全部径向和跳跃积分给 $W_t(X_p)$，其中 $p$ 为此原格小面对应的对偶边，$X=*F/(2\pi)$。加整数面表或改变定向不影响此因子。$3$ 来自六条入射边的各 $1/2$。若取若干互不相邻的孤圈，这些因子相乘。

$W_t$ 也等于给定总扭转 $2\pi x$ 的四边形正角积分，故严格为正。$f_t$ 非正、实偶、周期一，$f_t(0)=0$。$t$ 在任意固定紧集时，各固定阶导数一致有界，因有四次势控制，而且 $W_t$ 在实紧集有正下界。取 $u\to+\infty$ 有
$$
 \begin{aligned}
 f_t(x)&=-\frac{1-\cos(2\pi x)}{8u^4}
                     +O(u^{-6}\operatorname{dist}(x,\mathbb Z)^2),\\
 \partial_t f_t(x)&=\frac{1-\cos(2\pi x)}{2u^5}
                     +O(u^{-7}\operatorname{dist}(x,\mathbb Z)^2).
 \end{aligned}                                                       \tag{2}
$$
确实，令 $r_i=s_i/\sqrt u$，$s_i$ 的基准概率密度为 $2s_i e^{-s_i^2}$，二阶矩为一。将四次项和跳跃按 $1/u$ 展开，$w_0=(2u)^{-4}(1+O(u^{-2}))$，$w_1/w_0=(2u)^{-4}+O(u^{-6})$，$|j|\ge2$ 的首项次数至少八。用角积分直接作有限阶 Taylor 展开，可同时对 $x$ 微分两次和对 $1/u$ 微分一次。余项由高斯乘多项式控制，因为 $1/u$ 足够小且四次项非正。奇次幂由二分图反相消去。在 $x=0$ 扣除常数，再用偶性即得 (2)。

另当固定 $x\notin\mathbb Z$，有 $f_t(x)\to-\infty$ 于 $t\to-\infty$。在零扭转角积分下，四个 $r_i$ 皆在 $[c_1\sqrt{|t|},c_2\sqrt{|t|}]$ 外的坏事件（有任一点越界）概率至多 $C e^{-c' t^2}$，这里取 $c_1$ 充分小、$c_2$ 充分大。直接完成 $r_i^2$ 的平方，用跳跃由 $\sum_i r_i^2$ 控制，并在四个 $r_i^2$ 近 $-u/2$ 的单位窗下界分母即可。固定半径时扭转角配分比不超过一，由 Fourier 非负性。好事件上总扭转不为零，环上 $\sum_i(1-\cos b_i)$ 有依赖 $x$ 的严格正下界。零扭转在三个相对角的 $O(|t|^{-1/2})$ 窗内保留至少各键最佳值乘 $c|t|^{-3/2}$ 的积分。两个估计给配分比趋零。

## 块内积分

取[规则细块](block.md#两个格距) $B=\{0,\ldots,k-1\}^3$，$G_k=(D^\mathsf T D)^+$，$P$ 是内部边表中到 $\ker\partial$ 的正交投影，$\partial=-D^\mathsf T$。块表面的紧链角已按[消角步骤](membrane.md#在有限区域消去两类链角)在 Maxwell 项中置零。内部只保留上节孤圈，记对应的内部对偶边集为 $\mathcal C$。给定穿面整数和细点外荷，内部所需净流出为整数表 $p$。要求 $\sum p=0$，否则为零。令
$$
      V(p)=-DG_k p,\qquad Y\sim\mathcal N(0,cP),\qquad z=e^{-1/(2c)}.
$$
内部配分除以零荷内部配分等于
$$
   z^{\langle p,G_k p\rangle}\,\mathcal R_t(V(p)),\qquad
   \mathcal R_t(v)=
      \frac{E\prod_{b\in\mathcal C} W_t(Y_b+v_b)}
           {E\prod_{b\in\mathcal C} W_t(Y_b)} .
                                                                    \tag{3}
$$
允许每个 $b$ 用不同的 $t_b$，以下各局部公式仍成立。$V(p)$ 是散度为 $p$ 的最小平方范数的实流。

**推导。** 在所有内点作规范角平均，若将链角重新取主值，按相应整数平移调整面表。此操作保持 $X$ 和 $dm$。内点的梯度在所有已消去的表面链上为零，故不影响消角。由此得到 (1) 的因子。内部链角给的实位移矩阵 $T=*d$ 的各列为对偶基本方圈，生成整张内部图的整数闭流格 $\Lambda$。这可由矩形盒中沿不同方向交换相邻步来证。因而模 $\Lambda$ 后，$Tb/(2\pi)$ 的分布是 $\ker\partial/\Lambda$ 上的 Haar 概率，满射的紧环面群同态推前保持 Haar。在整数解上求和即给 $\partial X=p$ 的仿射实空间的 Lebesgue 积分乘同一个常数。全部拓扑扇区保留很重要。以 $V(p)$ 为原点分离正交高斯即得 (3)。

两个性质将用来控制归一化。

1. $0<\mathcal R_t(v)\le1$。展开分子，每个 Fourier 系数为 $\prod w_{s_b}(t_b)$ 乘 $e^{-2\pi^2 c\|Ps\|^2}$，$s$ 在 $\mathcal C$ 外取零。除以分母后成为对称概率。因此 $\mathcal R_t(V(p))$ 是关于 $p$ 的一个特征函数，对非零和 $p$ 也可用同一右式定义。可在一个块的所有角上加独立于原高斯角表的随机偏移表来实现该乘子。
2. 在任意固定紧 $t$ 范围内，$\mathcal R_t(v)\ge\exp(-C\sum_{b\in\mathcal C}v_b^2)$。以分母为基准测度，$f_t'$ 的均值因反号对称为零。对 $f_t(Y_b+v_b)-f_t(Y_b)$ 用二阶余项下界和 Jensen 即得。常数不依赖圈数。

## 小方差的相对估计

对所有实 $v$，$c$ 充分小时，
$$
  \boxed{\quad
       \left|\log\mathcal R_t(v)-\sum_{b\in\mathcal C}f_{t_b}(v_b)\right|
                 \le C c\sum_{b\in\mathcal C} v_b^2 .
    \quad}                                                         \tag{4}
$$
重要的是右边只看流的能量，不必乘以一块内的圈数。

记分母加权后的 $Y$ 律为 $\nu$，置
$$
         U(Y)=\sum_{b\in\mathcal C}
                      (f_{t_b}(Y_b+v_b)-f_{t_b}(Y_b)).
$$
对 $0\le a\le1$，$e^{aU}\nu$ 在 $\ker\partial$ 中的负对数 Hessian 至少为 $c^{-1}-C\ge(2c)^{-1}$。归一后记为 $\nu_a$。于是
$$
    \frac{d^2}{da^2}\log\nu(e^{aU})
       =\operatorname{Var}_{\nu_a} U
       \le 2c\,\nu_a(\|\nabla U\|^2)\le Cc\sum_{b\in\mathcal C} v_b^2 .
$$
同样 $\nu(Y_b^2)\le2c$。将 $\nu U$ 逐项按 $v_b$ 展开到含二阶积分余项。一次项因反号对称为零，且
$$
      |\nu(f_{t_b}''(Y_b+x))-f_{t_b}''(x)|
                         \le C\nu(Y_b^2)\le C'c
$$
由四阶导数有界得到。两步合并证明 (4)。

这里的强凸方差界有简短的有限维证明。在正交坐标中，若 $d\mu\propto e^{-W}dx$，$W''\succeq\delta I$，令 $L=\Delta-\nabla W\cdot\nabla$。对紧支光滑 $h$，两次分部积分得
$$
     \mu((Lh)^2)=\mu(\|h''\|_{\rm HS}^2+\nabla h\cdot W''\nabla h).
$$
故 $|\mu(F Lh)|^2\le\delta^{-1}\mu(\|\nabla F\|^2)\mu((Lh)^2)$。$Lh$ 的线性张成在均值零空间稠密。若 $b\in L^2(\mu)$ 垂直它，则 $\operatorname{div}(e^{-W}\nabla b)=0$ 分布成立，故 $b\in H^1_{\rm loc}$。确实对紧支截断 $\chi b$ 的 Laplace 矩阵右端可写成局部 $L^2$ 项和一阶导数之和，取 Fourier 即得。再以 $\chi_R^2 b$ 弱测试，$\chi_R$ 为半径 $R$ 球上取一、梯度至多 $C/R$ 的紧支截断，得 $\mu(\chi_R^2\|\nabla b\|^2)\le C R^{-2}\mu(b^2)$，故 $b$ 为常数。取上确界给所用的方差界。

## 一块中的多个穿面标签

每个面的内侧放一层上述孤圈。取深度 $d_0=2$，即正方形原格顶点的法向坐标为 $2$ 或 $k-2$。其余两坐标范围为 $j,j+1$ 与 $l,l+1$，要求
$$
      j,l\equiv (k-1)/2\pmod 4,\qquad
      6\le j,l\le k-7 .
$$
所以各圈互不相邻，且不邻接任何块表面顶点。令 $u$ 是一条穿面边在该块的端点，记
$$
      d_u=-DG_k\delta_u,\qquad
      r_{t,u}(j)=\exp\left(\sum_{b\in\mathcal C}f_t(j d_u(b))\right).
                                                                    \tag{5}
$$
这里 $j$ 为整数流量。$r_{t,u}$ 既在 $(0,1]$ 内，也是整数参数的特征函数，由 (1) 看出。对不同的穿面标签可各取独立角偏移来实现这些因子的乘积。

用于 [高斯角比较](neumann.md) 的几何界为
$$
\begin{aligned}
 |d_u(b)|&\le C(1+\operatorname{dist}(u,b))^{-2},\\
 \sup_u\sum_v K(u,v)&\le C(\log k)^2,\qquad
 K(u,v)=\sum_{b\in\mathcal C}|d_u(b)d_v(b)| .
\end{aligned}                                                       \tag{6}
$$
第二行按穿面标签端点 $v$ 求和，允许多个标签同点。第一行由[自由盒的热核估计](neumann.md#核估计和半空间常数)加一次差分。具体是对乘子再乘一个 $e^{ip_j}-1$，分部积分给 $C_m(1+t)^{-2}(1+|x|/\sqrt{1+t})^{-m}$ 的核差界。至 $k^2$ 的周期像及较晚时刻积分误差为 $O(k^{-2})$，反射像各自同样估计。第二行按两层二维位置各花一次对数。若 $u$ 为[中央取样点](membrane.md#一个标量与同一种面权)，则 $\|d_u|_{\mathcal C}\|_2\le C/k$。

设 $Q$ 是块中央至多 $d$ 个单位荷，$\ell_p$ 为各穿面标签在本块的净流出，端点 $u_p$，$T=\sum_p|\ell_p|$。令 $p_0=Q-\sum_p\ell_p\delta_{u_p}$，求和指标不同的标签可以同点。由 (4)–(6) 得
$$
 \left|\mathcal R_t(V(p_0))-\prod_p r_{t,u_p}(\ell_p)\right|
 \le C_d\left((c+k^{-1})(1+T)^2+
      \sum_{p\ne r}|\ell_p\ell_r|K(u_p,u_r)\right).                 \tag{7}
$$
确实，各 $d_u$ 的二范数平方是 $G_k(u,u)\le C$。由 $f_t(0)=f_t'(0)=0$ 和有界二阶导数，$|f_t(x+y)-f_t(x)-f_t(y)|\le C|x y|$。先去中央荷，再依次分开各穿面标签。最后两种对数都非正，恢复指数的代价不增。

## 半空间极限与非零斜率

记 $\mathbb H=\{0,1,\ldots\}\times\mathbb Z^2$，$G_{\mathbb H}$ 为[反射极点的半空间核](neumann.md#隔离一个穿面标签)。令 $\xi\in(\mathbb Z/4\mathbb Z)^2$，$v$ 遍历 $4\mathbb Z^2$，定义
$$
\begin{aligned}
      b_{\xi,v}&=G_{\mathbb H}((0,\xi),(2,v))
                    -G_{\mathbb H}((0,\xi),(1,v)),\\
      r_t(\xi)&=\exp\left(\sum_v f_t(b_{\xi,v})\right),\qquad
      A(t)=\frac1{16}\sum_\xi r_t(\xi)^2 .
\end{aligned}                                                       \tag{8}
$$
选 $\xi$ 的任意代表。$b_{\xi,v}=O((1+|v-\xi|)^{-2})$，故和绝对收敛且可在实紧集任意固定阶微分。若穿面端点 $u$ 到四条棱的距离至少 $2s$，以 $\xi$ 为它相对于中央坐标的切向余类，则
$$
          |r_{t,u}(1)-r_t(\xi)|\le C\frac{\log(2s)}{s^2}.             \tag{9}
$$
在距 $u$ 至多 $s$ 的本面孤圈位置，半空间反射以外各像及周期误差按 (6) 的推导至多 $C/s^2$。用 $|f_t'(x)|\le C|x|$ 和二维距离求和得本项。在其余位置，$f_t(x)=O(x^2)$，按同一距离衰减求和至多 $C/s^2$，包括其它五个面。

由 (2)，令
$$
       B=\frac1{16}\sum_{\xi,v}(1-\cos(2\pi b_{\xi,v}))>0 .
$$
严格正性只需 $\xi=v=0$ 的项。此时 $b_{0,0}=G(3 e_1)-G(e_1)$ 严格负且绝对值小于一。严格性由一维格热核在正半轴相邻差为正得到，可对差的方程使用正性及从首点到各点的正路径。于是
$$
     A(t)=1-B/(4u^4)+O(u^{-6}),\qquad
                    A'(t)=B/u^5+O(u^{-7}) .                       \tag{10}
$$
又 $A(t)\to0$ 当 $t\to-\infty$，因为每个余类至少有一个 $b_{\xi,v}$ 非整数，同样由固定切向位移处的一维法向热核严格性和 $0\le G\le g_0<1/3$ 得出。故可以选一个有限的 $t_0$ 且有 $A'(t_0)>0$。其邻域内的有效余弦强度具有真正的一阶质量响应。
