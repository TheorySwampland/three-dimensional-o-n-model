# 直轴和面对角的低能延拓在交域上指数相合

**研究推导，待复核。** 取零场最近邻各向同性 XY 或 Ising 的全格自由态。下文固定任一坐标二平面。只用这张平面中的方向，第三坐标可在读数内任意变化。格步为长度单位，全格上的平移为 $\tau_q$。

## 两类反射空间

取一组有向正交单位向量 $e,f$。一种选择是两条格轴，另一种是把格轴在该平面内旋转 $45^\circ$，允许改取符号及交换两条轴。第一种令 $l=1$，第二种令 $l=\sqrt2$。均有 $le,lf\in\mathbb Z^3$。

用 $q\cdot e=0$ 的整面反射空间 $\mathcal H_e$，内积为 $\langle F,G\rangle_e=\mathbb E[(\overline{\theta_e F})G]$，$\theta_e$ 只反射位置。取非负半空间的有界局部函数作稠密族。沿 $le$ 的正移诱导正自伴收缩 $A_e$，沿 $lf$ 的平移给对易酉 $U_f$。轴向见[全格谱锥](../../ward/flux/cone.md#联合谱的下界)。面对角情形，反射层 $x_1+x_2=0$ 本身分离两侧，不存在跳过这一层的键，有限对称自由盒或柱中的条件反射给出正性。沿 $le$ 前进一步跨两层，关于中间层的反射给 $\langle F,A_eF\rangle_e\ge0$，也可直接用[对角正转移 $QQ^*$](../../ward/flux/gap.md#反射方向上的正转移)。正移对称，$\|A_e^j F\|_e\le\|F\|_\infty$，迭代 Cauchy–Schwarz 即得收缩。所用自由耗尽极限在各方向相同，见同一处的角色矩比较。

按实际长度写
$$
                  A_e=e^{-lH_e},\qquad U_f=e^{ilP_f},
                  \qquad -\pi< lP_f\le\pi ,
$$
允许 $A_e=0$ 的谱点上 $H_e=+\infty$。在两类方向上都有某个共同的有限常数 $C>1$ 使联合谱满足
$$
                          |p|\le C E .                               \tag{1}
$$
面对角时可按[轴向证明](../../ward/flux/cone.md#联合谱的下界)原样取
$\langle F,A_e^j U_f^kF\rangle_e$，两个固定读数相距至少 $lj$。由[分离解析图](../../ward/flux/chart.md#用于高阶位移)的有界局部读数版本，沿固定格向 $lf$ 作 $2m$ 阶差分，得到
$$
 \int e^{-ljE}|2\sin(lp/2)|^{2m}\,d\nu_F(E,p)
     \le C_F\left((C_1m/j)^{2m}+4^m e^{-c_1j}\right),
       \qquad 1\le m\le c_0 j .
$$
这里 $\nu_F$ 为 $F$ 的正谱测度，$j$ 的起用下限可随 $F$ 变化。取 $m=\lfloor\alpha wj\rfloor$ 检测 $|2\sin(lp/2)|\ge w$，$\alpha$ 足够小且固定，即排除 $lE<c_2w$。取有理 $w>0$，再用稠密性即得 (1)。这一步没有用对角半步作为正转移。

## 低能函数

以下允许 (1) 只在 $E\le b$ 内成立，$b>0$ 可很小，但固定且两类方向共用同一 $b,C$。固定有界局部读数 $L_0,R_0$，考虑
$$
                C(q)=\mathbb E[L_0\,\tau_q R_0].
$$
给定 $(e,f)$，取整数 $j_0\ge0$ 足够大，使
$$
      a=[\overline{\theta_e\tau_{-j_0le}L_0}]_e,\qquad
      c=[\tau_{j_0le}R_0]_e
$$
都为非负半空间向量。$N$ 为趋于无穷的正整数。对复坐标 $t,x$，定义
$$
 F_N(t,x)=\left\langle a,\
  \mathbf1_{\{H_e\le b\}}
      \exp\{-(Nt-2j_0l)H_e+iNxP_f\}\,c\right\rangle_e .              \tag{2}
$$
因有低能截止，此函数整。在实点 $q=N(te+xf)$ 且 $Nt,Nx\in l\mathbb Z,\ Nt\ge 2j_0l+l$，撤去截止的表达恰为 $C(q)$。故在任意 $t\ge t_0>0$ 的这些格点上，(2) 与 $C(q)$ 相差至多 $C_{L_0,R_0} e^{-bNt_0}$。在开域
$$
                    \mathcal T_e=\{\operatorname{Re}t>
                                             C|\operatorname{Im}x|\}
$$
上 (2) 的模至多 $\|a\|\|c\|e^{2j_0 lb}$。这两项估计可以同时使用，未把全谱的速度常数换成低能常数。

## 交域估计

将 $(e,f)$ 旋转 $\alpha=\pi/4$ 得 $(e',f')$，令
$$
   t'=t\cos\alpha+x\sin\alpha,\qquad x'=x\cos\alpha-t\sin\alpha .
$$
用原来一对 $L_0,R_0$ 定义相应 $F'_N$。在交域 $\mathcal T_e\cap\mathcal T_{e'}$ 的任意紧子集 $K$ 上有
$$
          \sup_K |F_N(t,x)-F'_N(t',x')|
                   \le C_{K,L_0,R_0}\, e^{-\gamma_K N},
                         \qquad\gamma_K>0.                           \tag{3}
$$
指数率只依赖 $K,b,C$。可在允许的 $N$ 起点中计入固定读数支撑。

**证明。** 交域凸，含 $(t,x)=(1,0)$ 的小复邻域。两格子 $l(\mathbb Ze+\mathbb Zf)$ 和 $l'(\mathbb Ze'+\mathbb Zf')$ 在该平面内的交为面对角格。取面对角格的一组正交基作为实坐标，点列为 $1/N$ 网格，在固定的内区实盒上 $t,t'$ 同时有正下界。因此差函数在这些网格点上有 $O_{L_0,R_0}(e^{-\gamma N})$ 的界。它在包含实盒的固定复多圆盘内还有一致常数界。

为明确从格点到复开集的一步，取该盘半径 $r$，任选足够小的固定 $\rho\ll r$，在每轴内区 $[-\rho,\rho]$ 的网格中取 $m+1$ 个近等距节点，$m=\lfloor\delta N\rfloor$，$\delta$ 足够小。坐标中心可平移，节点间距至少 $\rho/m$。在复半径 $\rho$ 的小盘中，Lagrange 权绝对和至多 $C_0^m$，由分母中左右各自的阶乘界得到。在半径 $r$ 的圆上取 Cauchy 围道，单轴插值余项至多为常数乘 $(2\rho/(r-\rho))^{m+1}$。两轴张量插值时，余项至多多付 $1+C_0^m$；全插值项至多 $C_0^{2m}$ 乘网格小量。先取 $\rho/r$ 小，再取 $\delta$ 小，便在复小盘得到指数小界。

从这个小盘到 $K$，在交域内沿线段用有限个内球传递。每次在同心三球用对数凸性，最内球已有指数小界，最外球有 (2) 的一致界，则中球仍有某个正指数率。多复变量的球只需沿过球心的各复直线应用三圆定理。线段并的紧性给出有限步数和共同指数率，得到 (3)。
