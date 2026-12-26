# 只用全列磁极限的强场压强与最优窗界

**条件定理，研究推导待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$，假设[非零全格距磁极限 W](../normalization.md)。以下从[齐次磁化尺度](../surplus/selection.md)出发，移去[强场压强](../screen/tail.md)中的柱曲率假设，并给出任意场强下最优的积分上盖。证明只对同向磁化用增边单调性。不同方向之间靠一端尚未加场时的单向响应。

取 $n=3$ 的磁场或 $n=2$ 的单平面磁迹，记作 $\Phi_n$，按[点单位](../integrated.md)取实两分量。写 $\rho_n=n/(n-\Delta)$。对每个 $n$ 都有一个仅依赖归一化场律的 $0<c_n<\infty$，使得
$$
 \boxed{\begin{aligned}
    \log E e^{\Phi_n(f)}
            &\le c_n\int_{\mathbb R^n}|f|^{\rho_n},\\
    \lim_{t\to\infty}t^{-\rho_n}\log E e^{t\Phi_n(f)}
            &= c_n\int_{\mathbb R^n}|f|^{\rho_n}
                \qquad(f\in L^{\rho_n}(\mathbb R^n;\mathbb R^2)).
 \end{aligned}}                                                     \tag{1}
$$
第一行不能减小常数。第二行对固定有限张不同仿射平面的磁迹同时成立，右边为逐面之和。不主张此时第一行也以相同常数相加。

## 正场与一个方块

先取有界紧支矩形阶梯窗。正向单分量的场记作 $\Phi(f)$，置 $P(f)=\log E e^{\Phi(f)}$。磁迹由[单层极限](../normalization.md)及空间旋转得到。各有限表可一起用体积平滑，在二点均方及全部固定阶矩中逼近，因为 $2\Delta<n$。复 Wick 界给固定参数的指数矩和它的各固定阶导数收敛。因此同向源的 Ginibre 单调性、混合二阶导数非负及全同向压强对任意方向的上盖均可使用。前两项也适用于两处磁迹或体磁场与磁迹的混合。

