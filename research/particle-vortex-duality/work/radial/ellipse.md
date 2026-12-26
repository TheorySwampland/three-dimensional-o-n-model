# 两磁腿的椭球坐标和一次 Casimir 抵消

**条件定理，研究推导待复核。** 取[临界磁共形列 M](template.md)及同一列的一致[正弦模条件 (S)](../insertion/torus.md)，$1/2<\Delta<1$。本页不假定应力四点 $B>0$、电流的双锥对偶、根 Casimir 指数矩或有界质量乘子的极限。先将单流三点在伸缩群上作平均。对所得读数，只需一条实数列。谱参数是[反对称两磁腿的 Casimir](casimir.md)，记为 $\lambda\ge0$。

## 结论

固定 $x,y\in\mathbb R^3$，最近邻正向键的流置于原点。先在 $x,y,0$ 互异时记
$$
     F_i(x,y)=-4\pi |x-y|^{2\Delta}\langle j_i(0) A(x,y)\rangle,
      \qquad A(x,y)=\tfrac12(\Phi^1(x)\Phi^2(y)-\Phi^2(x)\Phi^1(y)).
$$
以下把 $F$ 换成
$$
               \lim_{N\to\infty}\frac1{2N}
                         \int_{-N}^N e^{2t} F(e^t x,e^t y)\,dt ,      \tag{1}
$$
取任一共同聚列。写
$$
   r=|x-y|,\qquad n=(x-y)/r,\qquad s=(x+y)/(2r),
   \qquad z=s\cdot n,\qquad \rho=|s-zn| .
$$
场 $r^2 F=V(z,\rho)$ 绕 $n$ 轴对称，在两焦点以外无散。用 $V_z,V_\rho$ 表沿 $n$ 及沿离轴方向的分量。取流函数
$$
      d\psi=\tfrac12\rho(V_\rho\,dz-V_z\,d\rho),
               \qquad \psi=0\quad(\rho=0,\ z>1/2).
$$
改用椭球坐标
$$
     u=\frac{|x|+|y|}{r},\qquad v=\frac{|x|-|y|}{r},
   \qquad z=\frac{uv}2,\qquad
            \rho^2=\frac{(u^2-1)(1-v^2)}4 .
$$
记第一项角平均
$$
     L(u)=\tfrac34\int_{-1}^1 (u^2-v^2)\psi(u,v)\,dv,\qquad u>1 .
