# 不同单点势下的两份真实角矩

**有限图推导，待复核。** 对 $N=3,4$，可以在[两图行列式](nested.md)的比较以前把两份球面振幅**分别**积分。两份振幅不必相等，也不要求先把它们按大小耦合。这里的势是物理振幅势，文末给出它与普通桥时钟在原点的关系。

## 两种有序的改动

每点有相同的预定总平方半径 $r_i$，允许各点不同。把真实自旋分为两个块 $A,B$，第一块二维，第二块一维或二维。写 $z_i=s_i^1+\mathrm i s_i^2,\ a_i=|z_i|^2$，$s_i$ 已含实际半径。取两份零场分布 $p,q$，在独立均匀球面先验上分别乘以
$$
       \prod_i l_i(a_i)
        \exp\sum_{i<j}
             \left[J_{A,ij} s_i^A\cdot s_j^A+
                  J_{B,ij} s_i^B\cdot s_j^B\right].
$$
各分布单独归一。要求铁磁耦合及非负有界单点权满足
$$
    J_A^p\ge J_A^q,\qquad J_B^p\le J_B^q,\qquad
       l_i^p(x)l_i^q(y)\ge l_i^p(y)l_i^q(x)
                    \quad(0\le y\le x\le r_i).
$$
只要求两个配分都非零。例如加 $-u\cdot a$ 时用 $u^p\le u^q$，可以事先给两图加任意相同的单点振幅权。

对非负窗 $w,F$ 和任意实表 $h$，写
$$
   G_p(i,j)=\langle z_i\bar z_j\rangle_p,\qquad
   P_i^p=G_p(i,F),\qquad
   H_p(i,j)=\langle z_i z_j\bar z_w\bar z_F\rangle_p ,
$$
$q$ 同理。则
$$
   \boxed{\begin{aligned}
        &\left(\sum_i h_i[G_q(w,i)P_i^p-G_p(w,i)P_i^q]\right)^2\\
        &\quad\le [G_p(w,F)-G_q(w,F)]
                  \sum_{ij}h_i h_j[G_q(i,j)H_p(i,j)-G_p(i,j)H_q(i,j)] .
   \end{aligned}}                                                    \tag{1}
$$
右边两个因子各自非负。尤其对同一份图用 $q=p$ 不会引入两份随机振幅取值间的差。此处保留了第二因子中的负项。若只需粗上界，$h\ge0$ 时可在第一项里先按 $a$ 作条件，使用平面角图的两种配对上界。这样所得是**同一份**振幅下的两枚角二点的乘积平均。

## 交换振幅

