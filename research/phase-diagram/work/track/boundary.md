# 固定被动键时的完整发散与有序阈值

**研究证明候选，待复核。** 三维三、四分量，取[活动切面](cut.md)的实际球面模型，$\gamma\ge\kappa>0,\ u\ge0$，被动场为零。定义
$$
     A(\kappa,u)=\inf\{\gamma\ge\kappa:
                              \mathcal M(\gamma,\kappa,u,0)>0\}.
$$
$S$ 始终为一根活动轴的偶周期磁化率上确界。则
$$
   \boxed{\begin{aligned}
       S=\infty &\quad\Longleftrightarrow\quad \gamma\ge A(\kappa,u),\\
       \mathcal M(\gamma,\kappa,u,0)>0
                 &\quad\Longleftrightarrow\quad
       \gamma>A(\kappa,u)\ \ \text{或}\
       [\gamma=\kappa,\ \mathcal M(\kappa,\kappa,u,0)>0] .
   \end{aligned}}                                                     \tag{1}
$$
边界 $A$ 有限且联合连续，随 $\kappa$ 非降，随 $u$ 非增。下面还给出直接的扰动版本。第二行保留所研究区域的左端点，特别当 $\kappa$ 自身在原有序区时不能把 $\gamma=\kappa$ 删掉。

## 任意基点的三种增强

在以上范围内
$$
 \boxed{\begin{aligned}
       (\gamma,\kappa,u,0)\in\mathcal D_P
   &\Longleftrightarrow\quad
       \mathcal M(\gamma+s,\kappa,u,0)>0\quad\forall s>0\\
   &\Longleftrightarrow\quad
       \mathcal M(\gamma,\kappa,u+s,0)>0\quad\forall s>0\\
   &\Longleftrightarrow\quad
       \mathcal M(\gamma,\kappa-s,u,0)>0\quad\forall 0<s<\kappa .
 \end{aligned}}                                                       \tag{2}
