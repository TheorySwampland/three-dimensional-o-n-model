# 局部共形速度的带迹 Ward 恒等式

**条件定理，研究推导待复核。** 只用[带迹应力](tensor.md)的条件。即在三维自由临界 XY 的一个标度协变磁场极限上，$1/2<\Delta<1$，假设标准柱曲率给出的固定比例删边比较和齐次 Poisson 自由环的匹配检验。不要求特殊共形不变性或三阶标量为零。

以下使用内部实坐标 $a_j$，写
$$
 F=\prod_{j=1}^m\Phi^{a_j}(f_j),\qquad H_j=\prod_{k\ne j}\Phi^{a_k}(f_k),
 \qquad K=\bigcup_j\operatorname{supp}f_j ,
$$
其中 $f_j$ 光滑紧支且支撑两两正距分离。记 $\sigma_w=\operatorname{div}w/3$，$E(w)=\operatorname{sym}\nabla w-\sigma_w I$。$T^0$ 为[带迹应力 (1)](tensor.md#共形之前的带迹应力与平移-ward-恒等式)的无迹部分。令
$$
 \begin{aligned}
 U_F(x)&=\lim_{h\downarrow0}h^{-3}E[(D_{x,h}U) F],\\
 Z_F(x)&=\sum_j f_j(x)\,\langle\Phi^{a_j}(x)H_j\rangle ,
 \qquad U=\tfrac13\operatorname{tr} A_1-E[\tfrac13\operatorname{tr} A_1].
 \end{aligned}                                                       \tag{1}
$$
这里 $A_1$ 是[齐次根的平移读数](palm.md#一枚根及局部速度)，$D_{x,h}$ 在真场上作比例 $h$ 及平移 $x$ 的归一换元。$U_F$ 即使在磁窗内部也存在且光滑，因为[三阶递降 (2)](palm.md#根变换和递降)适用于任意光滑磁窗乘积。将插入平移移给磁窗，任意固定阶导数也满足同一结论，误差在紧集上一致。$Z_F$ 各项只在 $f_j$ 的支撑附近读取，所需的单磁点和其余窗有正距。

**结论。** 存在一个与 $F$ 及 $w$ 无关的实常数 $c$。设 $w$ 光滑紧支，在每个磁窗邻域等于某一共形 Killing 速度，各处可不同，则
$$
 \boxed{\quad
    E[\mathcal D_w F]=
        \int E(w)(x):\langle T^0(x)F\rangle\,dx
              -\tfrac12\int \sigma_w(x)\big(U_F(x)-cZ_F(x)\big)\,dx .
       \quad}                                                       \tag{2}
$$
$\mathcal D_w\Phi(f)=\Phi(-\operatorname{div}(wf)+\Delta\sigma_w f)$，对乘积用 Leibniz 法则。右侧第一项的支撑与 $K$ 分离，第二项给出迹在磁窗上的接触约定。$U_F$ 在 $K$ 外等于 $\langle\mathcal U(x)F\rangle$。若 $w$ 在每个磁窗旁恰为刚性运动，则两项都只用分离插入。这里没有断言一般剪切速度在磁窗内的接触公式。

## 两种速度

令 $u(x)=p+Lx$ 是全局相似速度，$L=R+\rho I$，$R^{\mathsf T}=-R$。取 $v$ 光滑紧支，在第 $j$ 个磁窗附近等于
$$
        v_j(x)=a_j'+L_j x+ K_{b_j}(x),
             \qquad K_b(x)=2(b\cdot x)x-|x|^2 b ,
$$
其中 $L_j$ 也是反对称矩阵加纯迹。先对
$$
          w=[u,v]=(u\cdot\nabla)v-(v\cdot\nabla)u
$$
证明 (2)。在第 $j$ 个磁窗附近，
$$
              \sigma_w=u\cdot\nabla \sigma_v-v\cdot\nabla\sigma_u
                            =2u(x)\cdot b_j .                       \tag{3}
$$
取包含所需紧支的大球，仍用[速度响应的指定探针](response.md#设计和探针)及 $h=b^{-n}$。此处伸缩倍率 $b$ 与下标向量 $b_j$ 区分。指定探针的实窗 $\eta$ 可选径向，用一个径向概率核的不同伸缩作矩修正。

在[有限表 (7)](response.md#有限表恒等式)中，$R_i$ 为 $u$ 的速度测试在 $v$ 扰动下的后验导数。保持给定表的中心化，定义
$$
 C_i=\left[\nabla_{Y_i} S_D[v]\cdot V_i[u]\right]^\circ .
$$
把 $\sum_i C_i F_h-\sum_i R_i\cdot\nabla_{Y_i} F_h$ 取期望和位置积分，恰得 $-E[\mathcal D_w\bar F_h]$。右侧趋于 $-E[\mathcal D_w F]$。两组得分均可在半径 $Mh$ 的球表上计算，误差为任意 $h$ 正幂，$M\asymp h^{-\nu}$、$\nu>0$ 充分小。由[内部与边界裁剪](response.md#裁剪及总阶数)，在探针附近对 $R_i$ 用同样的后验比较。此时它不必为零。以下把左侧分为没有指定点的体积项和指定探针带来的改变量。

## 指定探针的代价

在 Poisson 根 $x$ 的体积项中，先不把任何指定探针放入局部似然，但 $F_h$ 的信号仍来自同一真场。独立噪声与位置平均后，留下 (4) 中 $\bar F_h$ 对根的配对，见[速度响应](response.md#有限表恒等式)。其余有两种改变量。

* 某指定点 $y_j$ 落入根窗口时，须补上 $C_x^{+y_j}-C_x$ 与 $F_h$ 的配对。$C_x^{+y_j}$ 指加入指定点的局部表，其中心化也按增加后的表进行。
* 根本身是指定点 $y_j$ 时，须加入 $C_{y_j} F_h-R_{y_j}\cdot\nabla_{Y_{y_j}}F_h$。

因 $Mh\to0$，每个根至多遇到一枚指定点。其它指定点可先积分为 $H_j$ 中的卷积磁窗。以下证明两种改变量之和趋于
$$
          -c\sum_j E\!\left[
               \Phi^{a_j}((u\cdot b_j)f_j) H_j\right]
                     =-\tfrac c2\int \sigma_w Z_F .                \tag{4}
$$
这个等式也规定 $c$ 的符号。

在局部单位坐标中，根中心为 $x$ 时，速度 $v$ 减去相似部分后正好是 $h K_{b_j}$。从 $u$ 留下 $h^{-1}u(x)$，余下的线性速度 $L y$ 乘 $h$ 只给小量。确实，两种局部读数都对这两个速度分别线性。$C$ 及 $R$ 在 $v$ 为相似速度时均零，$R$ 用全部局部观测与速度测试的共同相似不变性。局部表中归一的各速度测试和数据导数只花 $M$ 的固定幂，故略去 $L y$ 的总代价至多 $C h^{1-\Delta}M^{B+3}$。这里第一种改变量对 $y_j=x+hs$ 换元，$h^3$ 抵消根强度，$s$ 的积分域体积至多 $CM^3$；第二种没有额外根强度。

现在两种局部读数分别为单位尺度下
$$
  (C_0^{+s}-C_0)Y_s^{a_j},
            \qquad  C_{\rm probe}Y_{\rm probe}^{a_j}-R_{\rm probe}^{a_j}
$$
乘 $h^{-\Delta}$，其中 $Y_s,Y_{\rm probe}$ 均读同一固定形状 $\eta$，这两种表中的其余点仍为原齐次 Poisson 表。二者在局部表和噪声平均后都关于内部反号为奇。对第一种，当 $|s|$ 大时，取半径小于 $|s|/2$ 的局部表，两项的差为零。因此二幂差分只需从 $m\gtrsim 1+|s|$ 开始，每项支在半径 $O(m)$ 内，固定 $L^p$ 范数为 $O_k(m^{-k})$，任意 $k$。第二种从单位尺度开始有同样估计。这些界来自同一[匹配梯度放大](palm.md#从单环取得此版本)，额外指定点只影响固定个数的段。

按[单点接触的奇层公式 (6)](contact.md#接触系数只读最低奇层)，乘 $h^{-\Delta}$ 并与远测配对之后，每个差项只多付 $C m^\Delta$。故可先固定截断令 $h\to0$，再撤去截断，并在第一种改变量中积分全部 $s$。$f_j(x+hs)$ 可换为 $f_j(x)$。最低奇磁层给出的系数只看局部读数，关于 $u(x),b_j$ 双线性，关于分量 $a_j$ 和剩余单磁腿为二阶内部张量。由局部点表、$\eta$、噪声及 $s$ 积分域的空间和内部正交对称性，合计只能是 $-c(u(x)\cdot b_j)$ 乘内部单位阵。积分 $x$ 即得 (4)。这里未使用三阶以上的体积衰减，因为只处理局部表中增添指定点造成的差和根点本身。

## 体积项

以下记 $Q_{\rm vol}$ 为体积项的离散伸缩常数项。$K$ 的某个固定邻域以外，按[速度响应 (10)](response.md#剩下的系数)计算。在第 $j$ 个磁窗邻域内，局部速度 $v$ 的线性及常数项均为相似，故只有 $K_{b_j}$ 项。与 $u$ 的平移部分配对就是
$$
          h^{-3} E[(D_{x,h}A_1(b_j,u(x)))F]
                \longrightarrow (u(x)\cdot b_j) U_F(x).           \tag{5}
$$
已按中心化理解。这里先用[速度响应 (3)](response.md#设计和探针) 的卷积误差及得分全矩把 $\bar F_h$ 换回 $F$。$u$ 的线性部分给 $h^{-2}$ 乘中心反演奇读数，由[固定中心删窗估计](palm.md#根变换和递降)为 $O(h^\eta)$，其中 $0<\eta<\min(2\Delta-1,1-\Delta)$。故在整个空间，仍可使用[带迹应力的式 (4)](tensor.md#局部微分算子)
$$
 Q_{\rm vol}=\int u_i\Big(A_{ijab}\partial_{ab}v_j+
                                       B_{ija}\partial_a v_j\Big)dx .  \tag{6}
$$
在 $K$ 邻域第一项按 (5) 的合并值解释，第二项为零。所有系数在以下均略去与 $F$ 的配对。具体地，从速度响应式分部积分 $D^0$ 时，其后两速度指标只看 $E(v)$，在 $K$ 邻域恒零，不产生接触。

令 $D,M,J$ 为[带迹应力式 (6)–(10)](tensor.md#局部微分算子)的张量，$M=-3T$。取
$$
      D'_{ijab}=D_{ijab}-\tfrac13 M_{ib}\delta_{ja}.
$$
它对 $j,a$ 对称无迹，且 $\partial_b D'_{ijab}=B_{ija}$，因为 $M$ 守恒。这样 (6) 中第二项在分部积分时只用 $E(v)$。由该文 (10)，
$$
 A_{ijab}-D_{ij(ab)}
   =\tfrac16(\delta_{ia}M_{jb}+\delta_{ib}M_{ja}
                              -M_{ia}\delta_{jb}-M_{ib}\delta_{ja}) .
$$
此处可把 $J$ 换成 $M$，因为纯迹的贡献相消。故
$$
 Q_{\rm vol}= -\int L_{ib} D_{ijab} E(v)_{ja}\,dx
                   -\int u_a T_{jb}\partial_{ab}v_j\,dx .            \tag{7}
$$
第二项在 $K$ 邻域只涉及 $\operatorname{tr} T$，那里用 $-U_F/2$。确实对第 $k$ 个磁窗附近的 $v$，有 $-u_a T_{jb}\partial_{ab}K^j_{b_k}=-2(u\cdot b_k)\operatorname{tr}T$，正是 (5)。

对 $L$ 的纯迹部分，$D_{ijai}=N_{ja}$ 是纯迹，与 $E(v)$ 收缩为零。对反对称部分，
$$
     R_{ib} D_{ijab}
          =R_{ib}(A_{ijab}-A_{abij})
          =(RT+(RT)^{\mathsf T})_{ja} .
$$
右侧无迹。因此 (7) 合并为
$$
       Q_{\rm vol}=-\int T_{jb}\partial_b
                       \left(u_a\partial_a v_j-L_{ja}v_a\right)dx
          =-\int E(w):\langle T^0 F\rangle+\tfrac12\int \sigma_w U_F .
                                                                    \tag{8}
$$
只须展开第一式的导数，$\rho I$ 两项抵消，旋转部分就是上式。等式在 $K$ 邻域只需迹的指定值，别处用普通分离配对。把 (4)、(8) 相加等于 $-E[\mathcal D_w F]$，得 (2)。

## 生成全部所需速度

在各个磁窗旁，平移、旋转、伸缩、特殊共形都可写成上述括号之和。以 $D(x)=x$ 为全局伸缩，$[D,p]=-p$，$[D,K_b]=K_b$。旋转矩阵是反对称矩阵的交换子之和。取同方向单位平移 $e$ 和 $K_e$ 有 $[e,K_e]=2D$。每项的第二根速度都可在磁窗邻域外截断，因而不同窗的选择互不干涉。

减去这些括号后，余下的 $w$ 在 $K$ 邻域为零。此时右侧 (2) 恰是 $\int \partial_a w_j\langle T_{ja} F\rangle$，由分离守恒为零，左侧也为零。故 (2) 对所述全部速度成立。