$$
若插入的是[规范流](template.md#结论)，则 $\psi=(1-v^2)/(u^2-v^2)$，$L=1$。

**命题。** $L$ 有局部一致且在每个 $u>1$ 绝对收敛的展开
$$
     L(u)=\sum_{\lambda}a_\lambda X_\lambda(u),\qquad
     (u^2-1)X_\lambda''=\lambda X_\lambda,\qquad
     X_\lambda(1)=1,\quad \sup_{u\ge1}|X_\lambda(u)|<\infty .
                                                               \tag{2}
$$
各 $a_\lambda$ 实，按 $\sqrt\lambda$ 有至多多项式的绝对累计增长。$X_0=1$，正参数的 $X_\lambda$ 严格正且递减至零。该列满足
$$
       \boxed{\qquad
       \lim_{u\downarrow1}\sum a_\lambda X_\lambda(u)=1,
       \qquad
       \sum \lambda a_\lambda X_\lambda(u)
                    =O((u-1)^{1-\Delta})\quad(u\downarrow1).
                  \qquad}                                      \tag{3}
$$
因此**若非零 Casimir 的这一个角平均的系数同号**，则 $a_0=1$，特别有 $B_J>0$。若仅有充分大的参数同号，则 $\sum_{\lambda>0}\lambda |a_\lambda|<\infty$，$\sum a_\lambda=1$，$\sum\lambda a_\lambda=0$。若 $B_J=0$，正参数中必同时有正负两种系数。也有完全不读这些系数的判据
$$
                  \lim_{u\to\infty} L(u)\ne0
                            \quad\Longrightarrow\quad B_J>0 .
$$
后一极限存在。上述检验还未在实际 XY 证明。同号要求的是**磁对和伸缩平均的单流之间**的投影配对，不是反射平方的正性。$a_0=1$ 也只在这份平均上识别了零层的一个读数。

## 伸缩平均及两焦点

在下面的计算中可令 $r=1$。对任意固定紧集的互异构形，(1) 的被积函数关于 $x,y$ 一致实解析，指在某个共同复邻域有一致上界。给出所用范数。由[点流能带 (3)](../thermal/band.md#物理能带上的点值)和[纯磁压缩](../insertion/projection.md)，
$$
          \|e^{-hH}k_i e^{-hH}\|\le C h^{-2},\qquad
          \|e^{-hH}\phi^a e^{-hH}\|\le C h^{-\Delta} .
                                                               \tag{4}
$$
第一式用能带分块求和，时间分量的 Wick 因子不影响范数。第二式可将[圆柱点板](../shell/local.md#在一点方向只抹时间)的对数凸性论证直接用于平面。对镜像平方中的任一同色点，其余同色点可配给它的二点总和至多 $C h^{-2\Delta}\sum_{l\ge1}l^{-2\Delta}$，两端原词只须各付固定常数。也可用下面更简单的读法。对 $2m$ 枚等间距中间磁点，以同色 Wick 估计分离读数，每行和有上述上界，两端固定有限外磁词先逐点配出，至多增加关于 $m$ 的固定多项式，取 $2m$ 次根后不变。由对称板的对数凸性得界。全部板只在严格分时配对中使用。

总可取一个时间方向使各点的投影距离至少为原距离的固定比例。利用[联合旋转](../insertion/rotation.md)，按该方向排序，令各点板占相邻空隙的一小部分，其余作正热传播。谱锥给空间复移动，传播时间也可复化。故上述估计在每点按最近距离取固定小比例的复邻域仍成立。磁态伸缩酉归一化后，$e^{2t}$ 乘回尺度的点流满足同一个 (4)，其余磁点保留原归一。因此有 (1) 的共同聚列，极限按总次数 $-2$ 伸缩。流无散及两端的通量由单次 Ward 传递。以 $s$ 为变量，$s=-n/2$ 有向外通量 $4\pi$，$s=n/2$ 有向外通量 $-4\pi$，符号也可直接和[单位 Ward 模板](template.md#单流接触和电荷)对照。只须在离焦点正距的球面上取极限。内部角反号和空间反射排除绕轴分量。

特别在 $s$ 距某一焦点 $a<1/4$ 时，近磁腿和流各留空隙 $ca$，远磁腿仍可留固定常数。对每个 $m$，
$$
                  |\nabla_s^m V|\le C_m a^{-2-\Delta-m}.          \tag{5}
$$
流函数的定义在上半平面 $\rho>0$ 是精确微分，由无散即可。向轴上延拓，绕一焦点的球面通量是 $4\pi$ 乘轴上从左至右的常数增量。故 $\psi=1$ 在中段，$\psi=0$ 在两外段。由轴对称的实解析性，离开焦点时 $\psi$ 是 $z,\rho^2$ 的实解析函数。

## 分谱时先排除中段

记 $P_\lambda$ 为[谱投影](casimir.md#非负算子和零空间)。按[柱曲率给出的有限维能带](../../../ising-to-o-n/work/xy-cft/stress/volume.md)及其带内分解，Casimir 谱纯点，同一表示的后裔都放在同一项，允许投影有无穷秩。这里只对 $u>1$ 分谱。此时可以用欧氏平面把流和**两枚**磁点严格隔开。正时间磁对向量位于反对称两磁腿闭空间。把 (1) 中每份伸缩过的流真空向量先投到此闭空间，再投到 $P_\lambda$，给出 $F_\lambda$。

说明这个定义的共同性。给定正热隙 $h$ 的伸缩流真空向量在纯磁空间内有一致界 $C h^{-2}$。先对可数稠密的正高度取平均后的弱极限，正热半群相容性传至一切正高度。各投影可在弱限后取。投影交织平移、Lorentz、磁伸缩和磁反射，见[实时间磁对上的微分](casimir.md#实时间磁对上的微分)。因而投影后各自仍满足相应向量的旋转微分式。具体地，对严格正时间的磁对与投影流，用实时间 Lorentz 交织在有序边值上读出微分式，再由正谱传回有序欧氏域。两磁点次序可以换，在二者等高而互离处正时间磁对向量本身实解析。故可在保持流与两磁点分离的所有方向间搬运。满足同侧条件的时间方向是两个开半球之交，沿途保持连通。这样每个 $F_\lambda$ 都是 $u>1$ 上的齐次、实解析且正交协变的实向量。实性也可在径向实磁空间上读出，各带的 Casimir 由实微分定义。它在流变量无散，因为平移和投影交换。这里没有给 $P_\lambda k$ 假设穿过中段的相对局域性。

在 $u>1$ 的每个紧集上，
$$
                     F=\sum_\lambda F_\lambda                       \tag{6}
$$
连同任意固定次数的导数局部绝对一致收敛。确实用同一张分隔平面，对两端的投影范数施 Cauchy，尾部由固定流向量在投影尾中的范数控制。位置导数可在同一固定空隙内用谱锥或对磁对向量的导数。分隔平面给出的流高度在小邻域内也可固定。特别当 $1<u\le2$ 时，原点到线段的距离至少 $(u-1)/2$，可将最近点作垂足。故
$$
                       \sum_\lambda |F_\lambda|
                               \le C (u-1)^{-2-2\Delta} .            \tag{7}
$$
两磁点都可以离分隔面至少 $c(u-1)$，其反射范数用逐色 Wick。

当 $u\ge4$ 时，改取高度都与 $u$ 同阶的平面。流范数至多 $C u^{-2}$。两磁腿先按平面伸缩到单位高度，再用[平面换球](quarter.md)送到球内紧集，两个磁点相距 $O(1/u)$。按[点裂投影 (5)](template.md#两磁腿在能量二以下的消去)及保留固定球缓冲的平移，两磁腿向量范数至多 $C u^{-2\Delta} u^{-(2-2\Delta)}$。于是
$$
                       \sum_\lambda |F_\lambda|\le C u^{-4}.        \tag{8}
$$

在每个谱块依样取 $V_\lambda,\psi_\lambda$，令 $\psi_\lambda$ 在右外轴为零。左外轴也为零。确实在 $u$ 固定的椭圆上从 $v=1$ 走到 $v=-1$，无散使所得增量不随 $u>1$ 变；由 (8) 在无穷远至多 $O(u^{-2})$。因此 $\psi=\sum\psi_\lambda$ 于 $u>1$，可在每条这样的椭圆上直接积分。由 (7)–(8)，
$$
      \sum_\lambda|\psi_\lambda(u,v)|\le
         \begin{cases}
            C(u-1)^{-2-2\Delta},&1<u\le2,\\
            C u^{-2},&u\ge4 .
          \end{cases}                                               \tag{9}
$$

## 从 Casimir 到两个一维算子

以下导数先在 $u>1, |v|<1$ 的开集计算。由于已除以共形不变的两磁腿二点因子，两槽的总生成元只须用**零权**写。单槽 Casimir 此时为零，留下的交叉项为
$$
     \mathsf C_{xy}=
       (|x-y|^2\delta_{ij}-2(x_i-y_i)(x_j-y_j))
                              \partial_{x_i}\partial_{y_j} .         \tag{10}
$$
例如 $D$ 的平方给 $2x_i y_j$，转动给 $2x_j y_i-2 x\cdot y\,\delta_{ij}$，其余两项给 $-2x_i x_j-2y_i y_j+(|x|^2+|y|^2)\delta_{ij}$。用分离磁对的生成元微分，在每个谱块上 $\mathsf C_{xy} F_\lambda=\lambda F_\lambda$，因为可对有缓冲的磁对施 Casimir 后移到投影端。该数值等式与把两个磁点先同向平移到平面上方的做法一致，(10) 只用差和常系数微分。

暂去掉谱下标。写 $R=x-y$，$c=(x+y)/2$，先固定 $c$ 对 $r=|R|$ 微分，则 (10) 为
$$
        r^2\partial_r^2-2r\partial_r-\Delta_{S^2,n}
              +\tfrac14 r^2(\Delta_c-2(n\cdot\nabla_c)^2).
$$
$\Delta_{S^2}$ 取非正号。记 $E=z\partial_z+\rho\partial_\rho$，
$L_0=\rho\partial_z-z\partial_\rho$。对 $r^{-2}V$ 作用，乘回 $r^2$ 再取沿 $n$ 的分量，得
$$
   \left[(E+2)(E+5)-L_0^2+\tfrac z\rho L_0+2
            +\tfrac14(\partial_\rho^2+\rho^{-1}\partial_\rho
                                           -\partial_z^2)\right]V_z
                      +2(L_0-z/\rho)V_\rho .
$$
确实对固定 $c$ 在方向球上求导时，标量球 Laplace 为 $L_0^2-(z/\rho)L_0$，$\Delta_{S^2} n=-2n$。令 $e_\rho=(s-zn)/\rho$，沿此切向求导有 $\partial_{e_\rho} e_\rho=-n$，并有 $n\cdot\Delta_{S^2}e_\rho=2z/\rho$，给出末项。

代入流函数，以上分量为 $-2\rho^{-1}\partial_\rho \mathcal D\psi$，其中
$$
       \mathcal D=E(E+3)-L_0^2-\tfrac z\rho L_0+
                   \tfrac14(\partial_\rho^2-\rho^{-1}\partial_\rho
                                                     -\partial_z^2).
$$
可由 $[\partial_\rho,L_0]=\partial_z$ 逐项核算。改到 $u,v$，令 $w=u^2-v^2$，则
$$
  \begin{aligned}
       \mathcal D
           &=(u^2-1)\partial_u^2+(v^2-1)\partial_v^2
               +\frac{4u(u^2-1)}w\partial_u
               +\frac{4v(1-v^2)}w\partial_v,\\
       w\mathcal D\psi
           &=\big((u^2-1)\partial_u^2+(v^2-1)\partial_v^2-2\big)(w\psi).
  \end{aligned}                                                     \tag{11}
$$
第一式可用 $u\pm v=2\sqrt{(z\pm1/2)^2+\rho^2}$ 直接代入，混合二阶导系数为零。第二式用无一阶项的算子作用在 $w$ 上给 $2w$。

故 $\mathcal D\psi_\lambda-\lambda\psi_\lambda$ 与 $\rho$ 无关。$z>1/2$ 时送 $\rho$ 到零，对应 $v=1,u=2z$。谱块在此轴上实解析，$\psi_\lambda$ 在轴上恒零，(11) 的全部非切向系数均消失。差因而在 $z>1/2$ 为零，实解析性给出全域为零。写 $f_\lambda=w\psi_\lambda$，则
$$
            ((u^2-1)\partial_u^2+(v^2-1)\partial_v^2-2) f_\lambda
                         =\lambda f_\lambda .                       \tag{12}
$$
这一换元将长短轴分开，特别不要求每项单独穿过两焦点中间的轴。

对 $v$ 积分时 $f_\lambda$ 在两端都为零，二次分部积分恰将第二项化为 $2\int f_\lambda$。故
$$
          L_\lambda=\tfrac34\int_{-1}^1 f_\lambda\,dv
                 \quad\Longrightarrow\quad
          (u^2-1)L_\lambda''=\lambda L_\lambda .                   \tag{13}
$$
由 (9) 在无穷远一致有界。也可取一般角平均，以 $P_n'(v)$ 为权，$P_n$ 是 Legendre 多项式。对应式右边的 $\lambda$ 换成 $\lambda+2-n(n+1)$，由 $((v^2-1)P_n')''=n(n+1)P_n'$ 得到。本页只用 $n=1$。

## 普通微分方程与端点

令 $b\ge0$ 满足 $b(b+1)=\lambda$。有界支可写成
$$
           X_\lambda(u)=\frac{u^{-b}H_b(u^{-2})}{H_b(1)},\qquad
           H_b(t)=\sum_{m\ge0}
             \frac{(b/2)_m ((b+1)/2)_m}{(b+3/2)_m m!}t^m .
$$
$(a)_m$ 为上升阶乘。系数非负，$b=0$ 只留常数，$b>0$ 时比值为 $1-2/m+O_b(m^{-2})$，故在一收敛。逐项代入 (13) 即得。另一支可取 $X_\lambda(u)\int_2^u X_\lambda(t)^{-2}dt$，在无穷远按 $u^{b+1}$ 增长。故 $L_\lambda=a_\lambda X_\lambda$。由 (6)、(9) 及局部微分收敛得 (2)。

在 $b>0$ 时
$$
            |X_\lambda'(u)|=\lambda\int_u^\infty
                              \frac{X_\lambda(t)}{t^2-1}\,dt
                    \le\frac{\lambda}2\log\frac{u+1}{u-1}.
$$
所以对充分大 $B$ 及 $\sqrt\lambda\le B$，有 $X_\lambda(1+B^{-4})\ge1/2$。按 (9)，在这批参数上 $\sum |a_\lambda|$ 至多 $C B^{8+8\Delta}$。这一步不需要有界带内的维数具体增长率。

回到**全核**。只有全核可以在 $u=1, |v|<1$ 取 $\psi(1,v)=1$。设 $t=u-1>0$，$h=1-|v|$，$t+h$ 小时距近焦点 $a=(t+h)/2$。由 (5) 和轴对称，
$$
    |\partial_u\psi|+|\partial_v\psi|\le C(t+h)^{-1-\Delta},
                    \qquad
    |\partial_u^2\psi|\le C(t+h)^{-2-\Delta}.                       \tag{14}
$$
说明靠轴的控制。$V_z$ 和 $V_\rho/\rho$ 是 $z,\rho^2$ 的解析函数，分别有 $C a^{-2-\Delta}, C a^{-3-\Delta}$ 上界，每次 $\partial_z$ 另付 $C/a$，$\partial_{\rho^2}$ 另付 $C/a^2$。在 $\rho$ 可比 $a$ 时直接用 (5)，在 $\rho\ll a$ 时沿半径用奇偶 Taylor 公式及 (5) 即可。故
$$
            d\psi=\tfrac12\rho^2(V_\rho/\rho)\,dz
                         -\tfrac14 V_z\,d(\rho^2)
$$
结合 $\rho^2=O(a^2)$，一阶导数 $\partial_{u,v}\rho^2=O(a)$，二阶有界，给出 (14)。从 $u=1$ 沿 $u$ 积分或从 $v=\pm1$ 沿 $v$ 积分，取两条路径中较短的一条即有 $|\psi|\le C(t+h)^{-\Delta}$。因 $w\asymp t+h$，
$$
      |w\psi|\le C(t+h)^{1-\Delta},\quad
      |\partial_u(w\psi)|\le C(t+h)^{-\Delta},\quad
      |\partial_u^2(w\psi)|\le C(t+h)^{-1-\Delta}.
$$
离开两焦点时各式均有常数上界。因此
$$
          L(1)=\tfrac34\int_{-1}^1(1-v^2)\,dv=1,
                  \qquad |L''(1+t)|\le C t^{-\Delta}.
$$
第一阶导数也有有限极限。这给出 (3)，其中第二个式子用 (13)。不能仅由每个 $L_\lambda$ 在 $u>1$ 的常微分方程断言它在一处有有限的一阶导数。

若充分大参数同号，对 (3) 第二式的尾部用单调收敛，得 $\sum \lambda|a_\lambda|<\infty$ 和一次抵消。离零最近的正参数有正间隙，由初级酉界和有限维径向能带，故绝对收敛传给第一式。所有正参数同号时它们的系数都为零，$a_0=1$。最后在 $u\ge2$ 时 (2) 由 $\sum |a_\lambda|X_\lambda(2)$ 支配，送 $u\to\infty$ 得 $a_0$。若此数非零，[零层识别 (3)](casimir.md#非负算子和零空间)给出 $B_J>0$。
