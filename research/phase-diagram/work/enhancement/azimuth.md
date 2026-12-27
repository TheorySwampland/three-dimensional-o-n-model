# 在二荷纪录上把下界传到全部朝向及每个三点

研究推导，待复核。取[真实两平面无序带](interior.md#结论)，记号同[真实二荷历史](history.md#结论)。实际上本页只用那里列出的原格输入，故也适用于[原单元二荷纪录](../../../ising-to-o-n/work/non-gaussianity/twoplane/regular.md#结论)的全部固定有限分量。在二进 $R$ 及固定 $3/2<\rho<3$ 上要求
$$
                  b_j\le C_0 (R/j)^\rho b_R \qquad (1\le j\le R).
                                                                    \tag{B}
$$
在两平面无序带中，[普通增长 (H)](history.md#真实两平面内普通增长历史同时控制二荷)已足够。

## 结论

给定 $0<c<C<\infty$。若三点 $x,y,z$ 各距离在 $[cR,CR]$，则
$$
       \boxed{\qquad
        H_{yz}(x)\asymp g_R b_R,\qquad
        K(x-y)\asymp b_R^2 ,
                \qquad}                                            \tag{1}
$$
其中 $H_{yz}(x)=E[P_x^2\bar P_y\bar P_z]$。二点式不需要给定第三点。常数只读上述参数和模型。这是[指定双端 (3)–(4)](../../../ising-to-o-n/work/non-gaussianity/onset/pin.md#有向核在外部移动终点)对本模型的用法；下文把沿折线逐步传递改为在分离处用解析性。这里给出的不同朝向可比性没有主张二荷的严格空间旋转律。

## 一枚普通端可在任一分离开盒平均

由[二荷纪录的推论 (4)](history.md#适用于两块不等强的格点输入)，$G(v)\asymp g_R\asymp u_R$ 在这些距离上成立，且 $K,H$ 的上界成立。$H$ 的上盖只要求两普通端各自距二荷在这个范围，不要求它们彼此分离。在一座固定倍数厚壳的均匀概率 $U$ 上有 $H_{UU}(x)\gtrsim b_R g_R$，故对每个固定 $y$ 在给出的距离范围，
$$
       H_{yU}(x)\ge \tfrac12 H_{UU}(x)G(x,y)/G(x,U)
                                         \gtrsim g_R b_R.           \tag{2}
$$
这是[一访矩阵的弱腿式](../../../ising-to-o-n/work/non-gaussianity/reconnect/product.md#任意两尺度的二荷下界)，只用非负的两个端权。用 $H$ 上界可去掉壳内与 $y$ 距离小于 $\delta R$ 的小部分，$\delta$ 充分小固定。于是固定 $x,y$ 后，对 $w$ 平均的 $H_{yw}(x)/(g_R b_R)$ 在某个分离紧集上有正下界。

另一方面，在三点分离的任一紧集上，
$$
                    H_{yw}(x)/(g_R b_R)
$$
沿任一序列有进一步子列，在按 $1/R$ 缩放的位置变量中局部一致趋于非负实解析函数。说明其相对归一。用[分离解析图](../../../ising-to-o-n/work/ward/flux/chart.md#整组平移的解析延拓)的证明，任一反射方向中把一组点整体平移到小复盘，对应乘子为正转移的收缩。每侧反射范数的平方是该侧各原中心和其镜像的荷矩。所有不同中心仍互距固定倍的 $R$，按[分离普通及二荷 (1)](../../../ising-to-o-n/work/non-gaussianity/twoplane/envelope.md#分离多点)，一枚普通中心及其镜像合付 $C g_R$，一枚二荷中心及其镜像合付 $C b_R^2$，由 (B) 及固定倍率比较。由此每个复盘的界都是 $C g_R b_R$。分开投影和处理重合投影的格点多项式插值步骤在这一共同单位原样使用即可。特别允许 $x/R,y/R$ 也沿子列移动，只需两者极限位置不同。

令 $E$ 是任一边长为固定正比例 $R$ 的立方盒，与 $x,y$ 都隔开至少一固定正比例的距离且离它们至多固定倍 $R$。则
$$
            \operatorname{Av}_{w\in E} H_{yw}(x)\gtrsim g_R b_R .  \tag{3}
$$
否则平移至 $x=0$，在反例列上取 $y/R$ 及盒心收敛，并取上述局部一致收敛。由 (2) 去掉小部分后的正底，极限函数对 $w$ 不恒为零。但反例将迫使它在一座非空开盒上恒零；穿去两点的三维空间连通，与实解析性矛盾。整个论证中，外端在 $R$ 的小固定倍数上仍读同一 $g_R,b_R$ 单位。

## 有向反平均值两次

取真实的平衡背景 $+x,-y$，
$$
                    A(v,w)=E[P_xP_v\bar P_y\bar P_w]/G(x,y).
$$
要给 $A(x,z)$ 下界。在 $z$ 旁取一座边长 $\alpha R$、距 $z$ 介于 $\alpha R$ 与 $5\alpha R$ 的立方盒 $E$。对足够小的固定 $\alpha$，其与 $x,y$ 仍有固定比例间隙。对 $v\in E$，有
$$
           A(v,z)\ge\left(\sqrt{G(v,z)}
                  -\sqrt{G(x,z)G(v,y)/G(x,y)}\right)^2
                           \gtrsim g_R .
$$
这里用[四标签三角 (1)](../../../ising-to-o-n/work/large-charge/labelexchange.md#三角不等式)。第二个根内量至多 $C g_R$，常数不读小的 $\alpha$；第一项根内量至少为 $c' g_R/\alpha$，由一范数下界及[轴向预测](mirror.md#放大固定倍数)。又对 $v\in E$ 有 $|E|^{-1}\sum_{w\in E}A(v,w)\lesssim_\alpha g_R$，用普通两对上界及盒和。由[有向反平均值的约分式 (3)](../../../ising-to-o-n/work/non-gaussianity/onset/fuse.md#两个方向)和 (3)，
$$
                  A(x,z)\gtrsim\operatorname{Av}_{v\in E} A(x,v)
                                     \gtrsim b_R .
$$
给出 (1) 的三点下界。

最后取一座固定比例的盒 $E$ 与 $x,y$ 均相距 $\asymp R$。刚证的两组三点给 $A(x,v),A(v,y)\gtrsim b_R$ 对每个 $v\in E$ 成立。行和的平均仍至多为 $C g_R$。再用一次同样的有向约分，
$$
         \frac{K(x-y)}{G(x,y)}=A(x,y)\gtrsim
                    \frac{b_R}{g_R}\operatorname{Av}_{v\in E} A(x,v)
                             \gtrsim b_R^2/g_R .
$$
这证明 (1)。
