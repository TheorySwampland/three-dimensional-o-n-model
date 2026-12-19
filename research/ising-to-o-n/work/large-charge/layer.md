# 在正场层内截断贯穿历史

取三维最近邻铁磁 XY，$\beta=\beta_\chi$。记 $Q_j=[-j,j]^3\cap\mathbb Z^3$，$G$ 为零场全格自由极限的点积，$W_j$ 为 $Q_j$ 外全固定为零角后的中心磁化。记
$$
 X_s=\sum_{x\in Q_s}G(x),\quad Y_s=\sum_{x\in Q_s,\ x_1=0}G(x),
 \qquad B=1+\sum_{j=1}^R G(je_1).
$$
$\mathcal T_R$ 仍是题设的自由侧壁、长度 $2R+2$ 的固定端曲率。对正场 $h$ 采用[混合扭角](arm.md)的记号 $M(h),K_h,\rho(h)$，其中 $\rho(h)=h^2\sum_x x_1^2 K_h(x)/2$。记
$$
 \chi=M(h)/h,\qquad \xi^2=\rho(h)/(hM(h)),\qquad Q(h)=hM(h)\xi^3 .
$$

## 无条件格点估计

以下 $C,c$ 只依赖模型，可逐式变化。令 $T=\mathcal T_R$，$r=\lfloor R/16\rfloor$，$W=W_{\lfloor r/8\rfloor}$。只需 $R$ 大于固定常数。对每个 $1\le s\le r/8$ 都有
$$
 \boxed{\quad
 Y_s\le C B\left(\frac{R^2 W^2}{T}\right)^2+C s^2 W^2 .
 \quad}                                                            \tag{1}
$$
这从[硬端贯穿 (1)](penetration.md)中去掉了从出发端开始平均的磁化比 $\overline W/W$，半径仅改变绝对倍数。特别地令 $H=X_R/R^2$，则**无须纪录条件**
$$
 W^2\ge c\min\left\{
 \frac{(HT)^{2/3}}{R^{4/3} B^{1/3}},\
 \frac{\sqrt H\,T}{R^{3/2} B^{1/2}}\right\}.                           \tag{2}
$$
在 $T$ 为纪录，即 $\mathcal T_j\le T$ 对 $1\le j\le R$ 时，还能把一整个层带加上正场。存在固定 $c_0>0$，对 $0<h\le1$ 有
$$
 \boxed{\quad R\rho(h)\le c_0 T\quad\Longrightarrow\quad
 Y_s\le C B\left(\frac{W}{R h}\right)^2+C s^2(W+M(h))^2
 \qquad (1\le s\le r/8).\quad}                                         \tag{3}
$$
要点是先证在背景场中仍有大批直接贯穿，再按改换终点的权重选取一个分离面。历史虽能任意回退，只有分离面附近的访问需计费。

## 保留硬端之间的直接读数

在 $D=Q_{4r}\setminus Q_r$ 用自由内部边，邻接内、外边界的场分别为 $u,v$，每条出界边都给 $\beta_\chi$。有
$$
 T_0=u^\mathsf T K_{u+v}v\ge c T .
$$
这是[分片比较 (3)](penetration.md)，把原柱左端分为有界多片后，分别将每片增至固定内盒，把距片中心超过 $4r$ 的部分全固定到另一端。

令 $F_l=\{x:|x|_\infty=l\}$，取
$$
 D_*=\bigcup_{3r/2\le l\le 5r/2} F_l,\qquad
 w=h\mathbf1_{D_*},\qquad b=u+v+w,\qquad K=K_b,\qquad T_h=u^\mathsf T K v .
$$
原来两个端的角速度为 $1,0$。把新增标签的速度定为零，由[相位单调性及标签公式](../lee/phase/rayleigh.md)得
$$
 T_0\le T_h+u^\mathsf T K w,\qquad
 u^\mathsf T K w\le T(u,w).
$$
后式去掉 $v$ 用了横向核随场下降。现把 $w$ 的支撑分为有界多片，每片含于某个 $x+Q_d$，$d=\lfloor r/16\rfloor$，$x\in D_*$。按横向核单调性分片求上界。对每一片，所有 $u$ 场的位置都在 $x+Q_{4d}$ 外。扩大图、把该盒外全固定到 $u$ 的标签，均只会增大两标签曲率。此时用[混合扭角 (1)](arm.md)得
$$
 u^\mathsf T K w\le C\frac{\mathcal T_d}
                 {1+\log_+^2(\mathcal T_d/(d\rho(h)))} .
$$
因 $z/(1+\log_+^2 z)$ 在正轴不减，纪录条件允许将 $\mathcal T_d$ 换成 $T$，再把 $d$ 放大成 $R$。故固定 $c_0$ 足够小后，(3) 的前提保证
$$
 T_h\ge c T,\qquad
 h\sum_{z\in D_*}(Ku)_z\le C T .                                    \tag{4}
$$
下文同时处理 $h=0$，这时不需要纪录条件，只用 $T_0\ge cT$。

## 选择读取面

记 $A_l=\sum_{z\in F_l}(Ku)_z$。在 $D_*$ 中 $(Ku)_z\le W$，因为去掉 $v,w$ 后得到仅有 $u$ 的磁化，源到该处有足够距离。于是 $A_l\le C R^2 W$。令
$$
 L=\begin{cases}
 R^2 W,&h=0,\\
 \min(R^2 W,T/(Rh)),&h>0 .
 \end{cases}
$$
由 (4)，$\sum_{F_l\subset D_*} A_l\le C R L$。取 $a=\lfloor r/4\rfloor$。在 $7r/4\le l\le9r/4$ 内对各项取平均，可选一个整数 $l$ 同时满足
$$
 A_l\le C L,\qquad \sum_{k=1}^{a}G(ke_1) A_{l-k}\le C B L.           \tag{5}
