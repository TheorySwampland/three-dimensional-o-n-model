# 有界曲率上一个高度界足以强制光锥取等

**条件定理，研究推导待复核。** 加强[光滑下包络](smooth.md)。不假定任何形状导数存在。只在一个固定二阶导数界下要求读数对高度 Lipschitz。对曲率很大的小弧，推进到一条严格凹的局部图上，再沿切线放入许多份旋转的图。次模性将每份损失限制到总损失除以份数。这一步代替了响应测度的无集中条件。

## 条件和结论

沿用[光滑剖面](smooth.md#条件)的光锥、$0<\kappa<1/10$、对数高度 $y=\log\ell$，定义域只取 $\|y'\|_\infty<\kappa$ 的实光滑函数。假设一份实读数 $F$ 满足

* 常数平移、旋转和域内小 Lorentz 推进不变。
* 非负光滑改动 $a,b$ 的支撑相距正量时，有
  $$
          F(y+a)-F(y)\ge F(y+a+b)-F(y+b),                           \tag{1}
  $$
  只在四份都合法时要求。
* 对 $\|y'\|_\infty,\|z'\|_\infty\le\kappa/2$，$\|y''\|_\infty,\|z''\|_\infty\le10^9$，有
  $$
                |F(y)-F(z)|\le C_0\|y-z\|_\infty .                  \tag{2}
  $$
  常数 $10^9$ 只为固定下述截断。只假设 $z\ge y$ 时的下界也够，因为加常数可以按任意方向排列两份读数的参数，高度差至多增至两倍。

则有 $\epsilon>0$ 仅依赖 $\kappa$，使
$$
            \boxed{\quad \|y'\|_\infty<\epsilon\quad
                       \Longrightarrow\quad F(y)=F(0).\quad}       \tag{3}
$$
这里 $y$ 光滑，二阶导数不限。这仍是关于尺度不变平均读数的条件命题，未由三维 XY 取得 (1)、(2) 和实际四模误差之间的比较。

写 $J(y;p)=F(y+p)-F(y)$。由[高度放大与排序](tangent.md)在任一完整对数仿射圆 $z$ 上，若 $w$ 为固定光滑测试，则 $J(z;tw)=o(t)$。此外，对于 $y\le z$ 且在 $p$ 的支撑邻域中相同的两份背景，$p\ge0$ 时有
$$
                             J(y;p)\ge J(z;p).                     \tag{4}
$$
只须用 (1)。也可按[有序变化与更换参考系](smooth.md#重合区间与参考系)沿一条逐点不减、在该邻域不变的路径使用 (4)。在每个相邻坐标系中，改动只作相同的角度复合。每步的背景和改动后剖面都留在定义域内即可。

## 局部响应的下界

取 $\epsilon_0>0$ 足够小，仅依赖 $\kappa$。设 $p\ge0$ 光滑，支在角长 $d$ 的区间内，且
$$
     \|y'\|_\infty\le\epsilon_0,\qquad
     B\ge 10^4(1+\|y''\|_\infty),\qquad
                           0<d\sqrt B\le c_\kappa .
$$
则对二阶范数充分小的 $p$，
$$
          J(y;p)\ge -C_\kappa C_0\,d\sqrt B\,\|p\|_\infty .          \tag{5}
$$
只需在 $B,d$ 固定后要求小量，且门槛对上述背景可一致选取。

### 放进一段严格凹弧

把区间中心移到零且 $y(0)=0$，用[局部放大曲率](smooth.md#局部放大曲率)中的 $V,m_t,h_t,L_t$。取 $\gamma=10^{-6}\kappa$，$\epsilon_0\le\gamma/100$，$r=\gamma/\sqrt B$，$c_\kappa$ 足够小。具体地，
$$
 l=e^y,\quad m_t=1+tB(1-\cos\theta),\quad
 V=m_1+\chi(l-m_1),\quad L_t=(1-t)l+tV ,
$$
其中 $\chi$ 在 $|\theta|\le r$ 为一，在 $|\theta|\ge2r$ 为零，中间取值在 $[0,1]$，用该页规定的斜率及二阶导数界。记 $\lambda=\sqrt{1+2B}$，$h=h_1$，故 $h'=\lambda/m_1$，$h(0)=0$。有 $l\le V$，两份在 $p$ 的支撑邻域相合。按 (4) 逐步换到末端参考系，得到
$$
     J(y;p)\ \ge\ J(z;w),\qquad
         z=\log(V/m_1)\circ h^{-1},\quad w=p\circ h^{-1} .         \tag{6}
$$
这里只用所引页中到式 (7) 为止的坐标计算，不用该页的测度假设。所有中间背景的斜率至多 $\kappa/2$，末端还满足 $\|z''\|_\infty\le10^6$。因 $B$ 固定，$p$ 可取到在每份坐标中仍有充分余量。

写 $\varphi=h(\theta)$。因 $h(r)>\gamma$，$|\varphi|\le\gamma$ 时 $V=l$。此处
$$
 z(0)=0,\qquad |z'(0)|\le\epsilon_0/\lambda,\qquad
 z''(\varphi)=
     \frac{m_1^2 y''+m_1m_1'y'-m_1 m_1''}{\lambda^2}
         \ \in[-1,-1/4].                                         \tag{7}
$$
末式用 $m_1''=B\cos\theta$，$|m_1'|\le\gamma\sqrt B$ 及对 $B$ 的选择。全圆还有 $|z|\le 6\gamma^2$，$\|z'\|_\infty\le10^3\gamma$，由 $|V-m_1|\le3\gamma^2$ 和同一坐标估计即得。

### 在切线上并排放置

$w$ 支在 $|\varphi|\le u$，$u=2\sqrt B\,d$。取 $a=100u$，在 $[-\gamma/16,\gamma/16]$ 内放 $M\ge c\gamma/a$ 个间隔 $a$ 的点 $s_i$，其中 $c>0$ 为数值常数。令
$$
   z_i(\varphi)=z(\varphi-s_i)+z'(0)s_i,\quad
   w_i(\varphi)=w(\varphi-s_i),\quad L(\varphi)=z'(0)\varphi .
$$
切线 $L$ 只在 $|\varphi|\le\gamma/2$ 内使用。在该区间按 (7)，
$$
       (\varphi-s_i)^2/8\le L-z_i\le(\varphi-s_i)^2/2 .
$$
故 $|\varphi-s_i|\le a/8$ 时 $z_i$ 最高。

取一份共同光滑上界 $Z$。在 $|\varphi|\le\gamma/4$ 内先取 $L$，再在每个 $|\varphi-s_i|\le a/8$ 中用光滑截断换成 $z_i$，中央 $|\varphi-s_i|\le a/16$ 完全换入。在 $\gamma/4\le|\varphi|\le\gamma/2$ 把 $L$ 光滑换成常数 $8\gamma^2$，外部保持此常数。每次插值权在 $[0,1]$ 中，前两阶导数至多为过渡宽度相应倒数幂的 $100$ 倍。每处都在相应的上界之间插值，故
$$
                  Z\ge z_i,\qquad Z=z_i
                  \text{ 在 } w_i \text{ 的支撑邻域内}.
$$
小区间内 $|L-z_i|\le a^2/128$，$|L'-z_i'|\le a/8$。故所有过渡的斜率至多 $10^4\gamma$，二阶导数至多 $10^7$。这两个界不依赖放入的份数。

对足够小的 $p$，$Z+\sum_iw_i$ 也满足 (2) 的导数限制。由 (1)、(4) 和平移不变，
$$
   -C_0\|p\|_\infty
       \le J\left(Z;\sum_i w_i\right)
       \le\sum_i J(Z;w_i)
       \le\sum_i J(z_i;w_i)=M J(z;w).
$$
和的上确界范数只付一份，因为支撑互离。结合 (6) 即得 (5)。

## 从局部下界到路径比较

先记录 (5) 的一个后果。对固定的 $K$，若两份背景 $y,z$ 的斜率不超过 $\epsilon_0/2$ 且二阶导数不超过 $K$，在两者二阶范数距离充分小时有
$$
                |F(y)-F(z)|\le C_K\|y-z\|_\infty .                 \tag{8}
$$
令 $p=z-y+\|z-y\|_\infty$。选 $B=10^4(2+K)$，取一份固定的非负光滑单位分解，使每块的支撑长至多 $c_\kappa/\sqrt B$。将 $p$ 依次按各块加给 $y$，在每个当前背景上用 (5)，给出一个方向。加到最后与 $z$ 只差常数。反向交换即可。这里每步背景都在 (5) 的允许范围内，因为先固定 $K$ 和有限分解，再让二阶范数距离足够小。特别地，在以下任何一条固定光滑路径上读数都连续。

取 $\epsilon$ 比 $\epsilon_0$ 充分小，$\|y'\|_\infty<\epsilon$，平移常数后 $y(0)=0$。用[光滑下包络的构造](smooth.md#一张光滑下包络)，取固定 $B_0$ 足够大，$\theta_i$ 等距，作
$$
 \begin{aligned}
 L_i &=l(\theta_i)+l'(\theta_i)\sin(\theta-\theta_i)
                          +B_0(1-\cos(\theta-\theta_i)),\qquad l=e^y,\\
 P_\delta&=\mathbb E\min_{1\le i\le N}(L_i+\delta\xi_i),\\
 W_s&=(1-s)b+s P_\delta,\qquad Z_{i,s}=(1-s)b+sL_i ,
                      \quad b=1\ \text{或}\ b=l,\quad 0\le s\le1 .
 \end{aligned}
$$
这里 $\xi_i$ 为独立中心化、光滑密度、绝对值小于一的噪声。回顾该处只用几何的三项性质。

* $W_s\le Z_{i,s}$，在各好开集 $G_i$ 上相等。好开集以外可用固定 $N$ 下有限个长 $O_N(\delta)$ 的开区间覆盖。
* $\|\log W_s\|_\infty+\|(\log W_s)'\|_\infty\le C\epsilon$，$\|(\log W_s)''\|_\infty\le C_N/\delta$。$N$ 先充分大，$\delta$ 再充分小。$\|P_\delta-l\|_\infty\le C_y/N^2+\delta$。
* 由[同一组好区间](smooth.md#两条路径和同一组好区间)的坐标路径，从 $\log W_s$ 到 $\log Z_{i,s}$ 可沿一条上升路径作 (4)，只要改动紧支在 $G_i$ 内且二阶范数足够小。末端合法坐标中的背景记为 $z_{i,s}$。它的斜率至多 $\epsilon_0/4$，其二阶导数有与 $N,\delta$ 无关的界 $C_y$，并且 $b=1$ 时它是对数仿射圆。

### 只作有限个小改动

固定 $N,\delta$ 及参数 $s$，记 $x_s=\log W_s$，取 $\tau>0$ 趋零。比较 $x_s$ 与 $x_{s\pm\tau}$，只在参数区间内比较。令
$$
       p_\tau=x_{s\pm\tau}-x_s+M_b\tau,\qquad
       M_1=C_y,\qquad M_l=C_y(1/N^2+\delta).
$$
取 $C_y$ 足够大，$0\le p_\tau\le2M_b\tau$，且 $p_\tau/\tau$ 在二阶范数中收敛到固定光滑方向。

在好开集和坏区间的这份有限覆盖下选一次光滑非负单位分解。把 $p_\tau$ 依次按每份相加。好开集 $G_i$ 即使不连通也只放一份。设某步正在加 $p_{\rm now}$，此前已加 $p_{\rm old}$。

对坏区间的步骤，在背景 $x_s+p_{\rm old}$ 上用 (5)，其中 $B=C'_N/\delta$。由于区间长度为 $O_N(\delta)$，全部这些步骤的增量之和下界为
$$
                         -C''_N\sqrt\delta\, M_b\tau .
$$
固定 $N,\delta$ 后才送 $\tau\to0$，各份在二阶范数中都趋零。这里和下文带下标 $N$ 的常数允许依赖 $y$。

对好开集的步骤，把 $p_{\rm old}$ 加在整条坐标路径的每份背景上，保持原有差值和重合区。每步都能用 (4)，因为 $\tau$ 充分小时原斜率的严格余量仍在。令撇号表示将该改动按末端的角变换复合，得
$$
   J(x_s+p_{\rm old};p_{\rm now})
               \ge J(z_{i,s}+p_{\rm old}';p_{\rm now}').            \tag{9}
$$
* 若 $b=1$，(9) 右侧为 $o_{N,\delta,s}(\tau)$。把两项相对于 $z_{i,s}$ 分别使用[圆的一阶零增量](tangent.md)。各改动除以 $\tau$ 在二阶范数中都有固定极限，换成这一固定方向的代价由 (8) 为 $o(\tau)$。
* 若 $b=l$，由末端背景的统一二阶界及 (8)，(9) 右侧至少为 $-C'_y M_l\tau$，与 $N,\delta$ 无关。

### 两个方向

由常数平移不变，全部增量之和就是 $F(x_{s\pm\tau})-F(x_s)$。故沿两方向的下 Dini 导数均不小于
$$
             -C''_N\sqrt\delta\, M_b
                 -\mathbf1_{\{b=l\}} C'_y N M_l .
$$
右侧与 $s$ 无关。这里 $\mathbf1_{\{b=l\}}$ 指第二条路径。由 (8) 的连续性，反向也取一次，即有
$$
        |F(\log P_\delta)-F(\log b)|
           \le C''_N\sqrt\delta\, M_b+\mathbf1_{\{b=l\}}C'_y N M_l .
$$
例如正向把右侧乘 $s$ 加到读数上，再加 $\eta s$，$\eta>0$。每个闭子区间的最大值只能在右端点，令 $\eta\downarrow0$ 即可。无须将任何关于 $s$ 的余项作一致估计。

先固定 $N$ 送 $\delta\downarrow0$，再送 $N\to\infty$，即得 (3)。相较于[测度版本](smooth.md)，本页只用固定曲率范围内的高度界，控制的是两份剖面本身的读数差。仍未证明光锥上出现这样的 $F$，也未将[正间隔磁读数](split.md)的并代数转为完整双锥。