沿用[普通二点与一访核](../reconnect/product.md#有限图上的结论)的两副本分解。先取 $w,F$ 为真点。用两份先验条件于每点 $\{a_i^p,a_i^q\}$ 的无序对，此处上下标只用来区分所处的副本。写两份 $A$ 块的长度为 $u_i+\epsilon_i v_i,\ u_i-\epsilon_i v_i$，其中 $u_i\ge v_i\ge0$ 确定，$\epsilon_i$ 是独立等概正负号。相等时可另加一个无用的符号。两份先验的处理不带单点权。两份 $l_i$ 的乘积是 $\epsilon_i$ 的仿射函数，两个系数都非负。

把两份平面角写成 $\alpha-\delta,\alpha+\delta$，独立均匀的 $\alpha,\delta$ 仍产生积 Haar 先验。置 $K_{ij}^p=J_{A,ij}^p\sqrt{a_i^p a_j^p}$，$q$ 同理，$J_\pm=J_{A,ij}^p\pm J_{A,ij}^q$。则
$$
 K_{ij}^p\pm K_{ij}^q
   =J_\pm(u_i u_j+\epsilon_i\epsilon_j v_i v_j)
       +J_\mp(\epsilon_i v_i u_j+\epsilon_j v_j u_i).
$$
所以
$$
   (K_{ij}^p+K_{ij}^q)\cos\nabla_{ij}\alpha\cos\nabla_{ij}\delta+
   (K_{ij}^p-K_{ij}^q)\sin\nabla_{ij}\alpha\sin\nabla_{ij}\delta
$$
的两项系数都是符号的非负系数多项式。指数展开逐项是一个实函数的张量平方乘符号单项式，系数非负。

对 $B$ 块反过来先写 $q$ 副本，使两份长度仍为 $u'_i+\epsilon_i v'_i,\ u'_i-\epsilon_i v'_i$。总平方半径在两份之间相同，所以 $v'_i\ge0$。二维时正好用上一段的展开，积分后是符号的非负系数级数。一维时设两实坐标为 $x_i,y_i$，独立均匀取向，置 $U_i=x_i+y_i,\ V_i=x_i-y_i$，则
$$
     (U_i,V_i)\ \text{等概为}\
       \pm2(u'_i,\epsilon_i v'_i),\quad
       \pm2(\epsilon_i v'_i,u'_i).
$$
这给所有单点矩非负系数。边上
$$
      J_{B,ij}^q x_i x_j+J_{B,ij}^p y_i y_j
       =\tfrac14(J_{B,ij}^q+J_{B,ij}^p)(U_iU_j+V_iV_j)
        +\tfrac14(J_{B,ij}^q-J_{B,ij}^p)(U_iV_j+V_iU_j),
$$
同样适用。

对两个真端标签各加一枚独立叶角，在各自副本以同一单边函数连接到它的原顶点。取 $M>\max_i\sqrt{r_i}$，选边强度使其一荷相关为 $\sqrt{a_i}/M$，这是长度的递增函数。角条件分布的两份单边归一常数之积只依赖无序对。叶边的两副本耦合之和为非负常数，之差为 $\epsilon_i$ 乘非负常数，故仍有前述张量展开。若真端重合，两个叶角也互异。

现在对符号、角度、无序对作平均，最后除以两份配分。符号单项式的平均只会是零或一。因此在给定无序对时，$\mathbb E[C(\alpha)D(\delta)]$ 给出实半正定型。有限图上各处边指数均有界，叶边也是如此，绝对收敛没有问题。在[正弦行列式 (1)](nested.md#一项带着二点差的行列式估计)的两个正弦中使用叶端，并将 $h_i$ 换成 $h_i\sqrt{a_i^pa_i^q}$。这些系数在给定无序对时固定，故半正定型可连无序对一起平均。积化和差，积分每份的两个叶角并消去公共的 $M$ 次幂，即得 (1)。对非负窗按开根式求和，用 Cauchy 得证。

## 在球面对称点的一阶式

取 $J_A=J_B$、无其它单点权的图，省略图标。给一份非负表 $v$，记 $T(v)$ 为指定普通桥表的总实际时间乘 $v$。取任一平面磁单项式 $C$，即同数目的 $z$ 和 $\bar z$ 外腿的乘积，允许同点。以 $\Pi_C$ 表对两类腿的所有双射求和的[普通桥测度](../traceaxis/active.md#普通链的绝对时间)。则对任意 $N\ge3$，
$$
   -\frac{d}{dt}\bigg|_{t=0}\langle C\rangle_{\exp(-t v\cdot a)}
       =\frac{N-2}{N}\int T(v)\,d\Pi_C .                            \tag{2}
$$
确实给点 $x$ 附加 $z_x\bar z_x$ 两腿。若它们互接，则在读完 $C$ 的桥以后，质量为 $(2/N)(r_x-T_x)$。若各自接到原来的外腿，在原桥的一次停留内切开，正好产生 $T_x$。对全部配对，两种情形给出
$$
       \langle a_x C\rangle
         =\int \left[\tfrac2N(r_x-T_x)+T_x\right]d\Pi_C .
$$
用 $\langle a_x\rangle=2r_x/N$ 即得 (2)。这一式也适用于只有普通窗的非负混合。

仍令 $N=3,4$。记
$$
 \begin{aligned}
       B_v(f,g)&=\int T(v)\,d\mu_{fg},\\
       J_v(i,j)&=\int T(v)\,d\Pi_{z_i z_j\bar z_w\bar z_F}.
 \end{aligned}
$$
在 (1) 取初图不变、第二图的权为 $\exp(-t v\cdot a)$，除以 $t^2((N-2)/N)^2$ 后送 $t\downarrow0$。得到
$$
   \boxed{\begin{aligned}
       &\left(\sum_i h_i
                [G(w,i)B_v(i,F)-B_v(w,i)P_i]\right)^2\\
       &\qquad\le B_v(w,F)\sum_{ij} h_i h_j
                   [G(i,j)J_v(i,j)-B_v(i,j)H(i,j)] .
   \end{aligned}}                                                   \tag{3}
$$
$J_v(i,j)$ 保留两条指定桥对同一份半径的实际扣量。式 (3) 中的矩可在一张任意有限半径图上直接使用，没有分母。若改用[真实删圈](../twoplane/cut.md#一段的精确余图实验)，这比较的是出发时各项平均的导数。不能就此用在已有非零势的平均行上。

## 同一半图以前的代价

由 (1) 比较的是含势的**物理**二点。与[指定路径的时钟](../twoplane/tilt.md#负二次势和两条路)比较时有一个明确的归一化代价。初图仍取球面对称，$N\ge3$。置
$$
           \psi_r(v)=\log\left\langle
                    e^{-v\cdot(a-2r/N)}\right\rangle_r .
$$
取两块各一实色的真实标记臂 $\alpha,\beta$，普通路径格步和实际时间为共同变量，按无势测度或在原图加物理势 $-v\cdot a$ 后的测度读。给定路径，令 $r'=r-T^\alpha-T^\beta$。由[物理势下的两条路](../twoplane/tilt.md#同时给第一块加势)，两测度之比为
$$
    \exp\left\{
       -v\cdot T^\alpha
        +\tfrac2N v\cdot(T^\alpha+T^\beta)+
                 \psi_{r'}(v)-\psi_r(v)\right\}.                    \tag{4}
$$
当 $v\cdot T^\alpha=0$ 时，这至少是 $e^{-\psi_r(v)}$，因为 $v\ge0$ 且 Jensen 给 $\psi_{r'}(v)\ge0$。单臂直接略去 $\beta$。所以真实首越下界可带此代价使用，尚未证明对多层势这份代价或两份压强之差足够小。(2) 的常系数只在球面对称点成立，不能在 (4) 中把物理势改写成同一常系数的路径势。