以 $Q$ 表单位方块。原格步数 $L$ 取趋于无穷的整数，$a_L=\sqrt{G_\infty(0,Le_1)}$。对于固定 $t\ge1$，取 $s=\lfloor L t^{-1/(n-\Delta)}\rfloor$。在 $LQ$ 上用 $t/(L^n a_L)$ 的纵场，其与 $1/(s^n a_s)$ 的比趋于一，由点单位的正规变化。体情形用[齐次场估计](../surplus/selection.md#固定半径的单位)与磁化单调性，面情形用[面场 (2)](../column/plane.md#面场与矩)。二者均给逐点磁化至多 $C a_s$，常数与 $t$ 无关，格距起点可依赖 $t$。体情形多一个固定倍数时，可由[正场次可加](../../lee/response.md#正场与分离源)吸收。沿场强积分再送 $L\to\infty$，
$$
                      P(t\mathbf1_Q)\le C t^{\rho_n}.
$$
$t\le1$ 且非负时用二阶界。故[常向方块的超加性](../screen/tail.md#常向方块)给
$$
 c_n=\sup_{u>0}\frac{P(u\mathbf1_Q)}{u^{\rho_n}}
   =\lim_{R\to\infty}R^{-n} P(\mathbf1_{RQ})\in(0,\infty).
$$
这里用的是极限磁场的伸缩等式。对 $u>0$，
$$
   R^{-n}\partial_u P(u\mathbf1_{RQ})
                 \longrightarrow \rho_n c_n u^{\rho_n-1}.          \tag{2}
$$
这是关于 $u$ 的凸函数收敛于可微函数的直接推论。

## 同向源的精确上盖

写 $m(f;g)=\partial_v P(f+vg)|_{v=0}$。设 $0\le f\le u$，$g\ge0$。把 $f,g$ 同时平移 $z$，使两者都落在 $RQ$ 内，得
$$
          m(f;g)\le m(u\mathbf1_{RQ};g(\cdot-z)).
$$
对 $RQ$ 内去掉一圈固定边宽的全部 $z$ 积分，右侧至多 $(\int g)\partial_u P(u\mathbf1_{RQ})$。这是因为读数关于第二变量线性且对非负窗为非负，平移平均后的窗由 $\mathbf1_{RQ}\int g$ 上盖。由 (2)，
$$
                 m(f;g)\le \rho_n c_n u^{\rho_n-1}\int g .
$$
沿 $u\mapsto f\wedge u$ 积分，得到第一行上界。不同内部方向直接取模上盖。对常向非负阶梯窗，分成互不相交的立方块，用同向源超加性和各方块的极限给出第二行的下界。长方块可以先由立方块从内逼近。

对任意 $L^{\rho_n}$ 窗，第一行在阶梯窗上给单位球内一致的指数矩，特别给 $L^{\rho_n}\to L^2(\Pr)$ 的连续线性延拓。再用加倍指数矩得第一行。第二行的延拓只需[两向 Hölder](../screen/tail.md#撤去块间隙)。故在以下论证中单个正向读数已经允许一般非负窗。

## 转动各方块

同一空间中 $f,g\ge0$、支撑不交，且 $\rho=\rho_n$。由第一行和凸性，对任意 $\epsilon>0$ 有
$$
 0\le\limsup_{t\to\infty}t^{1-\rho}m(tf;g)
 \le \limsup_{t\to\infty}
     \frac{P(tf+\epsilon t g)-P(tf)}{\epsilon t^\rho}
 \le c_n\epsilon^{\rho-1}\int g^\rho .
$$
送 $\epsilon\downarrow0$ 得 $m(tf;g)=o(t^{\rho-1})$。取固定个不交方块上的非负窗 $f_i$。在原格以 $u_i$ 表已经乘上 $t$ 的源，对每一对有
$$
   u_i^{\mathsf T} K_{\sum u_k} u_j
             \le u_i^{\mathsf T} K_{u_i} u_j
             = m_{\rm lat}(u_i;u_j).
                                                                    \tag{3}
$$
这里 $K$ 是横向核，使用[横核随正场下降](../../lee/response.md#正场与分离源)和全体同向转动给出的 Ward 式。由[各块转角的二次型上界](../screen/tail.md#转动分离方块)，送原格距趋零，转动损失至多为 $2\pi^2\sum_{i<j}t\,m(tf_i;f_j)$。在同一空间也可先把各窗光滑化再用原格式，取极限后全为磁场的压强和一阶导数。所以上述损失为 $o(t^\rho)$。这证明 (1) 在单一空间的全部结论。

## 不同平面

取两张不同仿射平面上的有界非负方块窗 $f,g$，支撑相距严格正。将方块再切小，可设两支撑严格分居某平面的两侧。下面证明
$$
         m(tf;g)\lesssim_{f,g} t^{\rho_2\Delta/3}
                     =o(t^{\rho_2-1}) .                            \tag{4}
$$
若需分块，可用[磁化对源次可加](../../lee/response.md#正场与分离源)，或对不相交闭方块直接以凸集分离。

取支撑间的严格分隔法向 $v$，从 $f$ 指向 $g$，微调到不与 $g$ 所在面平行。将 $g$ 往 $-v$ 平移小距离 $b\in(0,b_0)$，单向磁化只会上升。具体地，对 $g$ 支撑上的一枚点及它的平移点，以两点中垂面反射，$f$ 全在近侧。原格轴向反射中，若纵场全在近侧，则两点第一分量之差在该场下的均值非负，减数取远侧。可取过半格的面。令两侧对应角为 $\alpha-\delta,\alpha+\delta$。折叠后，成对边给 $2\beta\cos\nabla\alpha\cos\nabla\delta$，跨面键给 $\beta\cos2\delta$，近侧场给 $u(\cos\alpha\cos\delta+\sin\alpha\sin\delta)$，读数差给 $2\sin\alpha\sin\delta$。展开成对键及场的指数，各角再用正弦、余弦展开边差。两种角在每点的奇次由对称性消掉，余下积分均非负。取反射对称盒自由穷竭即得。一般 $v$ 可在极限场先旋转，源窗及测试窗先以有正留白的体窗逼近。对体窗逐点比较，格上可将位移取最邻近的奇数步，先在相同正留白下送格距，再用二点均方收回平面磁迹。此证明不要求原格有任意方向的反射。

在 $b\in(0,b_0)$ 平均，得到固定的有界紧支三维体窗 $G$，且 $m(tf;g)\le m(tf;G)$。用凸性、Cauchy 和已证的体窗及面窗上界，对 $v_0=t^{\rho_2/\rho_3}$ 有
$$
   v_0 m(tf;G)
       \le P(tf+v_0 G)-P(tf)
       \le \tfrac12 P(2tf)+\tfrac12 P(2v_0G)
       \lesssim t^{\rho_2}.
$$
因 $1-1/\rho_3=\Delta/3$，得 (4)。对不同平面上的方块也可以用 (3)，并由混合二阶纵向导数不超过横向核，逐对积分可得同向联合压强超出各面之和至多为各对单向响应之和。具体地，向已有源 $u$ 加入 $v$ 时，
$$
        0\le P(u+v)-P(u)-P(v)
              \le m(u;v)
$$
由磁化对源次可加沿 $v$ 积分即得。故不同面的同向增压及转动损失都是 $o(t^{\rho_2})$。先缩去交线附近的小带，最后由各面分别的 (1) 第一行及有限次 Hölder 恢复即可。

以上没有用到正场的指数质量或硬边界。压强常数 $c_n$ 由连续场的方块给出，尚未据此交换全格齐次正场的热力学极限与零场的格距极限。
