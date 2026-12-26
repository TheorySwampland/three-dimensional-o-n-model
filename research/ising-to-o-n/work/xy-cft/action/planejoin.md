# 一张光面的剖面经过平移后只需另留一张楔

**研究推导，待复核。** 用[外楔交的光面代数](moment.md)，记 $T(a)=e^{iaP_u}$，用 $\tau_a$ 表其共轭。$a>0$。对任意实凸函数 $f$，假设 $|f(y)|\le C(1+y^2)$，令
$$
               f_a(y)=\inf_z \{f(z)+(z-y)^2/a\}.
$$
则对**每一条**仿射下界 $l\le f$ 有
$$
 \boxed{\qquad
                  \tau_a(\mathcal A_f)
                   =\mathcal A_{f_a}\cap\tau_a(\mathcal A_l).
          \qquad}                                                   \tag{1}
$$
已经知道的包含见[光面平移 (1)](cost.md#一个二次代价)。本页反向使用真磁代数的实时间谱锥。特别地，若 $f(y)=\lambda y^2$，$\lambda>0$，则
$$
      \tau_a(\mathcal A_{\lambda y^2})
       =\mathcal A_{\lambda y^2/(1+a\lambda)}
                         \cap \tau_a(\mathcal A_0).                 \tag{2}
$$
这里讨论的是代数的交，不能直接将右侧换成两份实空间的交。

## 反楔的两段

固定两条仿射线 $l,l'$，不要求平行。若 $l'(y)=c+b y$，则 $l'_a=l'-ab^2/4$。首先证明
$$
       \mathcal A_{l'_a}\cap\tau_a(\mathcal A_l)
                             \subset\tau_a(\mathcal A_{l'}).          \tag{3}
$$
将各楔换到反楔。用 $W_l'$ 表反楔，用 $T(a)$ 在区域上表示 $u$ 方向平移。所要证明的是
$$
     M(T(a)W_{l'}')\ \subset\
                   M(W_{l'_a}')\vee M(T(a)W_l').
$$
这足以给出 (3)，因为[几何模共轭](pair.md#有序词的实闭包)给出楔对偶。

作保持 $u$ 的 Poincaré 换元
$$
      \widetilde y=y+bu/2,\qquad
      \widetilde v=v+c+b y+b^2(u-a)/4.
$$
被包含的反楔变为 $u<a,\ \widetilde v>0$。右侧第一张反楔变为 $u<0,\ \widetilde v>0$。第二张仍有 $u<a$，并给 $\widetilde v$ 一个关于 $u,\widetilde y$ 的仿射下界。

取目标反楔内点 $(u_*,\widetilde v_*,\widetilde y_*)$。取
$$
 u_-<\min(u_*,0),\qquad u_*<u_+<a,\qquad
                       0<v_-<\widetilde v_* .
$$
固定 $\widetilde y=\widetilde y_*$，从 $(u_-,v_-)$ 连到 $(u_+,v_+)$，其中 $v_+>\widetilde v_*$ 可任意增大。取 $v_+$ 足够大，整条闭线段都在右侧两开楔的并中。确实 $u<0$ 的点已在第一张中，而 $u\ge0$ 时线段的 $\widetilde v$ 可一致超过第二张在这段 $u$ 上的下界。这是一条严格类时直线段，目标点在其两端点之间的开双锥内。

## 从线段恢复目标点

取与右侧两代数都交换的有界算子 $Z$。由 Lorentz 变换把上述线段变成一根竖直时段，取空间原点和时间中心都为零，半长 $h$。可让 $X$ 遍历原点足够小双锥的全部有界磁算子。其在上述两楔内部的所有平移像都同 $Z$ 交换。因此
$$
                    [\alpha_{t,x}(X),Z]=0
$$
在该闭时段的开邻域成立。由[局部波方程](wave.md#回到时间零面)，交换在 $|t|+|x|<h$ 上成立。具体地，对固定目标时间 $t$，先取以 $t$ 为中心、半长稍小于 $h-|t|$ 的竖直时段。额外空间坐标的波方程延拓给同半径的零数据球，限制回原空间即可。这里变换后的平移仍有正谱锥，$Z$ 不必是局部算子。

于是 $Z$ 与目标点附近一份小双锥的磁代数交换。取全部目标点，由[磁代数的开覆盖生成](../equality/orthant.md#一般坐标矩形及其乘积)和双交换子定理得反楔包含，证明 (3)。

## 合并

对任意 $l'\le f$ 仿射，有 $l'_a\le f_a$。因此 (1) 右侧由 (3) 落在每个 $\tau_a(\mathcal A_{l'})$ 中，即落在 (1) 左侧。反向是[下确界变换的外楔计算](cost.md#一个二次代价)及 $l\le f$。特别在 $0<a<d$ 时，
$$
         \tau_a(\mathcal N_{d-a})
                    =\mathcal N_d\cap \tau_a(\mathcal A_0),
           \qquad \mathcal N_d=\mathcal A_{y^2/d}.
$$
等式没有将任一交代数识别为内部磁词的代数，也没有断言 $\mathcal N_d$ 的模群保持最后一张被平移的楔。
