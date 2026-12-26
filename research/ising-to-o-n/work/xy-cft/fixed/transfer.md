# 一侧取等后的全部有限臂

**条件定理，研究推导待复核。** 在[割线预算](kernel.md)的根列上，取 $b_j=1$，$N_j=e^{s_j}$，$F_j(t)=F_{v_j}(s_j+t)$，$X_j(t)=X(s_j+t)\to X_*(t)$ 局部一致。只以
$$
        F_j(t)\,dt\rightharpoonup X_*(t)\,dt\quad\text{局部弱收敛}    \tag{1}
$$
为输入，因而亦可用其它试验取得的相同结论。下述原格作用在同一次转角和格胞平移下的平均熵，先在固定物理长度读数再缩短。结果允许所选磁场未定标为纯幂，条带率随半径改变。

## 任意有限试验的充分性

写 $r=e^t$，用相对长度 $u,v$ 定义
$$
     A_j(t,u)=E_{N_j r}(N_j r u),\qquad
     C_j(t;u,v)=A_j(t,u)+A_j(t,v)-A_j(t,u+v).
$$
两者均非负，$F_j(t)=A_j(t,v_j)/v_j$。设有一族非负试验 $q(t;u,v)$，要求
$$
      q(t;u,v)\le\liminf_j C_j(t_j;u,v)
                  \qquad(t_j\to t,\ u,v>0),                         \tag{2}
$$
$$
      \sup_{u,v>0} q(t;u,v)/\min(u,v)\ge X_*(t)\qquad\text{几乎处处}.
                                                                         \tag{3}
$$
例如 (2) 可用[有限磁读数](../modular/contact.md#两份磁代数)的 $q(r;ru,rv)$，由[任意聚点上的强局域实现](entire.md)无需双端幂。也允许在 (2) 中对多种试验逐个取下界，再取上确界。(3) 是尚未得到的反向条件。此时不要求两次切分的链式公式，已经有
$$
                       F_j\to X_*\quad\text{于 } L^1_{\rm loc}.        \tag{4}
$$
事实上 $v_j\le\min(u,v)$ 时，由递增凹性，
$$
        0\le C_j(t;u,v)\le A_j(t,\min(u,v))\le\min(u,v)F_j(t).
$$
所以 $\liminf_j F_j(t)\ge X_*(t)$ 几乎处处。负部 $[F_j-X_*]_-$ 由连续函数 $X_*$ 支配，趋于零的局部积分。由 (1) 即得平均正部也趋零。这里 (2) 对每个固定 $t$ 使用同一列时已经足够，不要求所取试验可测。若 (2) 在所有移动中心上成立，第 (3) 式也对所有 $t$ 成立，则在紧集上还有 $\sup_t[F_j-X_*]_-\to0$，否则取违例点的收敛子列即可。

## 两次切分后整个函数被确定

若另有 (2) 的试验满足[有限直臂律](pulse.md#同一移动半径上的所有直臂)，即几乎每个 $t$ 都有非负递增凹函数 $a(t,u)$，$a(t,0)=0$，使
$$
      q(t;u,v)=a(t,u)+a(t,v)-a(t,u+v),\qquad
      a(t,v)/v\to0\quad(v\to\infty),                                \tag{5}
$$
则对任意固定紧区间 $I\subset\mathbb R,\ U<\infty$，
$$
       \boxed{\qquad
        \int_I\sup_{0\le u\le U}|A_j(t,u)-a(t,u)|\,dt\to0 .
       \qquad}                                                       \tag{6}
$$
此时 $a(t,\cdot)$ 的初斜率为 $X_*(t)$，且可用同一光滑试验对有限臂两次差 $C_j$ 得到相应的一致积分收敛。只需 $a$ 对有理 $u$ 可测，或由下面的收敛另取几乎处处的可测版本。

证明只需对 (4) 中任意一条子列抽到 $F_j(t)\to X_*(t)$ 几乎处处。逐个固定好 $t$。按[原格凹极限](pulse.md#同一移动半径上的所有直臂)在该点抽取任意 $A_j(t,\cdot)$ 的局部一致极限 $e$，$0\le e(u)\le uX_*(t)$。由 (2) 及 (5) 有
$$
   e(u)+e(v)-e(u+v)\ge a(t,u)+a(t,v)-a(t,u+v).
$$
送 $v\to\infty$ 得 $e(u)\ge a(t,u)$，因为左侧不超过 $e(u)$，右侧趋于 $a(t,u)$。由 (3) 和凹性，
$$
     X_*(t)\le\sup_{u,v>0} q(t;u,v)/\min(u,v)
              \le\partial_+ a(t,0)\le e'_+(0)\le X_*(t).
$$
差 $h=e-a$ 非负、次可加且 $h'_+(0)=0$，因此 $h(u)\le n h(u/n)\to0$。所有凹极限一致，得到该子列几乎处处关于 $u$ 局部一致收敛。对给定 $U>0$，充分大 $j$ 时 $A_j(t,u)\le A_j(t,U)\le U F_j(t)$，与 (4) 合用即可先在所取子列再在整列得到 (6)。

若 (2)、(3)、(5) 对每个 $t$ 和移动中心都可用，任意满足 $F_j(t_j)\to X_*(t)$ 的 $t_j\to t$ 都给出 $A_j(t_j,\cdot)\to a(t,\cdot)$ 局部一致。这些移动中心由 (1) 和已知的负部一致小量总可选到，故 $t\mapsto a(t,\cdot)$ 也是连续的。确实沿 $t_l\to t$ 对每个 $t_l$ 取足够晚的好中心及足够精确的有限段逼近，再用前句。没有在任意固定中心断言 $F_j$ 的正部偏差逐点消失。

## 几何短臂的剩余量

由 (6) 与初斜率取等，
$$
   \lim_{u\downarrow0}\limsup_j
       \int_I\left(F_j(t)-\frac{A_j(t,u)}u\right)dt=0 .
$$
固定 $u$ 时括号最终非负。若只关心上式，可直接用 (4) 加 $\liminf A_j(t,u)\ge\sup_v q(t;u,v)$ 和后者除以 $u$ 趋于 $X_*(t)$ 的假设。取 $u_i=2^{-i}$，则
$$
   \sum_{i\ge l}\frac{q(t;u_i,u_i)}{2u_i}
        =X_*(t)-\frac{a(t,2u_l)}{2u_l}
$$
由逐项相减即得，右侧在局部积分中也趋零。这是对[实际饱和割线的次序](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Lattice/Roll/Saturation.lean)的有限窗版本。它没有给出缺额按所有 $l$ 求和仍有限，故不能单凭此式去掉[固定角端点](../selection/endpoint.md#只比较固定开角)的可和要求。