$$
确实两个非负量分别除以 $L,BL$ 后的和平均有界。

按[开路首击递推](../lee/phase/stop.md)，在场 $b$ 下从 $u$ 出发，终点只读 $v$，除以 $T_h$ 成概率。用 $z_\alpha,p^\alpha$ 记当前点与出发前的参数，$\tau$ 为首次到 $F_l$，$i=z_\tau$。边及场分别乘 $p_xp_y,p_x$，各次跳步只削弱出发点。记
$$
 U_f(p,z)=\sum_y K_p(z,y)p_y f_y,
$$
$K_p$ 表示在这些耦合及场下的横向核。对 $\alpha\le\tau$，$U_v(p^\alpha,z_\alpha)\le W$，因为去掉其它场后有到外端的磁化上界。在 $D_*$ 内用一次递推还给 $U_v(p,z)\le C p_z W$，因为所有相邻点也距外端大于 $\lfloor r/8\rfloor+1$。在 $z$ 读单位终点时立即停止的权至少为 $c p_z$，因单点耦合和场有固定上界。对到达 $z$ 的全部前段相加，得到
$$
 T_h\,\mathbb E V_z\le C W(Ku)_z \quad(z\in D_*),
$$
$V_z$ 计入重访。特别地令 $S=WL/T_h$，必经 $F_l$ 给 $1\le C S$。由 (5) 得
$$
 \mathbb E\sum_{\alpha<\tau:\,1\le k_\alpha\le a}G(k_\alpha e_1)
   \le C B S,\qquad k_\alpha=l-|z_\alpha|_\infty .
                                                                    \tag{6}
$$

## 只对不离带的开路作望远镜求和

固定首达点 $i$ 后，在含它的面上取从 $i$ 向两坐标各一侧延伸 $s$ 格的正方形 $D_i\subset F_l$。令 $K_p^\circ(i,y)$ 仅保留 $K_p(i,y)$ 开路展开中整路都在 $i+Q_a$ 的项。这里配分比仍在整个 $D$ 中计算，未把路外面的边切掉。

初值有
$$
 \sum_{y\in D_i}K_{\mathbf1}^\circ(i,y)
 \ge cY_s-C s^2(W+M(h))^2,                                         \tag{7}
$$
其中 $h=0$ 时 $M(h)$ 在此按零计。证明时把 $i+Q_a$ 外所有点的纵场增到无穷。由[单点删减的路权公式](deletion.md)，对每条给定开路，配分比随场增强不增，因而局限路的权也不增。访问外点的路在极限消失。事实上对一个访问过的外点 $x$，积分标记满足 $d_x<1$ 几乎处处。将所有外点同时增场 $t$ 后，配分比的分子至多是常数乘 $\exp(t\sum_{\rm 外}d_z)$，分母在所有外角接近零的正测度集合上有下界 $c_\epsilon\exp((1-\epsilon)t\,\#\{\text{外点}\})$，对固定标记选足够小的 $\epsilon$ 即可。所有项受原非负可和展开支配。

极限是局部盒内的正边界横向核。两点磁化至多 $W+M(h)$，由两场磁化次可加及到盒外的距离得到。总点积至少为全格零场点积，因为可先在更大自由盒钉住该局部盒外所有点，再用 Ginibre 和自由穷竭。平行截断核不超过横向核，见[横向核首击 (4)](../lee/phase/stop.md)。所以每项下界是 $(G(y-i)-(W+M(h))^2)/2$，对称性给 (7)。

现在沿原历史逐步降低出发点参数。若出发点不在局部盒内，局限路逐条只会增权，因其显式边因子不变，配分比随普通耦合及场的减小不降。若在盒内，损失只需计算访问出发点的路，直接用[单点删减 (3)](deletion.md)证明中的访问上界
$$
 C K_{p^\alpha}(y,z_\alpha)G(i-z_\alpha)
 \le C K_{p^\alpha}(y,z_\alpha)G(k_\alpha e_1).
$$
这里用全格轴向压缩，单点常数对有界非齐次场一致。因 $F_l$ 整层未动，(7) 和望远镜求和给
$$
 Y_s\le C s^2(W+M(h))^2+C U_{\mathbf1_{F_l}}(p^\tau,i)
  + C\sum_{\alpha<\tau:\,1\le k_\alpha\le a}
       G(k_\alpha e_1)U_{\mathbf1_{F_l}}(p^\alpha,z_\alpha).           \tag{8}
$$
选局部盒时可以依赖未来的 $i$，(8) 右边的计重和读取面已经与该选择无关。

由 (6) 在概率至少一半的事件上总计重不超过 $J=C B S$。在该事件对 (8) 积分。首达项把原后缀 $U_v$ 放大到 $W$ 后改以 $F_l$ 为终点，总贡献至多 $WA_l/T_h$。较早项只保留加上当步后累计权重仍不超过 $J$ 的前段，去掉其余事件限制。这只读已知历史。将后缀 $U_v$ 同样放大至 $W$，换到 $F_l$ 后每条完整路上被保留的权重之和至多 $J$，总贡献至多 $J W A_l/T_h$。具体可参看[终点改换](penetration.md)的求和。因此
$$
 Y_s\le C s^2(W+M(h))^2+C B S^2 .
$$
代入 $T_h\ge cT$ 和 $L$ 即得 (1)、(3)。由[滑动红外界](../infrared/scale.md) $Y_s\ge c s H$。选 $s$ 为足够小的固定常数乘 $\min(R,H/W^2)$ 再取整，吸收 $s^2 W^2$，得 (2)。若不足一则 $W^2\gtrsim H$，再用 $W^2\gtrsim T/R^2$ 及 $W\le1$ 即可。
