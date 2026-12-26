# 有限横向系数下的长波磁通中心极限

**研究推导，待复核。** 固定 GG 的原处方和[任一连续单侧真空](../gauge/unique.md#两份单侧律与折点)，包括压强可微点。记 $J=c_eY$、$c_e=e/(2\pi)$。设[单流谱](../gauge/spectrum.md#两个随质量单调的量)满足
$$
                      \chi=c_e^2\int M^{-2}\,d\rho(M)<\infty .
$$
不假设正质量隙，不要求 $\rho$ 的支撑避开零。

## 结论

对任意有限组 $h\in L^2(\mathbb R^3;\mathbb R^3)$ 且 $\operatorname{curl}h\in L^2$，
$$
        \boxed{\quad X_L(h)=L^{-1/2}J(h(\cdot/L))
                 \ \Longrightarrow\ \sqrt\chi\,W(\operatorname{curl}h),
                                     \qquad L\to\infty .\quad}     \tag{1}
$$
$W$ 为三分量标准实白噪声。收敛含联合二阶矩，即有限维分布也按二阶 Wasserstein 距离收敛。这里先在固定质量处取原来的两次极限，最后送观察长度。与[有隙证明](../gauge/infrared.md#共同极限)相比，此处没有给出全部高阶矩收敛或速率。

**依赖。** G22 给出 (1) 的二阶收敛及 $\|X_L(h)\|_2\le\sqrt\chi\|\operatorname{curl}h\|_2$。[长柱与可逆链](chain.md#结论)利用法向片的正转移证明 $X_L(h)^2$ 的一致可积性。后文只用这两项、反射正性、G33 联合混合给出的尺度一致块界以及 G8 的实特征函数不等式。关键是法向读数可直接切成时间区间。其每个极限都是鞅，下面先确定条件方差，再排除跳跃型涨落。

## 极限上的三个分离估计

任取 $L\to\infty$。按旋度二阶范数的可分性、逐窗二阶界与对角化，取全部测试的有限维联合聚点 $X$。它线性、平移与正交协变，满足全部平面反射正性。由平方一致可积性，
$$
      \mathbb E X(f)X(g)
                 =\chi\int\operatorname{curl}f\cdot\operatorname{curl}g .
                                                                    \tag{2}
$$
任意一组按旋度二阶范数全有界的测试 $\mathcal H$，还有
$$
   \left\{\delta^{-1/2}
             X\big(h((\cdot-z)/\delta)\big):
       0<\delta\le1,\ z\in\mathbb R^3,\ h\in\mathcal H\right\}
             \quad\text{的平方一致可积}.                          \tag{3}
$$
对每个固定 $\delta$ 和 $h$，左侧分布为所取列上 $X_{\delta L}(h)$ 的弱极限，平移不影响分布。对 $(|x|-A)_+^2$ 用下半连续性，再取上确界即得 (3)。不用假定 $X$ 自身伸缩不变。

下面称局部读数为相应区域内测试生成的可测函数。先在开区域中取严格内支撑，边界情形只在测试有带余量逼近时使用。

1. 若一张平面将 $h$ 与读数 $F$ 分到严格两侧，$F\in L^2$，则 $\mathbb E[F X(h)]=0$。因 $X(h)$ 的反射范数由 (2) 为零，直接用反射 Cauchy–Schwarz。平面可倾斜，轴向量的反射符号不影响零值。
2. 若中心化读数 $A$ 支在半径 $r$ 的小立方，$F$ 支在与其中心相隔 $d\ge4r$ 的坐标半空间，则
    $$
           |\mathbb E F A|\le C\sqrt{r/d}\,\|F\|_2\|A\|_2 .
                                                                    \tag{4}
    $$
    在极限前的每份连续单侧真空上应用[任意块的半空间估计 (9)](../../../ising-to-o-n/work/continuity/maximal.md#半空间与有限厚度观测)。其平移混合来自[联合遍历](../gauge/ergodic.md#结论)，轴向和面对角反射正性来自 G31。具体可取格步 $Lr$ 的平移子格，读数允许整个格胞内的场，坐标与对角平移及半步镜面皆可用。原证明的反射作用只需保持支撑和二阶范数，容许分量旋转。先对有界连续柱函数过极限，再作 $L^2$ 逼近。因而无须在 $X$ 上另证遍历。
3. 若两个有界读数 $A,B$ 在某空间方向由宽 $d>0$ 的空带分离，时间支撑都在同一长 $u<d/20$ 的区间内，则
    $$
              |\mathbb E A(B-\tau_{2u e_3} B)|
                      \le C\frac{u}{d}\|A\|_2\|B\|_2 .             \tag{5}
    $$
    设空间分离方向为 $v$，指向 $B$。将时间平移分解为沿 $(v+e_3)/\sqrt2$ 前进 $\sqrt2 u$ 和沿 $(v-e_3)/\sqrt2$ 后退 $\sqrt2 u$。两次的法向空带都至少为 $d/3$。沿任一法向，在空带内留下 $c d$ 的反射传播长度，位移 $b$ 的差只需估计 $\|(1-e^{-bH})e^{-cdH}\|\le C b/d$，其余两端反射范数至多为通常二阶范数。这里 $H\ge0$ 是相应平移的反射生成元，可直接用[反射空间构造](../gauge/slice.md#谱与质量)的无隙版本。具体地正向平移对称，半步平方非负，逐次倍距及通常二阶界给压缩性，测试平移连续给强连续性。后退一步从较近端起算。对一般有界可测读数可在两侧留余量后用柱函数逼近。该估计也可在极限前证明再传递。

## 法向条件协方差

写 $z=(x,u)\in\mathbb R^2\times\mathbb R$，$Z(f)=X(e_3 f)$。记 $\nabla_x$ 为横向梯度。由 (2) 有 $\|Z(f)\|_2=\sqrt\chi\|\nabla_x f\|_2$。令 $\mathcal F_s$ 为时间 $u<s$ 的全部光滑紧支测试生成的过去。对任意有界 $F\in\mathcal F_s$ 和严格支在未来 $u>s$ 的实光滑紧支 $f,g$，有
$$
 \boxed{\quad
      \mathbb E F Z(f)=0,\qquad
      \mathbb E F Z(f)Z(g)=\mathbb E F\cdot
                   \chi\int\nabla_x f\cdot\nabla_x g .
 \quad}                                                            \tag{6}
$$
先取 $F$ 只用过去的一个紧集。第一式由分离估计 1。为证第二式，将 $F$ 中心化，记 $B(f,g)=\mathbb E F Z(f)Z(g)$。这是对称双线性型，绝对值至多 $C_F\|\nabla_x f\|_2\|\nabla_x g\|_2$。

**互离时消失。** 若 $f,g$ 支撑不交，$B(f,g)=0$。对任意两个不同的未来点，能以一面将其中一个点和另一点连同 $F$ 的支撑分开。不同时间用水平面，相同时间只需稍微倾斜，因 $F$ 的支撑紧且有正时间差。这个分离对足够小的两邻域保持。用支撑乘积的紧性和足够细的两套单位分解，再逐项用估计 1。

**局部常量消失。** 若 $f$ 在 $g$ 的支撑邻域内为常数，则 $B(f,g)=0$。只需处理常数一。取光滑紧支时间切口 $\alpha$ 在所需区间为一且支在未来，取空间切口 $\gamma_R=1$ 于一个固定大圆盘，在半径 $R$ 外为零，且
$$
                          \|\nabla_x\gamma_R\|_2^2\to0 .
$$
这由径向对数坐标上长 $\log R-O(1)$ 的平滑过渡给出，二阶能量为 $O(1/\log R)$。由局部性 $B(f,g)=B(\alpha\gamma_R,g)$，右侧趋零。这一步用了横向空间为二维。

**扣掉两槽的常数。** 取紧支光滑 $\eta$ 在 $f,g$ 的支撑邻域恒为一且支在未来。写
$$
      2B(f,g)=B(f,\eta g)+B(\eta f,g)-B(fg,\eta).
$$
将 $\eta=\sum_i\eta_i$ 分成格步 $\delta$ 的平滑局部片，支撑半径 $C\delta$，$O(\delta^{-3})$ 片，可用一套固定的格点单位分解乘 $\eta$。在第 $i$ 片右侧的三个配对中，可同时把 $f,g$ 换成
$$
        f_i=(f-f(z_i))\theta_i,\qquad
        g_i=(g-g(z_i))\theta_i,
$$
其中 $z_i$ 为片中心，$\theta_i$ 为支在同阶小盒且在 $\eta_i$ 支撑邻域恒为一的固定形状切口。确实先由局部性取切口，再减常数。减掉第一槽的常数时，$B(\theta_i,\eta_i g)$ 为零，其余两项中的改变恰相消。第二槽同理。

重标到单位盒，$f_i,g_i$ 各带因子 $\delta$，$\eta_i f_i,\eta_i g_i$ 亦然，$f_i g_i$ 带 $\delta^2$，$\eta_i$ 不带因子。除去这些因子的形状按横向梯度二阶范数全有界，因平滑固定且一二阶导数一致有界。每个配对均为 $\delta^3$ 乘 $\mathbb E F U_i V_i$，其中 $U_i,V_i$ 属于 (3) 的变量族。将二者截在固定高度，按 (4) 及与 $F$ 间固定的正时间差，中心化协方差为 $O_{F,\text{截高}}(\sqrt\delta)$。再由 (3) 和 Cauchy–Schwarz 去截断，故每项为 $o(\delta^3)$，对位置一致。求和得 $B=0$。

对有界过去读数用有界柱逼近，按有界依概率收敛配可积乘积，得 (6)。法向窗允许取未来的时间区间指示乘空间光滑窗，甚至可紧邻 $s$，因时间截断不出现在横向梯度内。特别
$$
        M_v(\psi)=Z(\psi\mathbf1_{(0,v]}),\qquad v\ge0,
$$
在任意有限时间网格上是平方可积鞅，其长度 $u$ 的增量给定过去后二阶矩恰为 $\chi u\|\nabla_x\psi\|_2^2$。端点读数可用左侧光滑时间逼近。仅这一项还容许跳跃。

## 空间分离排除共同大增量

固定整数 $T>0$，将 $[0,T]$ 按 $u=2^{-n}$ 分割，写 $\Delta_k M=M_{(k+1)u}-M_{ku}$。对任意两枚支撑互离的光滑紧支空间窗 $\psi,\varphi$ 和固定 $\lambda,\mu>0$，
$$
       \mathbb P\big(\exists k:\ |\Delta_k M(\psi)|>\lambda,\quad
                             |\Delta_k M(\varphi)|>\mu\big)\to0 .
                                                                    \tag{7}
$$
先设有空间分隔面和正宽度空带。以 $A,B$ 记这两个事件在同一小时间段中的指标，由 (6) 各自概率至多 $C u$。将 $B$ 向未来平移 $2u$ 后，按给定前段历史的条件二阶矩，联合概率至多 $C u^2$。由 (5) 移回时的损失也是 $O(u^2)$，对至多 $T/u$ 段求和即得。一般互离的两个支撑可各自按足够小的球作有限分片。若原增量超过阈值，则某一片超过阈值除以片数，任意一对异组分片有空间分隔面。再取有限并即得 (7)。

## 从共同大增量到单窗无跳跃

对每个固定光滑紧支 $\psi$ 及 $\lambda>0$，有
$$
        \lim_{n\to\infty}\mathbb P
          \big(\max_k|\Delta_k M(\psi)|>\lambda\big)=0 .             \tag{8}
$$
关键是减掉空间小片上的常数，否则所有小片的二阶代价求和会发散。

先固定空间网格 $\delta=2^{-m}$，取 $n>m$。在 $\psi$ 支撑用半径 $C\delta$ 的空间单位分解 $\theta_i$，所需片数 $N_\delta=O_\psi(\delta^{-2})$，中心为 $x_i$。取 $\beta_i(x)=\beta((x-x_i)/\delta)$，其中 $\beta$ 光滑紧支，且 $\beta_i$ 在 $\theta_i$ 支撑的一邻域为一。再取空间对数切口 $\gamma_R$ 为一于包含全部小片的固定大圆盘。写
$$
    f_i=(\psi-\psi(x_i))\beta_i,\qquad
    r_i=\psi-f_i-\psi(x_i)\gamma_R .
$$
$r_i$ 与 $\theta_i\psi$ 支撑互离。

若某段的原增量大于 $\lambda$，则对某个 $i$，同段 $\theta_i\psi$ 的增量大于 $\lambda/N_\delta$，均取绝对值。按 (7)，固定 $\delta,R$ 令 $n\to\infty$，此时同段 $r_i$ 的增量还超过 $\lambda/3$ 的概率趋零。又有
$$
       \mathbb P\big(\|\psi\|_\infty
            \max_k|\Delta_k M(\gamma_R)|>\lambda/3\big)
       \le \frac{9\chi T\|\psi\|_\infty^2}{\lambda^2}
                       \|\nabla_x\gamma_R\|_2^2\to0
                              \quad(R\to\infty)
$$
由 (6) 逐段求和。这一项所有 $i$ 共用。剩下只需排除有一枚 $f_i$ 的增量超过 $\lambda/3$。

按长度 $\delta$ 把时间分成 $T/\delta$ 段。任一段 $I$ 内，从其左端开始读 $f_i$ 的鞅，终值为 $V_{i,I}=Z(f_i\mathbf1_I)$。若某个 $u$ 步增量超过 $\lambda/3$，则鞅在段内的某个网格时刻绝对值超过 $\lambda/6$。其概率至多
$$
           \frac{C}{\lambda^2}\,
              \mathbb E\left[|V_{i,I}|^2
                                \mathbf1_{|V_{i,I}|>\lambda/12}\right].
$$
确实停在首次超过 $\lambda/6$ 的时刻，将终值按 $\lambda/12$ 分成两部分。较小部分的条件期望至多 $\lambda/12$，另一部分用条件 Jensen 的平方界。这里始终在有限网格中操作。

现在 $\delta^{-3/2}V_{i,I}$ 正属 (3) 的一组变量，因为
$$
      \frac{f_i(x_i+\delta y)}{\delta}
             =\frac{\psi(x_i+\delta y)-\psi(x_i)}{\delta}\,\beta(y)
$$
按一阶空间导数二阶范数全有界，时间窗重标为同一单位区间。故上式尾二阶矩为 $o(\delta^3)$，对 $i,I$ 一致。时空小盒合计 $O_{\psi,T}(\delta^{-3})$ 个。于是先取 $n\to\infty$ 的上极限，再送 $R\to\infty$ 及 $\delta\downarrow0$，得到 (8)。

## 确定条件方差给高斯律

取在有限时间段上按二进区间分段常值的空间窗 $f(x,u)$，各值为光滑紧支函数。由平移可设时间支撑包含在 $[0,T]$。令 $M_v=Z(f\mathbf1_{(0,v]})$。在充分细的二进网格上，各增量给定过去后二阶矩是确定数
$$
      b_k=\chi\int_{ku}^{(k+1)u}\|\nabla_x f(\cdot,v)\|_2^2\,dv ,
      \qquad
      \sum_k b_k=\chi\|\nabla_x f\|_2^2,\qquad\max_k b_k\to0 .
$$
对有限个空间值用 (8) 得最大增量依概率趋零。还需排除二阶矩在稀有事件上损失。设 $\tau$ 为首次增量超过 $\lambda$ 的段号，未发生取无穷。有
$$
    \sum_k\mathbb E\left[|\Delta_k M|^2\mathbf1_{|\Delta_k M|>\lambda}\right]
        \le 4\mathbb E\left[
                \max_k|M_{ku}|^2\mathbf1_{\tau<\infty}\right]
                  +\mathbb P(\tau<\infty)\sum_k b_k .
$$
首次的增量用包含终点的最大值控制，后续各段用 $\{\tau<k\}$ 属于过去和条件二阶矩。右边趋零，因为这些网格鞅都以同一个 $M_T\in L^2$ 为终值，最大值的平方一致可积。具体地，先截断终值，其条件期望有同一上界，余下部分的最大值二次范数由 Doob 不等式至多为余项二次范数的两倍。

对每个固定实 $t$，把 $\exp(it\Delta_k M)$ 展开到二阶。余项绝对值至多 $C_t|\Delta_k M|^2\min(1,|\Delta_k M|)$，由上段先截在 $\lambda$ 再令 $\lambda\downarrow0$，绝对期望之和趋零。按 (6) 逐段条件化，$\mathbb E e^{itM_T}$ 与 $\prod_k(1-t^2 b_k/2)$ 的差趋零。故
$$
              Z(f)\ \sim\ \mathcal N(0,\chi\|\nabla_x f\|_2^2).
$$
按横向梯度二阶逼近，结论覆盖全部光滑紧支 $f$。其它两个分量取各自的坐标为时间即可。

## 联合律

各分量分别高斯还需补一个联合步骤。对原来的 $X_L$，由[双副本不等式 (4)](../gauge/duplicate.md#扇区与源)，
$$
         D_L(h)=\log\mathbb E e^{iX_L(h)}
                              +\tfrac12\mathbb E X_L(h)^2
$$
是非负凸函数。实特征函数至少为 $\exp(-\chi\|\operatorname{curl}h\|_2^2/2)$，故可对有限维聚点直接取对数，得到同样的非负凸函数 $D$。对任意光滑紧支向量窗 $h=\sum_{i=1}^3e_i h_i$，
$$
                    0\le D(h)\le\tfrac13\sum_{i=1}^3D(3 e_i h_i)=0 .
$$
因此一切线性组合的特征函数都是 (1) 的高斯值。再用 (2) 及极限前的同一上界作旋度二阶逼近，任意聚点都给出所述联合律。

这项证明中，可逆链只在极限前用于平方一致可积性。若另有此项输入，则从 (2) 至 (8) 的论证完全在聚点上使用反射和块界。没有将单流谱底与全反射空间的谱底作相等假设。

## 从较小质量同时趋近

设 $\chi_{b-}<\infty$，$b_n<b$、$b_n\to b$，在每个 $b_n$ 取任意周期连续聚点，再用任意 $L_n\to\infty$ 作 (1) 的缩放。仍有相同的结论，右侧系数为 $\chi_{b-}$。各 $b_n$ 可为折点，不需要预先选单侧律。

确实对任意固定的压强可微点 $a<b$，最终 $a<b_n<b$。由[共同的单侧序](../gauge/unique.md#两份单侧律与折点)及[磁通方差和实特征序](../gauge/order.md#有限环面)，每个测试的方差夹在 $a$ 与 $b-$ 的相应值之间，特征函数按反序夹持。这对每个给定 $n$ 的缩放测试也成立。又由二阶谱公式，
$$
        \chi=\sup_{\|\operatorname{curl}h\|_2=1}\mathbb E J(h)^2 ,
$$
上确界可只取光滑紧支窗，因为把任一归一窗换成 $R^{-1/2}h(\cdot/R)$ 就能趋近。这些逐窗方差沿可微点 $a\uparrow b$ 单调趋于 $b-$ 的值，上确界可交换，故 $\chi_a\uparrow\chi_{b-}$。先让 $n\to\infty$ 再令 $a\uparrow b$，两端的 (1) 给出相同的极限。此处没有从较大质量一侧作同样的上确界交换。