$$
若 $S$ 有限，[可和邻域](cut.md#允许所有小的实改动和逐点复场)给三种增强中所有充分小者仍无序，且有[任意外界的指数收敛](all.md)。其它方向之间的传递用[真活动响应 (1)–(3)](../stream/cone.md)。其中单点势路线的起点可为这里的 $u$，在同一微分比较里把两端同时加上常数 $u$ 即可。故只须证明从发散到任意活动增强。

反设发散而对某个 $s_*>0$ 有 $\mathcal M(\gamma+s_*,\kappa,u,0)=0$。取 $J=\gamma+s_*/2$，由同一比较得某 $u_*>u$，
$$
      \mathcal M(J,\kappa,u_*,0)=0,\qquad
                         J>\kappa>0.                                \tag{3}
$$
在 $u<v<u_*$ 取实际图 $(J,\kappa,v,0)$。两块半径表随 $v,J$ 向活动端增加，定表活动角二点亦不减。在周期上与原发散参数比较，故每点 $v$ 自身发散且无序。下文详细列出[单点区间反证](interval.md)更换入口所需的推理。

### 发散下界和选参

由[全列切面 (3)](cut.md#两种选择)和[一次检验](all.md)，每个周期局部极限满足活动轴 $c/r^2$ 下界。由[严格易面分类及 (1)](phase.md)有周期唯一极限和 $C l^2$ 的盒和上盖。也可只沿发散子列取极限，以上证明所需的好参数处即可。活动零场时空间反射、轴向平均及[一般标量转角 (2)](../neutrality/rotation.md#结论)给
$$
           c(1+|x|)^{-2}\le G_v(x)=E P_0\cdot P_x
                                     \le C(1+|x|)^{-1},
$$
以及[原位置比较](../enhancement/interior.md#空间位置)。有限小距离的正底也由条件角短路和有界单点密度给出。固定多个磁腿的下界按[活动正关联](../enhancement/budget.md#固定位置积分)相乘。因而对响应除以原读数作积分时，只需取内闭段上稍低的一个 $v$ 作端值，无须回到各向同性模型。

对 $v$ 的内闭段，按 (3) 留出右余量，再换成小活动增键。由[正场模 (1)](../stream/modulus.md#结论)得到活动场 $t$ 下均值 $O(t^{1/6})$，四分量可用 $O(t^{1/5})$。这已够[自由截断](../enhancement/interior.md#从真角到有限自由角图)及[真小场表序](../passage/field.md#有限周期上的截断)。其余表微分均为
$$
                   \partial_v\lambda_v f
                         =\sum_i\operatorname{Cov}_{\lambda_v}(f,a_i)
$$
在同一张实际图上取值，条件角作用始终不动。由[零场单点区间](site.md)取得两极端差、固定中性读数的体积响应和全部正矩。负矩用[下降事件](reserve.md)从本段自己的下界出发，不需要原始基点 $u$ 的条件角图等于某张自由极限。

### 分量数及余下的模型依赖

四分量只要把[单点势区间](site.md)和[硬端](interval.md)的被动键 $\beta$ 换成 $\kappa$ 即可，原来读各向同性 $\beta$ 的地方已经在上段替换。三分量说明如下。

* 被动半径先验改成 $\operatorname{Beta}(1,1/2)$ 的活动平方律。固定邻域上的密度费用允许右端奇性。单点势在双份表以 $v(a_i+a'_i)$ 给公共因子，不改[三分量的局部树替换](../loading/triple.md#一个任意中性读数)。正矩、普通及二荷端点和历史用[单互补符号](../loading/moment.md)与[全相对幂](../loading/ratio.md)所列的实号改动。负矩在 $a_i=0$ 一端只需先验密度有界，靠近一的积分按该两页处理。条件场、真表转移及高荷的活动角图和 (3) 相同。
* [单点硬端改点数 (2)](interval.md#改点数的单点版本)不读被动角的维数。其[正交改钉轴](../passage/angle.md#三四分量下改变被钉的轴)在 $(Y,Z)$ 中多一项 $v b_i\cos(2\theta_i)/2$，$b_i=Y_i^2+Z_i^2$，余块中 $X_i^2=1-b_i$ 是确定项，不改变条件于表的两块比较。被动指数隙是 $\log(J/\kappa)>0$。真表下端势的导数仍是有场、无场的 $\sum E a_i$ 之差，与四分量一致。
* [整面和物理网](interval.md#真实改图与体积倒数)只改成相同的正光滑单点密度，三分量的余轴、正交分块和[实号副本](../enhancement/duet.md)按[两温带的同一端点证明](plane.md#三项熵输入及两端共形)处理。由此 R、S 和 L 在同一好参数成立，给完整轨道两端共形。

按可数交选同一好参数，用[固定词的预测与峰值反证](plane.md#取峰值列矛盾)，排除 (3)。这证得 (2)。全程没有以发散参数本身的单点导数有界作输入。

## 阈值图

有序集合在活动键方向非降。这来自两块表的格条件、角正关联和正场割线。它非空，因为取 $\gamma$ 足够大，可先在各向同性 $\gamma$ 用低温有序，再降被动键及加 $u$。于是 $A$ 有限，(2) 给出 (1) 第一行。在严格易面处由[连续性](phase.md)得相对开，故 $A>\kappa$ 时端点不可能已经有序，得第二行。

$A$ 的上半连续性用任意 $\gamma>A$ 的严格易面有序。下半连续性用 $\mathcal D_P$ 相对闭及 (1) 第一行。两个单调方向仍由真实表和角给出。因此在 $A>\kappa$ 的边界点，活动磁化为零、平移不变态唯一、周期行和沿全列趋无穷。若 $A=\kappa$，端点处磁化是否正仍看该处本身。特别
$$
                \mathcal D_N=\{\kappa:A(\kappa,0)=\kappa\}.
$$
活动增强的严格性沿着 $\kappa$ 固定的射线使用。沿对角线移动时 $\kappa$ 也增加，(1) 没有推出 $A(\kappa,0)-\kappa$ 不增，更没有推出接触后的各向同性磁化立即为正。
