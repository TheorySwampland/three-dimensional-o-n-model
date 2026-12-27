# 任意重数的中心形式方程和全部真实有限阶

**研究推导，待复核。** 取[真实一步的两式](update.md)。以 $E=E_3^B$ 表基准 $q$ 上固定对称群的不变磁三次实层，$U=U_3$ 为[整格右提升](../modulus/packet.md#结论)，$J=J_3$。$\mathcal S$ 表[全部矩和多项式层权](local.md#空间和误差)的测试，势在其对称子空间。记 $C X=X-qX$、$\mathcal T^0=C\mathcal T$，$\mathcal P=\mathcal P_q$。结论使用 [Ising 中心漂移](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Analysis/Rigidity/Drift.lean)的降维思路。以下按齐次次数计算，不先假定整格步在邻域内解析。

## 两份形式图

唯一确定形式级数
$$
 \begin{aligned}
     W(z)&=U z+O(z^2),& qW(z)&=0,& JW(z)&=z,\\
     T(z)&=z+f(z),& f(z)&=O(z^2),\\
     Q(z)&=q+O(z),& Q(z)1&=1\qquad(z\in E)
 \end{aligned}
$$
使
$$
 \boxed{\begin{aligned}
       \mathcal T^0(W(z))&=W(T(z)),\\
            Q(z) X&= Q(T(z))\,\mathscr L(W(z)) X .
 \end{aligned}}                                                       \tag{1}
$$
第一行在中心化的真实测试空间中作准确形式等式，$W$ 各系数在 $\mathcal S$。第二行允许全部测试，其系数为连续线性泛函。在中心不动的任一有限系数代数中，$W$ 满足[驻定根方程](../relative/formal.md#输入的精确意义)，$Q$ 是唯一的归一驻定泛函。

确实在次数 $m\ge2$ 比较第一行。将未知项移到左边得到
$$
          (1-\mathcal P)W_m+U f_m=R_m,\qquad
                            qR_m=0 ,
$$
$R_m$ 只由旧项组成。施 $J$ 先得 $f_m=J R_m$。在 $q=J=0$ 的补空间上，$1-\mathcal P$ 有唯一连续逆。对 $0<\lambda<3$ 的有限带逐个除以 $1-b^{3-\lambda}$，高带用[所有有限矩的谱尾](../relative/variation.md#整格势在所有有限矩的谱尾)求和。这里 $q=0$ 用在势上即去真空。第二行比较第 $m\ge1$ 次，得 $Q_m(1-\mathcal L)$ 等于已知泛函，杀掉常数。按[真实反向收缩 (4)](../relative/graded.md#反向指数收敛保留)解出唯一的 $Q_m$。在 $T(z)=z$ 的有限代数中由[势更新的根等式 (4)](../weakform/upgrade.md#每一阶只验一次弱矩)取根梯度即得驻定根条件，而第二行即归一驻定条件。

还有
$$
                       Q_1(z) X=D_z X.                              \tag{2}
$$
在第二行取一次即 $Q_1(z)(1-\mathcal L)X=\mathcal B_q(X,Uz)$，因为形式预测的一次导数是后验协方差和。由[三次势的望远镜](../equator/reverse.md#将反向测试的和式还给真实磁方向)即得。$D_z$ 在柱测试上单射。以上同时蕴含形式图的所有系数均可从基准 $q$ 读取，没有用实际访问决定的分支。

## 真实轨道

令 $z_j=JV_j=JH_j$，它由[实际势与不动代表](local.md)给出，$z_j=O(d)$，与加减一般平移差无关。固定任意整数 $N\ge1$。在所需对数窗口内，按充分大的固定倍 $\mathscr L$ 取两侧余量，记 $[\,\cdot\,]_N$ 为所有次数不超过 $N$ 的截断。则
$$
 \boxed{\begin{aligned}
        H_j&\equiv [W]_N(z_j)+O_{\mathcal S}(d^{N+1}),\\
        z_{j+1}&=[T]_N(z_j)+O(d^{N+1}),\\
        \widehat p_j&=[Q]_N(z_j)+O_{\mathcal S'}(d^{N+1}).
 \end{aligned}}                                                       \tag{3}
$$
末行的含义是作用于 $X$ 时误差至多 $C d^{N+1}|X|_{u,m}$，$u,m$ 为某些固定有限数。$\widehat p_j$ 用[实际读取 (2)](update.md#对任意测试作真实读取)。特别地，对于任一半宽 $r$ 的有界柱有
$$
             |p_j X-[Q]_N(z_j)X|
                   \le C_N d^{N+1}(1+r)^{C_N}\|X\|_\infty .         \tag{4}
$$
$N$ 及目标半范数先取定。所需窗口倍数可大，不随 $d$ 增长。

### 消去横向

[真实更新 (1)、(5)](update.md)中的误差幂先取大于 $N+2$，截断阶 $n$ 可超过 $N$。令 $\bar W=[W]_N,\ \bar T=[T]_N$。对 $0<\lambda_0<1$ 用[小势 (5)](local.md#一份小的实际代表)的取值。设当前已有
$$
                   H_j-\bar W(z_j)\equiv Y_j,\qquad
                     Y_j=O_{\mathcal S}(d^\eta),
                     \qquad \lambda_0\le\eta<N+1 .
$$
一开始可取 $\eta=\lambda_0$。

可减常数使 $qY_j=0$，且 $JY_j=0$。由[形式多线性在平移差下的相容](prefix.md#逐项得到形式更新)，更新的每一项中都可先把 $H_j$ 换成 $\bar W(z_j)+Y_j$。除线性外，出现 $Y_j$ 至少一次的项还乘一个 $O_{\mathcal S}(d^{\lambda_0})$ 的输入。用 (1) 第一行及 $|z_j|\le C d$ 得
$$
   H_{j+1}\equiv \bar W(\bar T(z_j))+\mathcal P Y_j+
                    O_{\mathcal S}(d^{\eta'}),\qquad
                   \eta'=\min(N+1,\eta+\lambda_0).
$$
$J\mathcal P Y_j=0$，故 $z_{j+1}=\bar T(z_j)+O(d^{\eta'})$。现在换回 $\bar W(z_{j+1})$，有实际等式
$$
          Y_{j+1}=\mathcal P Y_j+R_j+D_j,\qquad
                 R_j=O_{\mathcal S}(d^{\eta'}),\quad D_j\equiv0 .
                                                                    \tag{5}
$$
可令 $R_j$ 中心化，因而 $D_j$ 也中心化。$D_j$ 的严格低于三的投影以及 $J$ 均为零。

从未来 $l=\lceil C_0\mathscr L\rceil$ 步逆传，$Y_j$ 的非真空三以下投影为 $O(d^{\eta'})$。向前从 $j-l$ 传到 $j$ 时，先投到三以上的补空间，$\mathcal P$ 与此投影交换。$D$ 的各次贡献仍为平移差，可整份删去。其余由谱尾给
$$
      \left|{\rm 高带}\,\mathcal P^l Y_{j-l}\right|_{u,m}
       +\sum_{i=0}^{l-1}
          \left|{\rm 高带}\,\mathcal P^i R_{j-1-i}\right|_{u,m}
                         \le C(e^{-cl}d^\eta+d^{\eta'}).
$$

取 $C_0$ 留足余量，以上高带表达式连同已小的低带就是新的 $Y_j$，至多改变 $D\equiv0$ 的一项。没有对 $D$ 本身求和估计。这样在两头各删 $l$ 步后提高至 $\eta'$，有限次即达 $N+1$，并给出 (3) 前两行。每次谱尾针对所需输出只用有限个更高的输入半范数，从最后一次倒推选定即可。这里 $O(\mathscr L)$ 个时间步内只迭代实部线性算子，未复合 $O(\mathscr L)$ 次逐步损失空间权的非线性多项式。

### 反向归一泛函

令 $\bar Q=[Q]_N$。由[反向一步 (5)](update.md#反向一步)及已证的两行，
$$
  \widehat p_j(X)=\widehat p_{j+1}(A_j X)+
                            O(d^{N+1}|X|_{u,m}),\quad
          A_j=[\mathscr L(W(\,\cdot\,))]_N(z_j).
$$
对 $\mathscr L$ 的各阶，改换 $H_j$ 的同余代表准确无影响，再用连续多线性估计。由 (1) 第二行，$\bar Q(z_j)$ 满足同一关系至所写误差。所以 $L_j=\widehat p_j-\bar Q(z_j)$ 杀常数，并满足
$$
        L_j=L_{j+1}\mathcal L+
                    L_{j+1}(A_j-\mathcal L)+O_{\mathcal S'}(d^{N+1}).
$$
初始 $L_j=O_{\mathcal S'}(1)$。若已是 $O_{\mathcal S'}(d^\eta)$，则第二项为 $O_{\mathcal S'}(d^{\eta+1})$，因为 $A_j-\mathcal L$ 含因子 $z_j$。将实部项向未来迭代 $l$ 步，各源对 $\mathcal L^i(X-qX)$ 由[反向指数收缩](../relative/graded.md#反向指数收敛保留)求和，端项同样可压低。

以固定倍对数的右侧余量换取每一步提升一阶，至 $N+1$ 为止，得 (3) 末行。由[有限表读取 (3)](update.md#对任意测试作真实读取)即得 (4)。

## 用真实柱作坐标

取 $r=\dim E$ 枚固定实柱 $X_i$ 使 $A z=(D_z X_i)_i$ 可逆。置
$$
           x_j=((p_j-q)X_i)_i,\qquad
           \Phi(z)=((Q(z)-q)X_i)_i=A z+O(z^2).
$$
$\Phi$ 有唯一的形式逆。定义
$$
       F(x)=\Phi(T(\Phi^{-1}(x)))-x,\qquad
       \mathcal Q(x)=Q(\Phi^{-1}(x)).
$$
由 (3)–(4) 逐阶有
$$
  \boxed{\begin{aligned}
      x_{j+1}-x_j&=[F]_N(x_j)+O(d^{N+1}),\\
      p_j X&=[\mathcal Q]_N(x_j)X
                      +O\left(d^{N+1}(1+r_X)^{C_N}\|X\|_\infty\right)
  \end{aligned}}                                                       \tag{6}
$$
对半宽 $r_X$ 的柱成立。确实固定读数用 (4) 后 $x_j=[\Phi]_N(z_j)+O(d^{N+1})$，代入任意固定截断多项式只损失有界倍。$F$ 的零次和一次项都为零。

沿[实际可见的速度列](../precision/speed.md#同一参照的距离)，$d\asymp|x_0|$，故 (6) 直接是以真实位移为自变量的任意固定阶渐近展开。特别有 $w(t)\lesssim d^2$。对于 $x$ 的证明只用了局部形式逆；没有将形式逆当作一份区域上的解析函数。
