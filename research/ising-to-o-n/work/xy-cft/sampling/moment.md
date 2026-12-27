# 带一次位置权的真实谱展开

**固定共形聚点上的推导，待复核。** 沿用[整格势的固定 Banach 范数](potential.md)、[真实根方向](../modulus/score.md)和[每格的能量读数](../modulus/label.md)。本页把势扩大到一次位置权。低能截止随之升至四。除物理读数外，还须把单格核的放大倍率从 $G$ 改成 $bG$，所以原来只需小于一的估计不能直接用。下面给出全部不衰减项落入有限维的证明，并把没有物理低能读数的项归到一只紧算子。

## 势和更新

取 $1<a<2$、$\sigma>4$ 和 $1<p<\infty$，用 [S42 (1)](potential.md#空间与结论) 的 $\mathcal B$，固定通道的奇整数 $b$ 取得充分大。记 $B$ 为内部两色带号置换和空间立方群的积。$\mathcal B^B$ 为标量不变子空间，$\mathcal B_{\rm v}$ 为按空间极向量变换、内部不变的三元组。$J_\lambda$ 作用于每一分量，$\partial$ 是先对全部平移再对参考字母作根改字差。定义
$$
 \begin{aligned}
        R D&=\sum_{x\in\mathbb Z^3}\sum_{i=1}^3
                                          x_i\nabla_0\tau_xD_i,\\
        \mathcal Z&=\{D\in\mathcal B_{\rm v}:
                                     \partial D_i=0,\ i=1,2,3\},\\
        \mathcal E&=\mathcal B^B\oplus\mathcal Z,\qquad
                 \mathfrak d(F,D)=\partial F+R D .
 \end{aligned}                                                      \tag{1}
$$
全篇按两种字母的差理解向量与群作用，式中省去字母下标。$R$ 到每一分量的 $L^a$ 连续，因为半宽 $r$ 的一层最多付 $C(1+r)^4$。收敛与所选分解无关，亦可由对 $B_L$ 的条件投影取极限。$\partial D_i=0$ 使在 $y$ 处作差时可以将 $x_i$ 换成 $x_i-y_i$，故平移复制 $\mathfrak d(F,D)$ 得到有限改写下的闭路费用。任一有限改写都保留绝对连续性，在共同的满测集上逐项使用即可。

沿用 $\mathcal L f=E[f(A)\mid Y]$，$\mathcal P f=\sum_{e\in J_b}\mathcal L\tau_e f$。有界的更新为
$$
       \mathfrak P(F,D)=
             (\mathcal P F+\mathcal Q D,\ b\mathcal P D),\qquad
       \mathcal Q D=\sum_{e\in J_b}\mathcal L\tau_e(e\cdot D).
                                                                    \tag{2}
$$
它保留 $\ker\mathfrak d$，其在商上的更新记为 $L$。当[实际概率差 (2)、(4)](../modulus/score.md#有限盒对数密度差)成立且根方向有 (1) 的表达时，下一层真实根方向正是 $L\mathfrak d(F,D)$。无需先在每个有限盒上把带权总和改成普通势。

有下述谱结论，取复化空间理解非实特征值。

* 在 $\mathcal E$ 上及其梯度商上均有
  $$
      T^k=\sum_{|\mu|\ge1}\sum_{j=0}^{m_\mu-1}
                \binom{k}{j}\mu^{k-j}(T-\mu)^j P_\mu
                     + O_{\rm op}(e^{-\epsilon k}).                 \tag{3}
  $$
  $T$ 分别是 $\mathfrak P,L$，和式有限，$P_\mu$ 为相应有限秩谱投影。$m_\mu$ 可取广义特征空间的幂零指数。
* 对向量块 $b\mathcal P$，若某个 $|\mu|\ge1$ 的广义特征向量有非零的 $J_{\le4}$，则 $\mu=b^{4-\lambda}$，$\lambda\le4$。在 $J_{\le4}$ 看不见的广义特征空间中，所有项均有
  $$
                     D_i=I(V_i),\qquad
          I(V)=E[V_{A_0}(\Phi)/W_{A_0}(\Phi)\mid A] .              \tag{4}
  $$
  这里 $W$ 是[真实单格字母核](../modulus/label.md#在真磁场上实现固定字母)，$V$ 是逐样本分量和为零的核，取值在本格的一个内立方体面的磁场芽上。可以让 $V$ 属于下文 $bP_vG$ 的同一广义特征空间，有全部有限矩。标量块 $\mathcal P$ 的不衰减谱仍由 $b^{3-\lambda}$、$\lambda\le3$ 给出。

## 改字时的传递

$\mathcal P$ 保留 $\ker\partial$，见 [S42 (7)](potential.md#取商)。同一后验耦合 $A',A''$ 给出
$$
  \mathfrak d_c\mathfrak P(F,D)=
       E\left[\sum_x\big(\tau_x(F+x\cdot D)(A')
                      -\tau_x(F+x\cdot D)(A'')\big)
                                          \ \middle|\ Y_{\ne0}\right].
                                                                    \tag{5}
$$
确实按 $x=bv+e$ 分组即得 (2) 的两项。对一只半径 $r$ 的向量层，绝对和在一阶平均中至多 $C_b(1+r)^4\|D^{(r)}\|_a$，距根 $C_b(1+r)$ 以内按边缘上盖，其余按耦合的指数尾和 Hölder。两表几乎处处只差有限位，故 (1) 的闭路说明右侧只依赖 $\mathfrak d(F,D)$。这证明了核及商的断言。

对实际概率差，用[给定粗表的导数 (7)–(12)](../modulus/score.md#不同中心和真实细外部)。在该处 $D_\Lambda$ 的有限改写总和中，把每个 $\tau_x H_r$ 换成 $\tau_x(F^{(r)}+x\cdot D^{(r)})$。$\Lambda$ 固定时，和在 $L^a$ 绝对收敛，在 $\Lambda$ 内的改写梯度由 (1) 给出。保持 $\Lambda$ 固定先送得分外盒到无穷，故该处 (7) 仍只涉及固定次改写。最后放开 $\Lambda$ 时，每个位置的条件协方差原来在远处有指数上盖，加一次权后仍只需 $\sum_r(1+r)^4(\|F^{(r)}\|_a+\|D^{(r)}\|_a)$ 有限。其余有限盒换元及粗端概率下界不变，根差恰为 (5)。

## 有限谱与层尾

[S42 (5)](potential.md#同一组权处理全部位移) 对 $\mathcal Q$ 多付至多 $C b$ 即可。确实在按位移取平均以前把每一项乘 $e_i/b$，模至多一，原有加权 Jensen 上盖仍适用。故在整块 $\mathcal B^B\oplus\mathcal B_{\rm v}$ 上，不要求 $\partial D_i=0$ 时，(2) 是有界算子。按 S42 的半径截断，其单位球的像包含在一个固定有限维有界集加半径 $C b^{4-\sigma}$ 的球中。常数与 $b$ 无关。取足够大的 $b$，可用有限多个半径 $1/32$ 的球覆盖。限制到闭不变子空间时，每个相交的球重取一个中心，半径至多加倍。商上先用范数小于二的代表，再取上述球的像，半径至多再加倍。

记任一所得算子为 $T$。为说明这里的有限覆盖足够，若 $|\zeta|>3/4$，则 $\zeta-T$ 有有限维核且像闭。这可由覆盖迭代看出。对任一满足 $(\zeta-T)x_n\to0$ 的有界列，若其尾部可用有限多个半径 $r$ 的球盖住，则从 $x_n=\zeta^{-1}T x_n+o(1)$ 得更晚的尾可用有限多个半径 $r/2$ 的球盖住。因此必有收敛子列。用在核的单位球上得核有限维，在其闭补的单位球上则排除了近核列，故像闭。同理 $T^*$ 的单位球像可用有限多个半径小于 $1/3$ 的球盖住，只须对偶单位向量在原来各中心的取值分箱，箱宽充分小，对每个原球的误差至多 $2/8$ 加箱宽。所以余核也有限维。

因此 $\zeta-T$ 在此区域 Fredholm，指标由无穷远为零。在任一点将可逆的闭补块分出，剩下等阶有限矩阵解析，其行列式给出不可逆点。由大 $|\zeta|$ 处可逆及连通性，局部行列式不会恒为零，预解的极部秩有限。围道移到半径严格小于一且大于全部被略去谱点的圆上，即得 (3)。闭不变子空间及商的谱投影也可从整体围道传下去，因为在无穷远处预解保持不变性，再用解析延拓。

最后对任一分量有
$$
       J_{\le4}(b\mathcal P D_i)=
             \bigoplus_{\lambda\le4} b^{1-\lambda}\Pi_\lambda
                  \sum_{e\in J_b}\exp(e\cdot P) J_{\le4}D_i .
                                                                    \tag{6}
$$
这里 $P$ 是[平移升能生成元](../weakform/digit.md#平移在低能量商上的作用)，指数只在有限能带内取值。对柱函数由[能量读数 (4)](../modulus/label.md#从一格字母读到全部有限能带)及物理平移得到，各带在 $\mathcal B$ 上连续由[弱矩读数](../modulus/moment.md#单个有限矩和三次方以上的势尾)得到。该算子按能量上三角或下三角，取决于排列，方向只从低到高，对角值为 $b^{4-\lambda}$。这证明物理读数可见时的谱点限制。

## 单格面上的紧算子

按[一张立方体面 (3)](../modulus/moment.md#用一张立方体面压缩单格修正)，取 $u_0<v<u<1/2$，$P_v$ 是给定 $\partial Q_v$ 真磁芽的条件平均。用 $G$ 表一张母格内单格核的变分之和，不取空间不变部分。仍有
$$
       I=I P_v,\qquad P_v G=P_v G P_v,\qquad
       \mathcal P I(V)=I(GV).
$$
每式可先和柱函数配对验证，第一、二式用子格面芽的分隔，第三式由逐位替换一枚字母概率。令
$$
                           A_*=bP_v G
$$
作用于此面上的核，可取三向量并保留群变换律。对每个 $1<s<\infty$，$A_*$ 在 $L^s$ 上紧。

具体地，每个矩阵元都是有限个如下项之和。$X$ 是一枚子格的内面芽，$Y$ 是母面芽，
$$
              f(X)\longmapsto E[C(\Phi) f(X)\mid Y],
                       \qquad |C|\le C_b .
$$
不带 $C$ 时交叉预测 $T_0$ 在 $L^2$ 紧，因为 $b$ 足够大，子格内面与母面间可插入两只正距的球，使用[径向传播紧性](../multiplication/uniform.md#结论)。对输出取递增有限分箱投影，二阶算子范数误差趋零，在一阶和无穷阶有界，插值得任意 $L^s$ 紧。带 $C$ 时，先将 $C$ 换为给定 $(X,Y)$ 的条件平均，再在两侧按有限分箱作条件平均。分箱后是有限个矩形系数乘 $T_0$，故紧。误差在双线性配对 $E[C f(X) g(Y)]$ 中对 $\|f\|_s,\|g\|_{s'}\le1$ 一致趋零。确实
$$
       \sup_{\|f\|_s\le1}
          \|T_0(|f|\mathbf1_{\{|f|>M\}})\|_s\longrightarrow0
$$
由紧性及截断尾的一阶范数一致趋零得到。对 $g$ 用伴随的同一结论。两边截后只需 $C$ 的一阶逼近，未假定两面有有界概率密度。

对应非零谱点的广义特征向量都有全部有限矩。令 $Q_n$ 为面芽的递增有限分箱投影。对固定的两个指数 $a,s$，$(1-Q_n)A_*$ 由紧性可以在两个空间同时取得比该谱点模还小的范数。将 $(\mu-A_*)V=H$ 改写成
$$
             (\mu-(1-Q_n)A_*) V=H+Q_n A_* V .
$$
右端在两空间时，左边的逆由同一 Neumann 级数给出。先取 $H=0$ 再沿广义链归纳即可。因而 $I$ 在每个这样的有限维谱空间上取值于 $\mathcal B$。确实该核有任意高矩，除以 $W$ 只付固定正底。由[后验的局部性 (5)](../modulus/label.md#后验的局部性)及插值，给定整张字母表的测试有全部有限矩的快速层尾。

## 高物理带只留下单格项

在 $L^a$ 中取 $A_*$ 的全部 $|\mu|\ge1$ 广义空间之和 $E_*$，有限维。记 $D_*=I(E_*)$，视为 $L^a(q)$ 的闭子空间。对向量分量可先不加群条件，最后按群投影。去掉 $E_*$ 后 $A_*^n$ 有 $C e^{-\epsilon n}$ 的幂界。下面证明
$$
   \operatorname{dist}_{L^a}\big((b\mathcal P)^k U,D_*\big)
                 \le C e^{-\epsilon' k}\|U\|_{\mathcal B}
                    \qquad(J_{\le4}U=0).                            \tag{7}
$$
这里对单分量书写。

取 $J_{\le4}$ 在有限半径柱函数中的线性右逆 $B_\lambda$，即 $J_\nu B_\lambda=\delta_{\nu\lambda}\operatorname{id}$。存在性用[真实局部满射](../modulus/label.md#从一格字母读到全部有限能带)和有限维。先取半径 $r$ 的柱函数 $f$，置
$$
             \widetilde f=f-\sum_{\lambda\le4}B_\lambda J_\lambda f .
$$
下面所有估计只付 $(1+r)^{4+\eta}\|f\|_a$，$0<\eta<\sigma-4$ 可任取。为此不能先以 $\|\widetilde f\|_a$ 代替原范数再付一次半径权。

用[整格传播 (4)–(6)](../modulus/packet.md#先取一只局部输入)，在终端单位把每项移到 $x=i/N$，$i\in J_N,\ N=b^k$，先给定真场取均值再预测到以 $x$ 为心的半径 $\delta$ 球芽，记所得 $H'_{k,i}(f)$。取 $k_0$ 为使 $C(1+r)b^{-k_0}<\delta/2$ 的最小正整数，常数 $C$ 同时包含全部柱右逆的支撑。对 $k\ge k_0$，
$$
 \begin{aligned}
      (b\mathcal P)^k f
              &= N\sum_{i\in J_N}\mathcal R H'_{k,i}(f)+I(V_k),\\
          \|V_{k_0}\|_a &\le C_b b^{4k_0}\|f\|_a,\\
            V_{k+1}&= A_* V_k + W_k,\qquad
                  \|W_k\|_a\le C_b N\sum_i\|H'_{k,i}(f)\|_a .
 \end{aligned}                                                       \tag{8}
$$
$\mathcal R$ 为给定整张字母表的预测。所有单格核均已用 $P_v$ 压到面上。确实初次传播时，只有中心输出可能共用私有数，条件 Jensen 给每个位的偏差核范数至多 $2\|f\|_a$。从小球转到大球时，投影误差按[同一传播 (4)](../modulus/packet.md#真实字母和局部物理变量的两种传播)仍是单格核，$a$ 阶费用至多两倍小球预测。这些恒等式与二阶版本的区别只是每步多乘 $b$，以及面压缩。所用的球预测在 $L^a$ 中由[固定带以上的预测](../multiplication/weak.md#固定带以上的预测)给出。

对一枚 $B_\lambda z$，从自身的固定起始尺度起用 (8)。球预测范数至多 $C N^{-\lambda}\|z\|$，因为在该球本地坐标中比 $\lambda$ 低的能量已经清零。于是对任意 $k$，
$$
 \operatorname{dist}_{L^a}((b\mathcal P)^k B_\lambda z,D_*)
                 \le C N^{4-\lambda}\|z\|,\qquad
       \operatorname{dist}_{L^a}(V_k,E_*)\le C N^{4-\lambda}\|z\|
                                                                    \tag{9}
$$
第二式从其固定起始尺度起使用。这里用稳定块的几何和，包括 $\lambda=4$。因 $\|J_\lambda f\|\le C(1+r)^\lambda\|f\|_a$，在 $k=k_0$ 得 $\widetilde f$ 对应核距 $E_*$ 至多 $C_b(1+r)^4\|f\|_a$。在 $k<k_0$，(9) 首行和 $\|(b\mathcal P)^k f\|_a\le N^4\|f\|_a$ 也给同一上盖。

取 $\alpha>4$ 不超过下一能量。对 $k\ge k_0$，$H'_{k,i}(\widetilde f)$ 中低带严格相消，按 $f$ 和右逆各自的支撑半径作高带估计，得
$$
      N\sum_i\|H'_{k,i}(\widetilde f)\|_a
          \le C N^{4-\alpha}
              \left((1+r)^\alpha\|f\|_a+
                              \sum_{\lambda\le4}\|J_\lambda f\|\right).
$$
将此式代入 (8)，只对稳定块求和，得距 $D_*$ 至多
$C_b (1+r)^4 e^{-\epsilon_1(k-k_0)}\|f\|_a$。合并前段并缩小指数到 $\epsilon'<\eta\log b$，可用 $C_b e^{-\epsilon' k}(1+r)^{4+\eta}\|f\|_a$ 统一上盖。对 $\mathcal B$ 中的 $U$ 按层作上述扣除，扣去的右逆和严格为零，故 (7) 成立。

若 $U$ 是 $b\mathcal P$ 在 $|\mu|\ge1$ 的广义向量，且 $J_{\le4}U=0$，则 (6) 给同一链下端的能量坐标也为零。由 (7)，在 $L^a/D_*$ 中的 $\mu^k$ 乘多项式趋零，故链上所有项均属 $D_*$。在 $E_*$ 上有 $b\mathcal P I=I A_*$，取对应广义空间的分量仍是原像，证得 (4)。

这一步没有把 $bG$ 当作收缩，也未证明任意真实根方向均有 (1) 的表达。即使已给出该表达，仍须检验零梯度约束怎样限制 (4) 及物理维四的额外方向。
