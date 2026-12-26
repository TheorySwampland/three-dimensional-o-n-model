# 同侧两源的总方向开迹双访

**有限图推导，待复核。** 用[折叠源路径](../../../ising-to-o-n/work/sector/residue/source.md)的镜面对称有限铁磁 XY 图。左内区 $L$，其镜像为右内区，镜面过点，左右之间无直接跳过镜面的边。镜像记为 $x'$。折后总方向记为 $\eta$，差方向记为 $\alpha$。内部的 $\eta,\alpha$ 荷表为 $s,d$ 时，红、蓝两侧物理荷依次为 $(s+d)/2,(s-d)/2$，蓝侧再移到相应镜像点。镜面只要求 $\eta$ 平衡。仍用
$$
             G_{ab}=\langle z_a\bar z_b\rangle,\qquad
             F_{a_1\ldots a_m;b_1\ldots b_m}
             =\left\langle\prod_i z_{a_i}\bar z_{b_i}\right\rangle .
$$

## 结论

在同一红层取 $u$ 正腿、$v$ 负腿，故
$$
                   s=d=u-v.
$$
保留两个外标签，允许 $u=v$。在总方向 $\eta$ 的每个点包括镜面均匀配对，取 $u$ 到 $v$ 的唯一带标签开迹 $\gamma$。记其测度为 $\mu$，只除以真空配分，故总质量为 $V=G_{uv}$。对 $x,y\in L$ 令 $g=G_{xy}$。若
$$
 \max\{G_{ab}:a\in\{u,v\},\ b\in\{x,y\}\}\le B,\qquad
 \max\{G_{ab'}:a,b\in\{u,v,x,y\}\}\le B,
$$
则有绝对常数 $C$ 使
$$
 \boxed{\qquad
          H(x,y)=\mu(x,y\in\gamma)\le C B^2(V+g+B).
       \qquad}                                                         \tag{1}
$$
特别当 $V,g,B\le b$ 时右边可取 $C'B^2 b$。$V,g$ 均可远大于 $B$，且两团内部各自允许重合。交换红蓝同样成立。

## 换向与删路

先设 $x\ne y$。只在 $\eta$ 中增添 $\pm2(x-y)$，四枚新外腿带各自标签。记 $N_+,N_-$ 为新测度中原 $u,v$ 两标签没有直接相连的质量。按[双访换向 (3)](../../../ising-to-o-n/work/sector/residue/source.md#一访与双访的定向转换)，
$$
                         H(x,y)\le\tfrac92(N_++N_-).                \tag{2}
$$
该换向先固定无向副本重数及 $\alpha$，再暂不在 $x,y$ 处作 $\eta$ 配对，全程不改变 $\alpha$。故 $d$ 取 $u-v$ 而非跨面源的 $u+v$ 仍适用。

照[删路内积](../../../ising-to-o-n/work/sector/residue/source.md#同一个删路内积)从原 $\eta$ 开迹披露每条副本及其 $\alpha$ 方向。余图 $\eta$ 荷为零，$\alpha$ 荷在内点为偶数 $2q$，故红蓝荷为 $q,-q$。同层两外腿只改变 $q$ 的值，不改变整数性。以 $p_w=\sqrt{t_w}$ 分配余半边及余下的 $\eta$ 外端，弱化耦合为 $K_{ab}=p_a p_b J_{ab}$。镜面上同样拆配对阶乘。记 $Z_K(Q;m)$ 为给镜面角留 Fourier 指标 $m$ 的单侧未归一化荷配分系数。对披露权及 $m$ 的计数测度取实内积，记
$$
  Z_0=Z_K(q;m),\qquad X=Z_K(q+x-y;m),\qquad
  Y=Z_K(q+y-x;m),\qquad P=p_xp_y .
$$
镜面卷积的另一侧取 $-m$，同时反转该侧内部荷，故 $\|Z_0\|^2=V$。只在 $\alpha$ 加 $\pm2(x-y)$ 时余下 $\eta$ 无外腿，得
$$
                \|X\|^2=F_{u x y';v y x'},\qquad
                \|Y\|^2=F_{u y x';v x y'}.                           \tag{3}
$$
只在 $\eta$ 加 $\pm2(x-y)$，限制原两端直接相连，披露该开迹后两侧余荷同增或同减 $x-y$，四枚余下的 $\eta$ 外端给出 $P^2$。因此
$$
        N_+=F_{u x x';v y y'}-\langle PX,PY\rangle,\qquad
        N_-=F_{u y y';v x x'}-\langle PX,PY\rangle .                 \tag{4}
$$
这些式子都不除以余图的配分函数。

## 单份移荷与误差

在 $\eta,\alpha$ 同时增添 $x-y$，对应 $F_{ux;vy}$。若 $u,v$ 直接相连，读数为 $\langle PX,Z_0\rangle$。否则 $x$ 正端必去 $v$ 负端，因为总方向在镜面亦已全配对。翻转这条 $\eta$ 路，保留各标签，变换后两荷为
$$
             s=u+v-x-y,\qquad d=u-v+x-y .
$$
故物理红层荷为 $u-y$，蓝层为 $v-x$，这部分至多为 $F_{u v';y x'}$。两种方向合起来有
$$
   \langle PX,Z_0\rangle\ge F_{ux;vy}-F_{u v';y x'},\qquad
   \langle PY,Z_0\rangle\ge F_{uy;vx}-F_{u v';x y'} .                 \tag{5}
$$
右边减项的两种配对均只用两条至多 $B$ 的长边，故每项至多 $2B^2$。对 $\cos(\theta_u-\theta_v)$ 和 $\cos(\theta_x-\theta_y)$ 用 Ginibre，不减项的平均至少 $Vg$。于是
$$
             \left\langle P(X+Y)/2,Z_0\right\rangle\ge Vg-2B^2 .
$$

按[复 Wick 上界](../../../ising-to-o-n/work/loop/overlap.md)，(3)、(4) 中每个六点矩至多
$$
                         Vg^2+C B^2(V+g+B).
$$
确实，三条边同时用 $u,v$、$x,y$、$x',y'$ 内部配对只有一种。其余配对若不保留 $u,v$，则至少两条线从 $u,v$ 各去另一团；若保留 $u,v$，则除主项外另两条均跨镜面。计数按标签进行，允许端点重合。

若 $V>0$，由内积平方非负及 $0\le P\le1$，
$$
 \begin{aligned}
 \langle PX,PY\rangle
  &=2\|P(X+Y)/2\|^2-\tfrac12(\|PX\|^2+\|PY\|^2)\\
  &\ge 2(Vg-2B^2)_+^2/V-Vg^2-C B^2(V+g+B)\\
  &\ge Vg^2-C' B^2(V+g+B).
 \end{aligned}
$$
代回 (4)、(2) 得 (1)。$V=0$ 时结论直接成立。若 $x=y$，暂不在 $x$ 配对，开迹访问 $x$ 时翻转 $v$ 到 $x$ 的总方向段，给 $s=u+v-2x$、$d=u-v$，故 $H(x,x)=F_{u v';x x'}\le2B^2$，这时 $g=1$。此换向与[源路径单访](../../../ising-to-o-n/work/sector/residue/source.md#一访与双访的定向转换)同样允许零长段。这样同点费用也已经计入。
